r"""Headless JSGME: enable / disable a mod folder exactly the way JSGME does, with JSGME's own files, so a player can
switch between JSGME and the JH launcher at any time.

JSGME state (read from a live install, 18 Nov 2026):
  <game>\MODS\<mod>\...                    the mod folder (stays complete; files are COPIED into the game)
  <game>\MODS\!INSTLOGS\<mod> install.log  one line per installed path, CRLF: 'NEWFLDR|dir\' for a folder the mod created,
                                           'dir\file' for a file, '\file' for a file in the game root
  <game>\MODS\!BACKUP\<path>.<mod>         the game's previous file, saved when <mod> overwrote it
  <game>\MODS\JSGME.ini                    [DEPENDANCIES] <earlier mod>="<later mod>" (later mod overwrote its files)
                                           [MODS] <mod>=<activation order>
Enable  : skips a top-level 'documentation' folder (JSGME's rule). For every file: back up an existing game file to !BACKUP\<path>.<mod> (and record a dependency when that file
          came from another enabled mod), copy the mod file, log it; new folders logged as NEWFLDR first.
Disable : refused while a later mod depends on this one. For every logged file: delete it, move its backup back;
          remove the folders this mod created (deepest first, only if empty); delete the log; update JSGME.ini.
Every step is written to the JH installer log. Files are copied in chunks (no whole-file reads).

Faults found 1 Dec 2026 (player report, OvGME on V:\Libraries\SteamLibrary\...):
  - OvGME "being used by another process" (error 32): a launcher mount had hard-linked the game file to the MODS copy
    and was still in place (launcher closed, no Revert to vanilla). CopyFileW onto a second name of the same file always
    fails with error 32. activate() now replaces such stale links without a backup, and refuses a pack that another
    mod manager already copied in, with the cause and the fix in the message.
  - OvGME "cannot find the path specified" (error 3): MODS\<mod>\data\scg\... was 260 characters. JSGME and OvGME
    stop at 259 (MAX_PATH). This module uses \\?\ paths (no limit); tool_path_limit() gives the deepest file so the
    launcher can say when JSGME / OvGME cannot be used in a game folder.
  - A copy fault mid-mount now takes the files placed so far back out and raises JSGMEError with explain().
2 Dec 2026 (same player, launcher 1.0.26): data\graphics\Skins was a junction / link to another drive. Moving a game
  file into MODS\!BACKUP (and back) is then a cross-drive move: os.replace fails with WinError 17. _move() falls back
  to copy + delete for that case; hard links into such a folder already fall back to copies (_place).

Mount speed (JH launcher only): when the mod folder and the game are on the same drive, files are hard-linked instead
of copied (12 GB mounts in seconds, no second copy on disk). Text/config files (.ini .cfg .txt .json .db .xml .log) are
always real copies, because the game and tools write those in place and a write would reach the mod folder. Disabling
works the same either way (JSGME deletes the game-side name and moves the backup back), so JSGME can disable a mod the
launcher enabled and the other way round.
"""
import errno
import filecmp
import os
import shutil
import time
from pathlib import Path


def _lp(p):
    """Windows extended-length path: mod files can be deeper than 260 characters (MODS\\<mod>\\data\\scg\\...)"""
    p = Path(p)
    if os.name != "nt" or str(p).startswith("\\\\?\\"):
        return p
    s = os.path.abspath(str(p))
    return Path("\\\\?\\UNC\\" + s[2:]) if s.startswith("\\\\") else Path("\\\\?\\" + s)


class JSGMEError(RuntimeError):
    pass


TOOL_MAX_PATH = 259          # JSGME and OvGME: no long-path support, a full path of 260+ characters fails (error 3)


def tool_path_limit(game, mod):
    r"""(length, path) of the deepest MODS\<mod>\... file JSGME / OvGME must open in this game folder"""
    base = str(_lp(Path(game) / "MODS" / mod))
    cut = 4 if base.startswith("\\\\?\\") else 0
    best = (0, "")
    for dp, dn, fn in os.walk(base):
        for f in fn:
            full = os.path.join(dp, f)[cut:]
            if len(full) > best[0]:
                best = (len(full), full)
    return best


