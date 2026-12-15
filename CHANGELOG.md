Pingu's Jungle Hawks - changelog

MOD

JH v2.7.19  (15 Dec 2026)  (WT track)
- Multiplayer: AI planes flown by the server now use the Jungle Hawks flight models and AI. Before, the server flew
  them with the stock AI, and the B-17 with the Pe-2 flight model.
- SERVER ADMINS: the server and every player must update together. Old and new versions do not match, and the
  server kicks players who do not match.
  1. Put the same mod version on the server as the players have, and enable it there.
  2. Mods ON for the server: data\startup.cfg, section [KEY = system], modes = 1.
  3. Check bin\game\gbml.ini. The file in this update already has these lines. A server with a gbml.ini of its
     own must add them by hand:
       [multiplayer]
       handshake=1
       [server]
       enabled=1
       [server_plugins]
       serverfiles=1
       jhfm=1
       bbai=1
  4. Restart DServer.exe.
  5. bin\game\gbml_server_log.txt must end with "server: 3 plugin(s) running, 0 refused or failed".
  If the AI causes trouble on the server, set bbai=0 under [server_plugins]: the flight models stay on.
- AI attacks out of the sun and sun glare in AI aiming stay off on the server.
- Tested offline only: the server program starts with all three plugins. No mission was flown on a server.
- Credit: AAA mod by Stonehouse, portions used with permission:
  https://forum.il2-series.com/topic/441-mod-aaa-mod-and-mods-relating-to-aaa/
- Required update; online, every player and the server need v2.7.19.

JH v2.7.18  (15 Dec 2026)  (WT track)
- Multiplayer fix: B-17 gunners (for example the top gunner) no longer float or sit out of place in multiplayer.
- SERVER ADMINS: the server must install this update too. Without it the fix does nothing for the players.
  1. Put the same mod version on the server as the players have, and enable it there.
  2. Mods ON for the server: data\startup.cfg, section [KEY = system], modes = 1.
  3. Check bin\game\gbml.ini. The file in this update already has these lines. A server with a gbml.ini of its
     own must add them by hand:
       [multiplayer]
       handshake=1
       [server]
       enabled=1
       [server_plugins]
       serverfiles=1
  4. Restart DServer.exe.
  5. The loader log in bin\game (gbml_server_log.txt or gbml_log.txt) must show "serverfiles 1.0.0 installed".
- B-17s flown by the server (AI) still use the stock AI and the Pe-2 flight model.
- Tested offline only, not yet in a real multiplayer session.
- Required update; online, every player and the server need v2.7.18.

JH v2.7.17  (15 Dec 2026)  (WT track)
- Torn breakups on the Ki-43, Ki-61, Wirraway and Beaufort: torn skin and bent spars instead of clean cuts.
- Not flown before release.
- Required update; online, every player and the server need v2.7.17.

JH v2.7.16  (15 Dec 2026)  (WT track)
- Torn breakups on the Wildcat, Corsair, A6M2, A6M3, A6M5, Val and Betty: torn skin and bent spars instead of clean
  cuts, with floating bits cleaned up.
- Damage visibility fix on 18 planes: struts, wires, interior and engine parts no longer vanish when hit.
- Break fixes: the A6M3 tail and the A6M2 and Val wing roots corrected, where parts were left hanging.
- B-17 crew: the nose gunner kneels inside the nose with his hands on the gun, the waist gunners hold their grips, the
  top gunner stands in the dome.
- B-17 nose art shown in white, with the squadron code staying red. Each career aircraft has its own picture.
- Not flown before release.
- Required update; online, every player and the server need v2.7.16.

JH v2.7.15  (15 Dec 2026)  (WT track)
- B-17 damage: ribs, wiring, bomb bay, engines and crew equipment stay visible in the holes. Before, the game removed
  them as soon as that part was hit.
- B-17 pilot, copilot and nose crew wear the officer cap.
- B-17 belongs to USA in the menus and missions (was Soviet Union), so the crew speak English.
- Not flown before release.
- Required update; online, every player and the server need v2.7.15.

JH v2.7.14  (14 Dec 2026)  (WT track)
- Engine fire: radial, cowl and inline engine fire, exhaust heat haze and engine failure smoke trail aft along the
  aircraft. Bullet hit puffs: direction corrected by 90 degrees.
