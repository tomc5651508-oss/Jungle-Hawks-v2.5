r"""offline tests for jsgme.py on a temp game folder (+ read-only parse of a real JSGME log if present)"""
import hashlib, os, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import jsgme as J


def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def snap(root):
    return {str(p.relative_to(root)): h(p) for p in Path(root).rglob("*") if p.is_file() and "MODS" not in p.parts}


def main():
    tmp = Path(tempfile.mkdtemp(prefix="jsgme_t_"))
    g = tmp / "game"
    (g / "bin" / "game").mkdir(parents=True)
    (g / "data").mkdir()
    (g / "bin" / "game" / "winmm.dll").write_bytes(b"stock-free?")
    (g / "data" / "startup.cfg").write_text("orig cfg")
    (g / "MODS").mkdir()
    A = g / "MODS" / "Mod A"; B = g / "MODS" / "Mod B"
    for m, txt in ((A, "A"), (B, "B")):
        (m / "bin" / "game" / "gbml").mkdir(parents=True)
        (m / "bin" / "game" / "winmm.dll").write_text("winmm " + txt)
        (m / "bin" / "game" / "gbml" / f"{txt}.dll").write_text(txt)
        (m / f"README {txt}.txt").write_text(txt)
    (A / "data" / "new").mkdir(parents=True); (A / "data" / "new" / "x.txt").write_text("x")
    (A / "data" / "new" / "m.dds").write_bytes(b"dds")
    before = snap(g)
    q = lambda *a, **k: None
    J.activate(g, "Mod A", log=q)
    assert (g / "bin/game/winmm.dll").read_text() == "winmm A"
    assert (g / "MODS/!BACKUP/bin/game/winmm.dll.Mod A").read_bytes() == b"stock-free?"
    log = (g / "MODS/!INSTLOGS/Mod A install.log").read_text(encoding="latin-1").splitlines()
    assert "\\README A.txt" in log and "bin\\game\\winmm.dll" in log and any(l.startswith("NEWFLDR|data\\new") for l in log)
    assert os.stat(g / "data/new/m.dds").st_nlink == 2, "dds not hard-linked"
    assert os.stat(g / "data/new/x.txt").st_nlink == 1, "txt must be a real copy"
    J.activate(g, "Mod B", log=q, link=False)
    assert J.dependants(g, "Mod A") == ["Mod B"]
    try:
        J.deactivate(g, "Mod A", log=q); raise AssertionError("A disabled under B")
    except J.JSGMEError:
        pass
    J.deactivate(g, "Mod B", log=q)
    assert (g / "bin/game/winmm.dll").read_text() == "winmm A"
    J.deactivate(g, "Mod A", log=q)
    assert snap(g) == before, "game not restored byte for byte"
    assert (A / "data/new/m.dds").read_bytes() == b"dds" and os.stat(A / "data/new/m.dds").st_nlink == 1
    assert not (g / "data/new").exists()
    assert J.enabled(g) == []
    ini = (g / "MODS/JSGME.ini").read_text()
    assert "[MODS]" in ini and "Mod A" not in ini
    # rename while enabled (v2.5 -> v2.7 folder name): records follow, both disable cleanly under the new name
    J.activate(g, "Mod A", log=q)
    J.activate(g, "Mod B", log=q, link=False)
    J.rename(g, "Mod A", "Mod A v2", log=q)
    assert not A.exists() and (g / "MODS/Mod A v2").is_dir()
    assert J.is_enabled(g, "Mod A v2") and not J.is_enabled(g, "Mod A")
    assert (g / "MODS/!BACKUP/bin/game/winmm.dll.Mod A v2").read_bytes() == b"stock-free?"
    assert J.enabled(g) == ["Mod A v2", "Mod B"] and J.dependants(g, "Mod A v2") == ["Mod B"]
    J.deactivate(g, "Mod B", log=q)
    J.deactivate(g, "Mod A v2", log=q)
    J.rename(g, "Mod A v2", "Mod A", log=q)          # not enabled: plain folder rename
    assert snap(g) == before, "game not restored after rename"
    try:
        J.rename(g, "Mod A", "Mod B", log=q); raise AssertionError("rename onto an existing folder")
    except J.JSGMEError:
        pass
    shutil.rmtree(tmp)
    faults_1201()
    real = Path(r"M:\SteamLibrary\steamapps\common\IL-2 Sturmovik Battle of Stalingrad")
    msg = ""
    if (real / "MODS" / "JSGME.ini").exists():
        en = J.enabled(real)
        n = {m: sum(1 for l in J._log_lines(real, m) if l and not l.startswith("NEWFLDR|")) for m in en}
        msg = f"; real install read-only: enabled {n}"
    print("jsgme tests OK: activate/backup/log/NEWFLDR, dependency refusal, ordered disable, byte-exact restore, hard links for assets / copies for text, rename with records" + msg)