def explain(e, path=None):
    """one plain line: what failed, the cause, the fix (for the launcher log and the Play message)"""
    w = getattr(e, "winerror", None)
    where = str(path or getattr(e, "filename", "") or "")
    if where.startswith("\\\\?\\"):
        where = where[4:]
    if w in (32, 33):
        return (f"{where} is in use by another process. Cause: IL-2, a skin installer or another mod manager has the "
                "file open, or an earlier mount left the same file in the game. Fix: close IL-2 and other mod tools, "
                "press Revert to vanilla, then press Play again.")
    if w in (3, 206):
        return (f"Windows cannot reach {where} ({len(where)} characters; JSGME and OvGME stop at {TOOL_MAX_PATH}). "
                "Fix: use Play in the launcher, or move the IL-2 Steam library to a shorter path.")
    if w == 5 or isinstance(e, PermissionError):
        return (f"Write access to {where} was refused. Cause: a read-only file, antivirus, or a game folder that "
                "needs administrator rights. Fix: clear read-only on the game folder, allow the launcher in the "
                "antivirus, or start the launcher once as administrator.")
    if w in (39, 112):
        return f"The game drive is full while writing {where}. Fix: free space on that drive, then press Play again."
    return f"{where}: {e}"


COPY_ALWAYS = {".ini", ".cfg", ".txt", ".json", ".db", ".xml", ".log"}


def _move(a, b):
    """os.replace, or copy + delete when a and b are on different drives (a game subfolder that is a junction or
    symbolic link to another drive: WinError 17 / EXDEV). The copy lands under a temp name first, so b is never
    half-written."""
    try:
        os.replace(a, b)
    except OSError as e:
        if getattr(e, "winerror", None) != 17 and e.errno != errno.EXDEV:
            raise
        tmp = Path(str(b) + ".jhmove")
        shutil.copy2(a, tmp)
        os.replace(tmp, b)
        os.unlink(a)


def _place(s, dst, link):
    if link and s.suffix.lower() not in COPY_ALWAYS:
        try:
            os.link(s, dst)
            return
        except OSError:
            pass
    shutil.copyfile(s, dst)


def _ini_read(p):
    sec, data, order = None, {"DEPENDANCIES": [], "MODS": []}, []
    if p.exists():
        for line in p.read_text(encoding="latin-1").splitlines():
            s = line.strip()
            if s.startswith("[") and s.endswith("]"):
                sec = s[1:-1]
                data.setdefault(sec, [])
                order.append(sec)
            elif sec and "=" in s:
                k, v = s.split("=", 1)
                data[sec].append((k, v))
    return data


def _ini_write(p, data):
    out = []
    for sec in ("DEPENDANCIES", "MODS"):
        out.append(f"[{sec}]")
        out += [f"{k}={v}" for k, v in data.get(sec, [])]
    for sec, rows in data.items():
        if sec not in ("DEPENDANCIES", "MODS") and rows:
            out.append(f"[{sec}]")
            out += [f"{k}={v}" for k, v in rows]
    tmp = p.with_suffix(".ini.jhtmp")
    tmp.write_bytes(("\r\n".join(out) + "\r\n").encode("latin-1"))
    os.replace(tmp, p)


def enabled(game):
    """[MODS] names in activation order"""
    d = _ini_read(Path(game) / "MODS" / "JSGME.ini")
    return [k for k, v in sorted(d["MODS"], key=lambda kv: int(kv[1]) if kv[1].isdigit() else 0)]


def is_enabled(game, mod):
    return (Path(game) / "MODS" / "!INSTLOGS" / f"{mod} install.log").exists()


def _log_lines(game, mod):
    p = Path(game) / "MODS" / "!INSTLOGS" / f"{mod} install.log"
    return p.read_text(encoding="latin-1").splitlines() if p.exists() else []


def _owner(game, rel, skip):
    """the enabled mod whose install.log lists rel (JSGME path form), else None"""
    logs = Path(game) / "MODS" / "!INSTLOGS"
    for f in logs.glob("* install.log") if logs.is_dir() else []:
        name = f.name[:-len(" install.log")]
        if name != skip and rel in f.read_text(encoding="latin-1").splitlines():
            return name
    return None