- Fire smoke (engine, fuel, burning aircraft) lasts about 2.5 times as long, with the same calculated particle count.
- Close engine flames are drawn to 400 m (was 105 m) and fade out between 250 m and 400 m.
- Not flown before release.
- Required update; online, every player and the server need v2.7.14.

JH v2.7.13  (14 Dec 2026)  (WT track)
- B-17: removed torn-break struts and skin bits that floated in the air after a wing, tailplane or wing-root break
  (LOD 0/10/20).
- Required update; online, every player and the server need v2.7.13.

JH v2.7.12  (14 Dec 2026)  (WT track)
- Engine fire: much denser radial engine fire and cowl flame ring (Astra effects).
- Heat haze behind burning radial engines kept.
- B-17: torn wing, tailplane and rear fuselage breaks (bent struts, wiring, burnt and bare-metal lips), loose parts
  much reduced, a few small bits remain.
- Flak hits: new torn-hole art for all aircraft (varied rims, peeled panels, soot, see-through on the largest).
- Required update; online, every player and the server need v2.7.12.

JH v2.7.11  (14 Dec 2026)  (WT track)
- B-17: wing break-off cuts straight with caps, engines stay on the inner wing.
- B-17: pale patches through damage holes fixed (matt interior walls, dark inner layer).
- Required update; online, every player and the server need v2.7.11.

JH v2.7.10  (11 Dec 2026)  (WT track)
- B-17: the waist behind the gunner ports now shows a proper interior instead of white.
- B-17: removed the leftover belly gun bay.
- Required update; online, every player and the server need v2.7.10.

JH v2.7.9  (10 Dec 2026)  (WT track)
- Engine and exhaust fire streams now trail back in the slipstream instead of pointing sideways, with a blue to
  orange to smoke colour.
- Fixed seams and creek edges on river delta fans.
- Forest ground texture repeats less.
- AI no longer chases into the back of its target at full throttle; it throttles back on a fast closure and breaks
  off instead of ramming.
- Required update; online, every player and the server need v2.7.9.

JH v2.7.8  (10 Dec 2026)  (WT track)
- Fixed trees popping in at the bottom of the screen when zoomed in.
- Required update; online, every player and the server need v2.7.8.

JH v2.7.7  (10 Dec 2026)  (WT track)
- Dogfight AI: AI pilots stop being sent again and again after a plane that is already shot down, a flight that is
  out of ammunition goes home instead of turning back into the fight, and your wingman no longer drops enemies that
  were ordered onto you or him.
- Engine fires: denser flames and smoke, the fuel stream and exhaust jet stay behind the engine at speed instead of
  standing out sideways, a visible blue ring and jet at the cowl, and scorch marks that appear sooner and larger.
- Sharper skins on the B-17E, the A6M5 and the A6M3 Otsu (they had been built from low-resolution copies).
- River plumes at the coast fade out softly instead of ending in a hard edge.
- Forest floor under the trees is now a dark canopy colour, so forests no longer look thin from above.
- Contains the v2.7.6 crash fix. Required update; online, every player and the server need v2.7.7.

JH v2.7.6  (10 Dec 2026)  (WT and 1946 tracks)
- Fixes the crash at mission start on IL-2 game build 20261204. In v2.7.5 the loose-map and plane-script plugins
  (loosemaps.dll, planeint.dll) jumped to the wrong address when a mission loaded. Nothing else changed.
- Required update: the launcher installs it even if an earlier update was skipped.
- Online: every player and the server need v2.7.6.

JH v2.7.5  (9 Dec 2026)  (WT and 1946 tracks)
- For the IL-2 game update of 9 Dec 2026 (game build 20261204). The mod loader and every Jungle Hawks plugin
  (AI, flight models, Impact FX, crews, carrier decks, HUD, loose maps, plane scripts, mouse aim, A6M5 slot, voices)
  are moved to the new game build. On the old files the game starts without the plugins. Nothing else changed.
- Required update: the launcher installs it even if an earlier update was skipped.
- Online: every player and the server need v2.7.5.

