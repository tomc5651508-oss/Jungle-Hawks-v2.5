r"""offline tests for the mod selector (jh_installer.pyw: mod_set, mod_set_problems, launch_plan, play(mods=...),
recover) on a temp game folder. IL-2 and Steam are not started: il2_running / start_il2 / prepare_vr are stubbed."""
import importlib.machinery
import importlib.util
import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
tmp = Path(tempfile.mkdtemp(prefix="modset_t_"))
os.environ["JH_INSTALLER_HOME"] = str(tmp / "home")
_l = importlib.machinery.SourceFileLoader("jh_installer", str(HERE / "jh_installer.pyw"))
J = importlib.util.module_from_spec(importlib.util.spec_from_loader("jh_installer", _l))
sys.modules["jh_installer"] = J
sys.path.insert(0, str(HERE))
_l.exec_module(J)
import jsgme  # noqa: E402

checks = 0


def check(ok, what):
    global checks
    if not ok:
        raise SystemExit("FAILED: " + what)
    checks += 1
    print("PASS", what)


JH, EAF, BBAI, LIST, DELTA = ("Pingu's Jungle Hawks v2.7", "The 8th Airforce", "Pingus Better BoX AI 2 - vanilla",
                              "Pingu's vanilla AI + FX - loader list", "JH B17 Waist Interior 1211 - v2.7.3 DELTA")
JH_INI = ("[loader]\r\nauto_load=0\r\n[multiplayer]\r\nhandshake=1\r\nstrict=1\r\nkick=1\r\n[plugins]\r\nbbai=1\r\n"
          "jhhud=1\r\njhdeck=1\r\njhfm=1\r\n")


def put(game, mod, rel, data=b"x"):
    f = game / "MODS" / mod / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(data if isinstance(data, bytes) else data.encode())


def make_game():
    game = tmp / f"game{checks}"
    (game / "bin" / "game").mkdir(parents=True)
    (game / "data").mkdir()
    (game / "data" / "startup.cfg").write_text("[KEY = system]\n\tmodes = 0\n[END]\n")
    (game / "MODS").mkdir()
    put(game, JH, "bin/game/gbml.ini", JH_INI)
    put(game, JH, "bin/game/winmm.dll")
    for d in ("bbai", "jhhud", "jhdeck"):            # jhfm missing on purpose
        put(game, JH, f"bin/game/gbml/{d}.dll")
    put(game, JH, "data/Audio/MasterBank.bank", b"jhbank")
    put(game, JH, "data/a.txt", "jh")
    put(game, DELTA, "data/a.txt", "delta")
    put(game, EAF, "bin/game/gbml.ini", "[multiplayer]\r\nstrict=1\r\n[plugins]\r\nplaneint=1\r\njhfm=1\r\n")
    put(game, EAF, "bin/game/gbml/jhfm.dll")
    put(game, EAF, "bin/game/gbml/planeint.dll")
    put(game, EAF, "bin/game/winmm.dll")
    put(game, BBAI, "bin/game/gbml.ini", "[plugins]\r\nbbai=1\r\n")
    put(game, BBAI, "bin/game/gbml/bbai.dll")
    put(game, BBAI, "bin/game/winmm.dll")
    put(game, LIST, "bin/game/gbml.ini", "[loader]\r\nauto_load=0\r\n[plugins]\r\nbbai=1\r\nimpactfx=1\r\n")
    (game / "data" / "a.txt").write_text("stock")
    return game