def activate(game, mod, log=print, progress=lambda m, p=None: None, link=True):
    game = _lp(game)
    mods = game / "MODS"
    src = mods / mod
    if not src.is_dir():
        raise JSGMEError(f"mod folder not found: {src}")
    if is_enabled(game, mod):
        log(f"JSGME: {mod} is already enabled")
        return
    (mods / "!INSTLOGS").mkdir(exist_ok=True)
    (mods / "!BACKUP").mkdir(exist_ok=True)
    lines, deps = [], set()
    files = []
    owners = {}                                   # path -> enabled mod that installed it (one pass over the logs)
    for f in (mods / "!INSTLOGS").glob("* install.log"):
        name = f.name[:-len(" install.log")]
        for l in f.read_text(encoding="latin-1").splitlines():
            if l and not l.startswith("NEWFLDR|"):
                owners[l] = name
    for dp, dn, fn in os.walk(src):
        d = Path(dp)
        rel_d = d.relative_to(src)
        if str(rel_d) == ".":                     # JSGME leaves a top-level documentation folder in MODS
            dn[:] = [x for x in dn if x.lower() != "documentation"]
        if str(rel_d) != "." and not (game / rel_d).exists():
            lines.append(f"NEWFLDR|{str(rel_d)}\\")
            (game / rel_d).mkdir(parents=True, exist_ok=True)
        for f in sorted(fn):
            files.append((d / f, rel_d / f))
    stale, twins, foreign = set(), [], 0          # game files that are already this mod's files, without a log
    for s, rel in files:
        dst = game / rel
        jrel = ("\\" + rel.name) if str(rel.parent) == "." else str(rel)
        if jrel in owners or not dst.exists():
            continue
        try:
            if os.path.samefile(s, dst):              # hard link from an earlier launcher mount whose log is gone
                stale.add(rel)
            elif dst.stat().st_size == s.stat().st_size:
                twins.append(rel)
        except OSError:
            pass
    if stale:                                     # lost launcher mount: its text files are real copies, same bytes
        for rel in twins:
            try:
                if filecmp.cmp(src / rel, game / rel, shallow=False):
                    stale.add(rel)
            except OSError:
                pass
    else:
        foreign = len(twins)
    if foreign > max(100, len(files) // 2):
        for l in reversed(lines):
            try:
                (game / l[len("NEWFLDR|"):].rstrip("\\")).rmdir()
            except OSError:
                pass
        raise JSGMEError(f"{foreign} of {len(files)} files of {mod} are already in the game folder without a JSGME "
                         "record. Cause: another mod manager (OvGME, or a JSGME copy elsewhere) enabled this pack. "
                         "Fix: disable the pack in that mod manager first, then press Play again.")
    if stale:
        log(f"JSGME: {len(stale)} file(s) of {mod} were still in the game from an earlier mount (same file or same bytes "
            "as the MODS copy, no log) - replaced without a backup")
    same = link and os.stat(src).st_dev == os.stat(game).st_dev
    need = sum(s.stat().st_size for s, _ in files if not (same and s.suffix.lower() not in COPY_ALWAYS))
    free = shutil.disk_usage(game).free
    if need > free - 512 * 2**20:
        for l in reversed(lines):                 # nothing copied yet: take the empty folders back out
            try:
                (game / l[len("NEWFLDR|"):].rstrip("\\")).rmdir()
            except OSError:
                pass
        raise JSGMEError(f"not enough free space on the game drive: {need / 2**30:.1f} GB needed, "
                         f"{free / 2**30:.1f} GB free")
    log(f"JSGME: enabling {mod} ({len(files)} files, {'hard links + copies' if same else 'copies'}, "
        f"{need / 2**30:.2f} GB copied)")
    logp = mods / "!INSTLOGS" / f"{mod} install.log"
    fault = None
    with open(logp.with_suffix(".log.jhtmp"), "wb") as lf:
        for line in lines:
            lf.write((line + "\r\n").encode("latin-1"))
        for i, (s, rel) in enumerate(files, 1):
            jrel = ("\\" + rel.name) if str(rel.parent) == "." else str(rel)
            dst = game / rel
            try:
                if rel in stale:
                    dst.unlink()
                elif dst.exists():
                    bak = mods / "!BACKUP" / rel.parent / f"{rel.name}.{mod}"
                    bak.parent.mkdir(parents=True, exist_ok=True)
                    if bak.exists():
                        bak.unlink()
                    _move(dst, bak)
                    lf.write((jrel + "\r\n").encode("latin-1"))     # logged first: a fault still restores the backup
                    other = owners.get(jrel)
                    if other:
                        deps.add(other)
                    _place(s, dst, same)
                    continue
                _place(s, dst, same)
            except OSError as e:
                fault = (e, dst)
                break
            lf.write((jrel + "\r\n").encode("latin-1"))
            if i % 200 == 0 or i == len(files):
                progress(f"Mounting {mod}: {i} of {len(files)} files", 100 * i / len(files))
    os.replace(logp.with_suffix(".log.jhtmp"), logp)
    if fault:
        msg = explain(*fault)
        log(f"JSGME: mount of {mod} stopped: {msg} - taking the placed files back out")
        try:
            deactivate(game, mod, log=log, progress=progress)
        except JSGMEError as e2:
            log(f"JSGME: {e2}")
        raise JSGMEError(msg)
    ini = mods / "JSGME.ini"
    d = _ini_read(ini)
    nxt = max([int(v) for k, v in d["MODS"] if v.isdigit()] + [0]) + 1
    d["MODS"] = [kv for kv in d["MODS"] if kv[0] != mod] + [(mod, str(nxt))]
    dep = dict(d["DEPENDANCIES"])
    for other in deps:
        cur = dep.get(other, "")
        names = [x for x in cur.strip('"').split('","') if x] if cur else []
        if mod not in names:
            names.append(mod)
        dep[other] = '"' + '","'.join(names) + '"'
    d["DEPENDANCIES"] = list(dep.items())
    _ini_write(ini, d)
    log(f"JSGME: {mod} enabled (log {logp.name}, {len(deps)} dependency/ies)")
    n, deep = tool_path_limit(game, mod)
    if n > TOOL_MAX_PATH:
        log(f"JSGME: note - the deepest file here is {n} characters ({deep}); JSGME and OvGME cannot enable {mod} "
            f"in this game folder (limit {TOOL_MAX_PATH}). Use the launcher.")


def dependants(game, mod):
    d = _ini_read(Path(game) / "MODS" / "JSGME.ini")
    for k, v in d["DEPENDANCIES"]:
        if k == mod:
            return [x for x in v.strip('"').split('","') if x and is_enabled(game, x)]
    return []


def deactivate(game, mod, log=print, progress=lambda m, p=None: None):
    game = _lp(game)
    mods = game / "MODS"
    if not is_enabled(game, mod):
        log(f"JSGME: {mod} is not enabled")
        return
    later = dependants(game, mod)
    if later:
        raise JSGMEError(f"{mod} cannot be disabled while these are enabled after it: {', '.join(later)} "
                         "(disable them first, as JSGME requires)")
    lines = _log_lines(game, mod)
    files = [l for l in lines if l and not l.startswith("NEWFLDR|")]
    folders = [l[len("NEWFLDR|"):].rstrip("\\") for l in lines if l.startswith("NEWFLDR|")]
    log(f"JSGME: disabling {mod} ({len(files)} files)")
    failed = []
    for i, jrel in enumerate(files, 1):
        rel = Path(jrel.lstrip("\\"))
        dst = game / rel
        bak = mods / "!BACKUP" / rel.parent / f"{rel.name}.{mod}"
        for attempt in range(4):              # a file the game / AV still holds: retry, then keep it in the log
            try:
                if dst.exists():
                    dst.unlink()
                if bak.exists():
                    _move(bak, dst)
                break
            except OSError as e:
                if attempt == 3:
                    failed.append(jrel)
                    log(f"JSGME: could not restore {jrel}: {e}")
                else:
                    time.sleep(0.5)
        if i % 200 == 0 or i == len(files):
            progress(f"Unloading {mod}: {i} of {len(files)} files", 100 * i / len(files))
    if failed:                                # keep JSGME state honest: the log lists what is still in the game
        logp = mods / "!INSTLOGS" / f"{mod} install.log"
        tmp = logp.with_suffix(".log.jhtmp2")
        tmp.write_bytes(("".join(l + "\r\n" for l in failed)).encode("latin-1"))
        os.replace(tmp, logp)
        raise JSGMEError(f"{len(failed)} file(s) of {mod} could not be restored (in use?). Close IL-2 and anything "
                         f"using the game folder, then press Revert to vanilla again. First: {failed[0]}")
    for f in sorted(folders, key=lambda s: s.count("\\"), reverse=True):
        p = game / f
        try:
            p.rmdir()
        except OSError:
            pass
    (mods / "!INSTLOGS" / f"{mod} install.log").unlink()
    ini = mods / "JSGME.ini"
    d = _ini_read(ini)
    d["MODS"] = [kv for kv in d["MODS"] if kv[0] != mod]
    dep = []
    for k, v in d["DEPENDANCIES"]:
        if k == mod:
            continue
        names = [x for x in v.strip('"').split('","') if x and x != mod]
        if names:
            dep.append((k, '"' + '","'.join(names) + '"'))
    d["DEPENDANCIES"] = dep
    _ini_write(ini, d)
    log(f"JSGME: {mod} disabled, originals restored")


def rename(game, old, new, log=print):
    r"""rename the mod folder MODS\<old> to MODS\<new>. When <old> is enabled, JSGME's records move with it (install
    log, !BACKUP\<path>.<old> files, JSGME.ini [MODS] and [DEPENDANCIES]), so JSGME and the launcher can still
    disable it under the new name. Refused when <new> already exists. Run with IL-2 closed (open files block the rename)."""
    game = _lp(game)
    mods = game / "MODS"
    src, dst = mods / old, mods / new
    if not src.is_dir():
        raise JSGMEError(f"mod folder not found: {src}")
    if dst.exists():
        raise JSGMEError(f"{new} already exists in MODS")
    was_on = is_enabled(game, old)
    os.replace(src, dst)
    if not was_on:
        log(f"JSGME: renamed {old} -> {new} (not enabled)")
        return
    moved = 0
    root = mods / "!BACKUP"
    for dp, dn, fn in os.walk(root) if root.is_dir() else []:
        for f in fn:
            if f.endswith("." + old):
                os.replace(Path(dp) / f, Path(dp) / (f[:-len(old)] + new))
                moved += 1
    logs = mods / "!INSTLOGS"
    os.replace(logs / f"{old} install.log", logs / f"{new} install.log")
    ini = mods / "JSGME.ini"
    d = _ini_read(ini)
    d["MODS"] = [(new if k == old else k, v) for k, v in d["MODS"]]
    dep = []
    for k, v in d["DEPENDANCIES"]:
        names = [new if x == old else x for x in v.strip('"').split('","') if x]
        dep.append((new if k == old else k, '"' + '","'.join(names) + '"'))
    d["DEPENDANCIES"] = dep
    _ini_write(ini, d)
    log(f"JSGME: renamed enabled mod {old} -> {new} (install log, {moved} backup(s), JSGME.ini)")


def all_enabled(game):
    """every mod JSGME or the launcher left in the game: JSGME.ini order, plus install logs the ini does not list
    (an ini lost or out of step), plus a half-written launcher log (.log.jhtmp: a mount that stopped part-way)"""
    mods = Path(game) / "MODS"
    logs = mods / "!INSTLOGS"
    if not logs.is_dir():
        return []
    for t in logs.glob("* install.log.jhtmp"):    # partial mount: promote its log so deactivate can undo it
        real = t.with_name(t.name[:-len(".jhtmp")])
        if not real.exists():
            os.replace(t, real)
    have = [f.name[:-len(" install.log")] for f in logs.glob("* install.log")]
    order = [m for m in enabled(game) if m in have]
    return [m for m in have if m not in order] + order


def orphan_backups(game):
    """!BACKUP files whose mod has no install log any more (their originals never went back)"""
    mods = Path(game) / "MODS"
    root = mods / "!BACKUP"
    if not root.is_dir():
        return []
    names = sorted((d.name for d in mods.iterdir() if d.is_dir() and not d.name.startswith("!")),
                   key=len, reverse=True)
    out = []
    for dp, dn, fn in os.walk(_lp(root)):
        for f in fn:
            for m in names:
                if f.endswith("." + m) and not is_enabled(game, m):
                    rel = Path(dp).relative_to(_lp(root)) / f[:-len(m) - 1]
                    out.append((root / rel.parent / f, rel, m))
                    break
    return out