JH v2.7.4  (2 Dec 2026)  (WT track)
- Dogfight AI, round 2: the AI no longer gives orders to the player's own flight (no more "disengage" calls to
  your wingman), and wingmen keep their attack target during long chases instead of being re-ordered every few
  seconds. Contains all v2.7.3 fixes.
- Online: bbai.dll and bbai.ini changed, so every player and the server need v2.7.4.

JH v2.7.3  (2 Dec 2026)  (WT track)
- Multiplayer works again. Since the 26 Nov game update the loader refused online sessions ("MULTIPLAYER BLOCKED:
  jhhud, jhdeck did not start"). Both plugins start now.
- Carrier decks: aircraft stand, take off and land on stationary carriers (the deck plugin had never installed).
- Wingmen keep clear of terrain in formation and hold off when the leader lands. Dogfight AI: climb before steep
  terrain, no attack or rejoin orders on the ground or in the climb-out, steadier hand-offs.
- Rivers back to the Jungle Hawks 1.1 look, without the teal squares along the rivers. River mouths grade to
  clear water at the coast with a plume in the sea; tall grass and sparse mangrove-like trees in the deltas.
- Airfield ground tiles without the dark seam lines.
- Palms, undergrowth and other Jungle Hawks objects no longer pop in and out as the view turns.
- F4U Corsair: no stepped bands on the gunsight glass.
- Online: plugin files changed, so every player and the server need v2.7.3.

JH v2.7.2  (2 Dec 2026)
- Fixed the rows of "Object undefined" message boxes with unreadable text at mission start. They came up when a
  Ki-21, D3A Val, Ki-43 or A6M5 carried bombs: five bomb script names were too long for the game to read. The
  bombs load again on these aircraft (WT track).
- Ki-21: the nose gunner and the right waist gunner sit inside the hull. Ki-21 and G4M Betty gunners wear
  Japanese flight gear (WT track).
- Guadalcanal and Kokoda terrain, second pass: river deltas at the mouths of the wider rivers, rivers led round
  the New Guinea airfields and away from huts and buildings, ground tiles without straight pale seams,
  soft-edged tracks, Allied jeeps, trucks, bowsers and crates at the Allied airfields. Guadalcanal huts and
  tents are back at their old height.
- Kokoda: cane grass, leaning trees and lianas on the river banks, Port Moresby ground colour, darker rivers,
  smaller sun glint on water, darker far forest.
- Online: plane scripts changed, so every player and the server need v2.7.2.

JH v2.7.1  (1 Dec 2026)
- Installs in deeper game folders with JSGME and OvGME: the deepest file is 5 characters shorter. These tools stop
  at 259 characters, so the IL-2 folder path can now be up to 82 characters (the default Steam path is 81).
  The 73 Normandy "dday" mission templates are removed; no Jungle Hawks squadron uses them.
- Preview pictures and the CHANGES / CREDITS / README text files are in the documentation folder now, so they
  are no longer copied into the IL-2 folder and do not collide with other mods.
- Guadalcanal: smoother rivers and coast, denser forest, palms and undergrowth, a camp at Henderson Field, and the
  old huts and tents stand on the ground again (they were under it).
- Kokoda (New Guinea) terrain: rivers, coast, forest and ground objects reworked the same way as Guadalcanal.
- Jungle sounds on the ground: birds and insects by day, crickets at night (spring to autumn).
- Fire flames and smoke follow the airflow (Impact FX 2.6.57) (WT track).
- F4F Wildcat: pilot head position in the cockpit corrected (WT track).

JH v2.7.0  (28 Nov 2026)
- Stock Hurricane Mk.II is flyable again with Jungle Hawks enabled: hangar, QMB and missions, including the
  25 Nov game update's Hurricane entries.
- Fire smoke at speed is now one continuous trail instead of a chain of separate puffs (WT track).
- Engine-fire sparks are fewer and smaller, and stay at the flame and smoke edge around the engine
  (Impact FX 2.6.56, WT track).

JH v2.6.21  (27 Nov 2026)  (WT track)
- Parts that break off now take the right pieces with them: engine blocks, cowls and gear no longer fly off
  whole, and damage holes show an inside skin on 19 aircraft.
- F4F Wildcat: ailerons work again.
- Impact FX 2.6.54: new engine and fuel fires with flames, smoke trails and spreading fire.

JH v2.6.20  (26 Nov 2026)
- Sound rework for the IL-2 update of 25 Nov: every gun now layers a real recorded round (crack, pressure
  pulse, outside reverb), cockpit nose and gunner guns get a breech clack, and bombs and hits carry an extra
  layer under the stock sound.
- The sound bank is rebuilt on the new game bank, so no sounds go missing after the game update.
- Sounds from VSM Sound Mod v7.5, used with credit.

JH v2.6.19  (25 Nov 2026) - REQUIRED
- Mod plugins and the mod loader (GBML 1.6.0 by Dusty) updated for the IL-2 game update of 25 Nov. Without this
  update the Jungle Hawks plugins do not load on the new game version.

JH v2.6.18  (24 Nov 2026)
- A6M2 Zero: engine cannons fire again (cannon belt back to the correct 20 mm rounds) (WT track).
- A6M3 Zero: guns, belts and gun positions back to the known-good setup (WT track).
- TBF-1C Avenger: fixed error #10003 that stopped owners flying it.

JH v2.6.17  (24 Nov 2026)
- B-17: tail gunner now kneels inside the tail facing aft, ball gunner now sits curled inside the ball
  turret. Both were outside the aircraft in v2.6.15. Waist, radio, nose and top gunners unchanged (WT track).
- Smaller gun muzzle flashes: flash, glow and gun smoke cut back to a small step above the stock game
  (WT track).

JH v2.6.16  (23 Nov 2026)
- Beaufort: crew positions fixed, nose gunner in the nose, stray waist gunner removed (WT track).

JH v2.6.15  (23 Nov 2026)
- Gunsights re-aligned to the gun line on the Zeros, Ki-43, Ki-61, Ki-46, TBF, Wildcat and Beaufighter.
- New 100 mil Mk 8 reticle on the Corsair, Wildcat and Avenger; larger sight glass on the Wildcat and
  Avenger so the whole reticle shows, and the Avenger's eye and sight line raised 40 mm.
- B-17 squadrons are now playable in New Guinea and Guadalcanal careers.
- B-17 crew now sit inside the aircraft (waist, tail, nose, ball, radio) (WT track).
- B-17: prop blur discs fixed on all four engines.
- Japanese ground forces (WT track): Ha-Go, Chi-Ha and Shinhoto Chi-Ha tanks, Type 94 trucks, Japanese AA
  guns, field guns and Type 97 MGs now stand in for the German models in New Guinea and Guadalcanal
  careers; Guadalcanal bunkers are now dug-in Japanese gun and MG pits.
- AI flights now climb over terrain instead of flying into mountains (WT track).
- In-air starts now begin about 15 km from the target.

JH v2.6.14  (23 Nov 2026)
- Bullet holes on 19 planes now show a dark interior instead of open sky.
- Corsair: the mirrors now show a live reflection.

JH v2.6.13  (23 Nov 2026)
- B-17: all seven crew stations lined up; the ball, radio and nose gunner views sit at the gunner's eye,
  and the ball and top gunners turn with their turrets.

JH v2.6.12  (22 Nov 2026)
- Aircraft fire and smoke retuned: new fire and smoke particles for burning planes.
- B-17: gunners line up with their guns again.

JH v2.6.11  (22 Nov 2026)
- Career: generated missions no longer fill the sky with WW1 Nieuport 28s; the right squadrons fly again.

JH v2.6.10  (22 Nov 2026)
- Prop blur fixed: blur discs on multi-engine planes (B-17, Ki-45, G4M, Ki-21 and others) now sit on the
  prop axis, single-engine blades spin the same way as their blur, no 4-blade blur ghost on 3-blade props
  (F4F, F4U), and the missing blur textures on the A6M2, Ki-61 and Ki-43 are back.
- Corsair: belly panels no longer break into shards when the cowl flaps open.
- TBF Avenger: fixed the #10003 load error; the torpedo is on the stock loadout.
- Online: the Bean Bot server runs v2.6.10, so update before joining.

JH v2.6.9  (21 Nov 2026)
- Corsair: the gunsight now uses the P-47's Mk VIII mil ring.
- Japanese fighters' in-game markers now read Zero, Oscar and Tony instead of their host plane names.
- Online: the Bean Bot server runs v2.6.9, so update before joining.

JH v2.6.8  (21 Nov 2026)
- B-17: the gunners sit at their stations and stay put; only the guns turn.
- Online: the Bean Bot server runs v2.6.8, so update before joining.

JH v2.6.7  (21 Nov 2026)
- A6M3 Zero: back to its last good gun setup (Type 97 machine guns, with their earlier positions and load
  counts).
- Online: the Bean Bot server runs v2.6.7, so update before joining.

JH v2.6.6  (21 Nov 2026)
- Japanese planes (A6M2, A6M3, A6M5, Ki-43, Ki-61, Ki-45, D3A, B5N, G4M, Ki-21 and the rest): guns are back
  at their host plane's own positions, with its own load counts (rounds per gun and ammo weight). They keep
  their Japanese gun names and pictures. Fixes guns that would not fire and the hang at mission start.
- Online: the Bean Bot server runs v2.6.6, so update before joining.

JH v2.6.5  (20 Nov 2026)
- A6M2 Zero fires again: its trigger was still wired the Fw 190 way, which its host plane ignores. Every
  Japanese plane and turret was audited for the same kind of left-over gun settings; the A6M2 cannon
  modes and the Ki-61 pod and wing gun modes are fixed too.
- A6M3: cannon set back to the Type 99-1 (the likely cause of the crash at mission start).
- Corsair and Wildcat cockpits: glass no longer frosted, and the cockpit has less contrast and glare.
- Gunsights lined up: Dauntless telescope, Ki-43, Ki-61 and Ki-45.
- Dauntless, Mustang and Avenger: the outside model no longer shows in the cockpit with the Aces
  cockpits on.
- Online: the Bean Bot server runs v2.6.5, so update before joining.

JH v2.6.4  (20 Nov 2026)
- Corsair: the gunsight now lines up. The eye sits on the sight line, the reticle lies on the
  reflector glass, and the double cockpit from the outside model stays gone.
- Online: the Bean Bot server runs v2.6.4, so update before joining.

JH v2.6.3  (20 Nov 2026)
- New plugin "jhradio": an SRS radio panel on the briefing screen (key O) for multiplayer. Pick radio 1,
  radio 2 or intercom, change channel and volume, mute. Needs the IL-2 SimpleRadio Standalone client
  (controls set to HOTAS); talk with your SRS PTT key. Off by default: turn it on in the launcher's
  Plugins tab. It does nothing in single player.
- Corsair and Avenger: the outside model's cockpit no longer draws over the cockpit view.

JH v2.6.2  (20 Nov 2026)
- Guadalcanal campaign: Japanese squadrons fly from their own airfields (Rekata Bay and Santa Isabel
  South) instead of the old airfield location.
- Japanese squadrons no longer show German insignia.
- Every added Japanese plane and turret uses its host airframe's stock guns and ammunition, with
  historical loads.
- Cockpit glass fixed in 7 cockpits, including the Wildcat and Corsair.

JH v2.6.1  (19 Nov 2026)
- The 7.7 mm green tracer guns from v2.6 were rolled back. The Zeros (A6M2, A6M3, A6M5) use stock
  machine guns with stock ammunition.

JH v2.6 - "stuff i forgot to merge lol" update  (19 Nov 2026)
- Japanese 7.7 mm machine guns had no ammunition (they were fed .303 / 7.69 mm rounds). They now fire
  7.7 mm rounds with a green tracer, on the fighters (A6M2, A6M3, A6M5) and the bomber turrets
  (D3A, G4M, Ki-21, Ki-45).
- B-17 crew seating fixed.
- Guadalcanal campaign: historical objectives.

JH v2.5.5  (19 Nov 2026)
- planeint 1.5.2: online, the modified planes skip the plane-script check in sessions the GB Mod
  Loader handshake verified (fixes #10003 when spawning on a JH server). gbml_log shows scriptcrc 1.5.2.

JH v2.5.2  (19 Nov 2026)
- Gun belts now match each gun's calibre on 9 planes.
  Japanese 7.7 mm guns fire 7.7 mm rounds (they had 7.92 / 7.62 mm),
  the Ho-103 fires 12.7 mm (it had 20 mm), the IL-2's M2 fires 12.7 mm (it had 20 / 23 mm).

JH v2.5.1  (18 Nov 2026)
- Fixed the swapped planes failing to load (#10003): planeint now mode = uniform.

JH v2.5  (18 Nov 2026)
- Public release of JH v2.5.

INSTALLER / LAUNCHER

1.0.29
- Optional install: 54 historical squadron skins for The 8th Airforce, by 19 authors of the HSD skin catalogue
  (https://hsd-online.net). Not ticked by default; 0.85 GB download, 1.2 GB in MODS. CREDITS on the Install page
  lists every skin with its author. Use it together with The 8th Airforce (tick both in Choose mods). If Jungle
  Hawks is loaded at the same time, the P-47 and P-51 skins also show on its Corsair and Wildcat.

1.0.28
- Choose mods (Play page): tick which folders from your MODS folder Play loads, for example Jungle Hawks
  with a delta on top, or the stock-game mods (The 8th Airforce, Better BoX AI 2, Impact FX, Sound Rework)
  without Jungle Hawks. Jungle Hawks and the stock-game mods replace each other's files, so ticking one
  unticks the other, and only one Jungle Hawks folder loads at a time. Nothing ticked = stock IL-2 with
  Mods OFF. A folder already enabled in JSGME stays ticked, because it is in the game anyway.
- PLAY SINGLEPLAYER / PLAY MULTIPLAYER first open a launch window that shows what IL-2 will load before
  anything is mounted: the mods, the IL-2 Mods ON/OFF switch (startup.cfg modes), which mod's gbml.ini
  the GB Mod Loader uses and every plugin in it (on, off, off for multiplayer, or switched on but with no
  DLL), plugin DLLs the gbml.ini does not start, the multiplayer check settings (handshake, strict, kick)
  and the last fingerprint. It warns when one mod's gbml.ini covers another's, and when a mod replaces
  files of another. LAUNCH mounts and starts IL-2 as before; everything mounted is taken out again when
  the game closes (or on the next launcher start after a crash).
- Mods that each bring their own GB Mod Loader settings (gbml.ini) work together: the last one mounted
  covers the others, so the launcher adds the plugins and multiplayer settings the covered ones list and
  it lacks to the mounted copy (for example The 8th Airforce's planeint and jhfm under Better BoX AI's
  list). The mod folders themselves are not changed; the launch window lists what was added.
- If you never open Choose mods, Play loads Jungle Hawks alone, as before.

1.0.27
- Play works when a game subfolder (for example data\graphics\Skins) is a link or junction to another
  drive. Moving a game file into the JSGME backup and back across drives stopped the mount with
  "cannot move the file to a different disk drive"; it is now copied and then deleted. Revert to vanilla
  does the same.
- Updates are offered again after the Jungle Hawks folder was renamed from v2.5 to v2.7. The install
  record still named the old v2.5 folder, so the launcher took Jungle Hawks for removed and offered no
  update from v2.7.1 on. The record now follows the renamed folder.

1.0.26
- The mod folder in MODS is now "Pingu's Jungle Hawks v2.7" (was "Pingu's Jungle Hawks v2.5"). The launcher
  renames an existing install once, also when it is enabled in JSGME (its JSGME records are renamed with it),
  so nothing has to be downloaded again. IL-2 must be closed for the rename; otherwise it is done on the next start.
- Mount fixes from a player report (OvGME errors "being used by another process" and "cannot find the path"):
  - Files left in the game by an earlier launcher mount (launcher closed during play, or its record lost) are
    found and replaced. Before, they were backed up as if they were game files.
  - When another mod manager (OvGME, or JSGME elsewhere) already copied Jungle Hawks into the game, Play stops
    and says to disable it there first. Two mod managers on the same files break both.
  - A copy that fails part-way takes the files already placed back out, and the message gives the cause
    (file in use, path too long, no write access, disk full) and the fix.
  - After Install / Update the launcher says to press PLAY. It names JSGME only when the IL-2 folder path is
    short enough for it (JSGME and OvGME stop at 259 characters; the launcher has no such limit).

1.0.25
- SRS radio: the Install page gets an SRS row. Get SRS downloads the IL2-SRS-AutoUpdater from
  riaanjutte/IL2-SimpleRadioStandalone (the maintained IL-2 SRS) and starts it; it updates the SRS already
  installed or installs a new one. The Play page SRS button starts this SRS, or shows Get SRS when it is not
  installed (an old 1.0.2 SRS counts as not installed).
- Uninstall: every installed mod on the Install page has its own Uninstall button. It removes only that mod
  (its MODS folder and its download), whatever is ticked. Refused while the mod is mounted or IL-2 runs.
- The ticks only choose what UPDATE TICKED downloads; the page now says so.

1.0.24
- Heavy Gun Sounds 2 (vanilla) is now Pingu's Sound Rework 2 - vanilla.

1.0.23
- Required updates: when the game itself changes and Jungle Hawks has to update to keep working, the update
  window has no SKIP and the update runs on the next start.
- Play now always switches modes = 1 back on (after Revert to vanilla it stayed off).

1.0.22
- Fixed: the A6M3 hanging the game when picked with the Aces cockpits on. The Aces cockpits now leave the
  A6M3 alone (it always uses the Jungle Hawks cockpit); every other plane still gets them.

1.0.21
- Fixed: with the Aces cockpits on, joining a server was refused (back to mode selection, no error). The
  mod loader checks the plane scripts again when you join, so the Aces gunsight lines now go in only after
  the join is verified, and Jungle Hawks' come back when the session ends, ready for the next join.
- With the Aces cockpits on, only their view lines are used (gunsight position, pilot head position, cockpit
  sphere): guns, belts and flight model always stay the current Jungle Hawks ones. Works with the new
  delta-only Aces pack (aces_gunsight_delta.json) and with older packs.
- Fixed the launcher log growing huge (one line per update tick after a download window was closed).

1.0.20
- Play page tidied: "Aces cockpits on top (singleplayer)" moved down under "Keep Jungle Hawks
  mounted"; VR stays beside the Play buttons on its own.
- Start SRS button: orange ring when the jhradio plugin is on; green ring and "SRS on" while the SRS
  client runs (checked every 5 s). With the plugin off there is no ring, and SRS can still be started.
- The Aces cockpits box shows only when the Aces cockpit folder was in MODS when the launcher started.
- Aces cockpits now work in Play Multiplayer too: for an online session the 5 plane scripts the Aces
  cockpits change (only their gunsight line) start as Jungle Hawks' own, so the mod loader's online check
  matches the server. Once the loader has done that check, the Aces gunsight lines go back in, so the sight
  lines up in the Aces cockpits online too.

1.0.19
- Play page "Aces cockpits" box (shown when the Aces cockpit folder is in MODS): ticked, Play rolls it
  in on top of Jungle Hawks and takes it off again when IL-2 closes. Left off for Play Multiplayer
  (its changed plane scripts would not match the server).
- SRS: "Start SRS" button and "SRS active" (green when the jhradio plugin is on) on the Play page; SRS
  client path in Settings (also used by the in-game START SRS button); Install page link to the SRS
  website.

1.0.18
- Fixed the launcher window crashing (a Tcl/Tk memory error) while IL-2 runs or an update checks: only
  the window's own thread touches the window now.
- When a Jungle Hawks update is out, a window says "Update to JH v2.x.x" with the changelog and
  UPDATE / SKIP buttons. SKIP hides that version; closing the window shows it again next start.
- A Jungle Hawks folder that is in MODS but was not installed by this launcher (copied by hand,
  or by an old installer) now shows "Update available" instead of "Not installed", so the update
  to the latest JH version is offered.

1.0.17
- The Play page shows the name of the installed Jungle Hawks update (JH v2.6 "stuff i forgot to
  merge lol" update).

1.0.16
- Steam copies always start through Steam, VR with OpenXR included (Launch in VR). Only non-Steam
  copies start Il-2.exe directly.

1.0.15
- Non-Steam IL-2: Play now starts the game itself (bin\game\Il-2.exe) instead of the 1C launcher.
  The 1C launcher tries to patch the game files from 1C's update server; with Jungle Hawks mounted
  those files are not stock, its download fails (HTTP 416) and the game dies with "alloc: invalid
  block". To update IL-2 itself, unload Jungle Hawks first, then run the 1C launcher.
- Downloads: an HTTP 416 on a part that is already complete is accepted instead of failing, and a
  part file held by another installer window or a virus scanner gets a clear message.

1.0.14
- VR runtime: new Auto setting (the default) picks from what the PC has: the active OpenXR runtime
  (SteamVR, Virtual Desktop, Meta, WMR, Pimax, Varjo...) and whether OpenComposite is switched on for
  all games. Settings shows what it found and which way VR will start.
- OpenXR now starts IL-2 directly with its VR switches instead of through Steam's VR mode, so SteamVR
  no longer starts alongside another runtime (black screen, "unsupported apptype 3" errors).
  With OpenComposite switched on for all games, the game's own openvr_api.dll is kept.

1.0.13
- Play page: VR tick next to the Play buttons. With it ticked, both Play buttons start IL-2 in VR.
- Settings: VR runtime, SteamVR (default) or OpenXR. SteamVR uses Steam's Launch in VR. OpenXR uses
  OpenComposite: the launcher downloads its openvr_api.dll once, swaps it into bin\game for that run
  and puts the game's own back when IL-2 closes.

1.0.12
- The Aircraft Info tab now hangs from the bottom edge, centred, so it no longer covers the title art.

1.0.11
- Play page: PLAY SINGLEPLAYER and PLAY MULTIPLAYER. Multiplayer switches off only jhhud and jhdeck
  (they do not start on the current IL-2 build, and a plugin that fails blocks online play) in the
  mounted gbml.ini; every other line stays as it is. Singleplayer puts them back.
- New Plugins tab: switch GB Mod Loader plugins and the multiplayer handshake settings, and see the
  last launch's multiplayer fingerprint or why multiplayer was blocked.

1.0.10
- Fixed silent guns: Play now checks the game is using Jungle Hawks' own sound bank before starting.
  Every Jungle Hawks gun sound lives only in that bank, so another bank (stock, Heavy Gun Sounds,
  The 8th Airforce, an older Jungle Hawks) meant guns firing with no sound. Play says what replaced it
  and points to Revert to vanilla. Also catches stock-game mods enabled in JSGME after Jungle Hawks.

1.0.9
- The 8th Airforce (B-17, stock game) can be downloaded from the Install page.
- Mods already installed in MODS now show ticked on the Install page. Pressing Update leaves
  ticked mods that are already current alone.
- Play refuses to start Jungle Hawks while a stock-game mod (Impact FX, Better BoX AI, Heavy Gun Sounds,
  The 8th Airforce) is enabled in JSGME, because they write the same files. Disable it or press Revert to vanilla.

1.0.8
- New "Revert to vanilla" button on the Play page: one press puts IL-2 back to stock.
  It unloads every mounted mod, puts the original game files back from MODS\!BACKUP
  (also backups whose mod log was lost, and half-finished mounts), moves loose mod loader files
  (winmm.dll, GBML.dll, gbml folder) out of bin\game, and sets modes = 0.
  Nothing is deleted: anything taken out goes to MODS\!VANILLA_REVERT_<date>. Play works again afterwards.
- Unload no longer stops at the first locked file: it retries, finishes the rest, and says what is left.
- Unload also finds Jungle Hawks when JSGME.ini is missing or out of step.

1.0.7
- Fixed "CERTIFICATE_VERIFY_FAILED" on some PCs: downloads now check certificates against Windows' own list
  plus a built-in list of trusted roots.

1.0.6
- Non-Steam IL-2 (1C installer) is found by itself, and Play starts its own launcher instead of Steam.

1.0.5
- Installer updates now show in a small window with a progress bar, then the launcher reopens.
- "Update available" on the Play page is a button: it updates Jungle Hawks.
- Install page: the big button says UPDATE once Jungle Hawks is installed.
- "Add desktop shortcut" button on the Install page.

1.0.4
- Changelog names each release JH v2.5.X.

1.0.3
- Changelog button on the Play page.

1.0.2
- Play page: "Ready" is green when Jungle Hawks is up to date, orange with
  "Update available" beside it when a newer version is out.

1.0.1
- Updates itself when it starts.
- Fixed HTTP 403 errors (downloads no longer use GitHub's limited API).
- Fixed HTTP 416 errors when a part had already finished downloading.
- Fixed "No such file or directory" on long file paths in the MODS folder.
- Heavy Gun Sounds: the sound bank now downloads in full.

1.0.0
- First release.