def main():
    J.vanilla_folders = lambda: {EAF, BBAI, LIST}
    J.prepare_vr = lambda game, vr, progress=None: None
    started = []
    J.start_il2 = lambda game, route=None: started.append(route)
    J.time.sleep = lambda s: None

    g = make_game()
    check(J.mod_set(g) == [JH], "never chosen: Play loads Jungle Hawks alone (old Play)")
    J.save_mod_set([EAF, BBAI])
    check(J.mod_set(g) == [EAF, BBAI], "saved choice is used")
    J.save_mod_set([EAF, "Gone Mod"])
    check(J.mod_set(g) == [EAF], "a saved folder no longer in MODS is dropped")
    J.save_mod_set([])
    check(J.mod_set(g) == [], "no mods saved = stock game")
    check(J.mod_set_problems(g, [JH, EAF]) and J.mod_set_problems(g, [JH, "Pingu's Jungle Hawks v2.7.3 Dev 19"]),
          "Jungle Hawks + stock-game mod, and two Jungle Hawks folders, are refused")
    check(J.mod_set_problems(g, [JH, DELTA]) == [] and J.mod_set_problems(g, [EAF, BBAI, LIST]) == [],
          "Jungle Hawks + delta, and stock-game mods together, are allowed")

    p = J.launch_plan(g, [EAF, BBAI, LIST], multiplayer=True)
    check(p["gbml_src"] == LIST and set(p["gbml_covered"]) == {EAF, BBAI},
          "plan: the last gbml.ini in mount order wins, the others are reported as covered")
    check([x["name"] for x in p["plugins"]] == ["bbai", "impactfx", "planeint", "jhfm"] and not p["plugins"][1]["dll"],
          "plan: winning gbml.ini + the 8th AF's planeint/jhfm merged in, impactfx flagged without a DLL")
    check(p["unlisted"] == [] and p["mp"]["strict"] == "1" and ("The 8th Airforce", "multiplayer", "strict", "1")
          in p["gbml_merged"], "plan: nothing left unstarted; 8th AF's strict=1 filled in")
    check(p["modes"] == 1 and p["modes_now"] == 0, "plan: Mods ON needed, startup.cfg has 0 now")
    p = J.launch_plan(g, [JH], multiplayer=True)
    pl = {x["name"]: x for x in p["plugins"]}
    check(pl["jhhud"]["mp_off"] and not pl["jhhud"]["on"] and pl["bbai"]["on"] and not pl["jhfm"]["dll"],
          "plan MP: jhhud off for multiplayer, bbai on, jhfm without DLL flagged")
    check(p["mp"]["strict"] == "1" and p["loader"] == JH, "plan: strict and loader source read")
    p = J.launch_plan(g, [JH, DELTA])
    check(p["overlaps"] == [(DELTA, JH, 1)] and p["order"] == [JH, DELTA], "plan: Jungle Hawks first, file overlaps counted")
    p = J.launch_plan(g, [EAF, BBAI])
    check(p["overlaps"] == [], "plan: identical loader files and the merged gbml.ini are not reported as overlaps")

    seq = iter([False, True, False])          # pre-check, started, closed
    J.il2_running = lambda: next(seq, False)
    seen = {}
    real_dir = J.check_jh_files

    def spy(game, mod):
        seen["a"] = (g / "data" / "a.txt").read_text()
        seen["rec"] = J.load_json(J.STATE, {}).get("_mounted_by_launcher")
        seen["on"] = jsgme.all_enabled(g)
        real_dir(game, mod)
    J.check_jh_files = spy
    J.play(g, mods=[JH, DELTA])
    check(seen["on"] == [JH, DELTA] and seen["a"] == "delta", "play: Jungle Hawks then the delta on top, delta's file wins")
    check(seen["rec"].get("mod") == JH and seen["rec"].get("extra") == [DELTA], "play: launcher record lists both")
    check(jsgme.all_enabled(g) == [] and (g / "data" / "a.txt").read_text() == "stock",
          "play: both taken out after IL-2 closed, stock file back")
    check(J.modes_state(g) == 1 and "_mounted_by_launcher" not in J.load_json(J.STATE, {}), "modes = 1, record cleared")
    J.check_jh_files = real_dir

    seq = iter([False, True, False])
    live_ini = {}
    J.prepare_vr = lambda game, vr, progress=None: live_ini.setdefault(
        "t", (g / "bin" / "game" / "gbml.ini").read_text())
    J.play(g, mods=[EAF, BBAI], multiplayer=True)
    t = live_ini["t"]
    check("bbai=1" in t and "planeint=1" in t and "jhfm=1" in t and "strict=1" in t,
          "play: mounted gbml.ini = Better BoX AI's list + the 8th AF's plugins and strict")
    check("planeint" not in (g / "MODS" / BBAI / "bin" / "game" / "gbml.ini").read_text(),
          "play: the gbml.ini in MODS is not changed")
    J.prepare_vr = lambda game, vr, progress=None: None
    check(jsgme.all_enabled(g) == [] and not (g / "bin" / "game" / "gbml.ini").exists(),
          "play: stock-game mods without Jungle Hawks mount and come out")

    seq = iter([False, True, False])
    J.play(g, mods=[])
    check(J.modes_state(g) == 0 and jsgme.all_enabled(g) == [], "play with no mods: Mods OFF, nothing mounted")

    try:
        J.play(g, mods=[JH, EAF])
        check(False, "clash refused")
    except RuntimeError as e:
        check("stock-game mod" in str(e) and jsgme.all_enabled(g) == [], "play refuses Jungle Hawks + stock-game mod, nothing mounted")

    # crash mid-game: the launcher closed with mods mounted -> recover takes extras then Jungle Hawks out
    J.il2_running = lambda: False
    jsgme.activate(g, JH, log=lambda m: None)
    jsgme.activate(g, DELTA, log=lambda m: None)
    st = J.load_json(J.STATE, {})
    st["_mounted_by_launcher"] = {"game": str(g), "mod": JH, "extra": [DELTA]}
    J.save_state(st)
    J.recover()
    check(jsgme.all_enabled(g) == [] and (g / "data" / "a.txt").read_text() == "stock",
          "recover: extras then Jungle Hawks taken out after a crash")

    jsgme.activate(g, EAF, log=lambda m: None)            # enabled in JSGME by the player
    J.save_mod_set([JH])
    check(EAF in J.mod_set(g) and J.mod_set_problems(g, J.mod_set(g)),
          "a mod enabled in JSGME is always in the set (it is in the game), and its clash is reported")

    comps = json.loads((HERE / "components.json").read_text(encoding="utf-8"))["components"]
    ad = next(x for x in comps if x["id"] == "addon_8th_hsd_skins")
    cred = (HERE / ad["credits"]).read_text(encoding="utf-8")
    check("54 skins, 19 authors" in cred and ad["credits_url"] in cred and cred.count("[HSD id ") == 54,
          "HSD skins: credits file lists 54 skins, 19 authors and the HSD site")
    check(ad["folders"][0] not in J.vanilla_folders() and J.mod_set_problems(g, [EAF, ad["folders"][0]]) == []
          and J.mod_set_problems(g, [JH, ad["folders"][0]]) == [], "HSD skins: load with The 8th Airforce or Jungle Hawks")
    check(J.Installer(comps, g).status(ad) == "Not installed" and ad["tag"] != "latest",
          "HSD skins: not installed by default, own release tag")
    print(f"{checks} checks passed")


if __name__ == "__main__":
    main()