def faults_1201():
    """1 Dec player report: stale hard links from an earlier mount, a pack another mod manager copied in, a copy fault
    mid-mount, and a game folder deep enough that JSGME / OvGME paths pass 259 characters"""
    q = lambda *a, **k: None
    tmp = Path(tempfile.mkdtemp(prefix="jsgme_f_"))
    # game root ~120 characters, mod file 150 deep: the launcher must not care about MAX_PATH
    g = tmp / ("SteamLibrary_" + "x" * 40) / "steamapps" / "common" / "IL-2 Sturmovik Battle of Stalingrad"
    (g / "data").mkdir(parents=True)
    (g / "data" / "startup.cfg").write_text("orig cfg")
    (g / "awards_preview.jpg").write_bytes(b"other mod jpg")
    M = g / "MODS" / "Pingu's Jungle Hawks v2.7"
    deep = Path("data/scg/22/templates/1201/15000/0") / ("dday-attack-fighter-proximity-direct_p00-1201-v1_proximity-"
                                                         "direct_r00-1201-15-v1_proximity-direct_m00-1201-15-v1.mt")
    J._lp(M / deep.parent).mkdir(parents=True)
    J._lp(M / deep).write_bytes(b"template")
    (M / "awards_preview.jpg").write_bytes(b"jh jpg")
    (M / "data" / "many").mkdir(parents=True)
    for i in range(150):
        (M / "data" / "many" / f"f{i:03}.dds").write_bytes(b"d" * (i + 1))
    before = snap(g)
    n, far = J.tool_path_limit(g, M.name)
    assert n > J.TOOL_MAX_PATH and far.endswith(deep.name), (n, far)
    J.activate(g, M.name, log=q)
    assert J._lp(g / deep).read_bytes() == b"template"
    # stale links: the log is lost while the files stay mounted (launcher killed, records wiped)
    (g / "MODS/!INSTLOGS" / f"{M.name} install.log").unlink()
    assert os.path.samefile(g / "data/many/f000.dds", M / "data/many/f000.dds")
    got = []
    J.activate(g, M.name, log=got.append)
    assert any("earlier mount" in l for l in got), got
    assert not (g / f"MODS/!BACKUP/data/many/f000.dds.{M.name}").exists(), "own file backed up as an original"
    J.deactivate(g, M.name, log=q)
    assert snap(g) == before, "stale-link remount did not restore the game"
    # another mod manager copied the pack in (real copies, no JSGME log): refused, nothing touched
    (g / "data" / "many").mkdir(exist_ok=True)              # empty folder left by the stale-link mount
    for f in (M / "data" / "many").iterdir():
        shutil.copyfile(f, g / "data" / "many" / f.name)
    try:
        J.activate(g, M.name, log=q); raise AssertionError("foreign install not refused")
    except J.JSGMEError as e:
        assert "another mod manager" in str(e)
    assert not J.is_enabled(g, M.name)
    shutil.rmtree(g / "data" / "many")
    assert snap(g) == before
    # copy fault part-way: everything placed so far comes back out, the message names cause and fix
    real_place, calls = J._place, {"n": 0}

    def bad(s, d, link):
        calls["n"] += 1
        if calls["n"] == 60:
            raise OSError(None, "in use", str(d), 32)
        real_place(s, d, link)
    J._place = bad
    try:
        J.activate(g, M.name, log=q); raise AssertionError("fault not raised")
    except J.JSGMEError as e:
        assert "in use by another process" in str(e) and "Revert to vanilla" in str(e), str(e)
    finally:
        J._place = real_place
    assert not J.is_enabled(g, M.name) and snap(g) == before, "fault did not roll back"
    assert "JSGME and OvGME stop at 259" in J.explain(OSError(None, "x", "C:\\a", 3))
    shutil.rmtree(J._lp(tmp))
    print("jsgme fault tests OK: 150-deep file under a long root, stale links, foreign install refused, rollback")


main()
