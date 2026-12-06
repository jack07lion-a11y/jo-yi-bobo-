# Joyi bobo («Ҷӯйи бобо») — project notes for Claude Code

A cozy pixel-art browser game. The hero Yovar (19-20, polite, backpack) lives with his grandfather (bobo)
and a clever ginger cat. The village stream dries up and Yovar sets out to find its source. The story is original.

## Talking to the owner
- Chat replies: **Uzbek, Cyrillic script only**. Keep them short; the owner usually reads on a phone.
- Call him "шеф".

## Content rules (binding)
- All game and story text is **pure Tajik**. Do not mix in Uzbek or Russian words where a Tajik word exists.
- Address the player as «ту».
- Never put the name or title of any real political leader in the game.
- Values: goodness, and benefit that lasts after a person is gone. Show it through deeds; do not preach or label it.
- No extremism. Never depict God. Angels, if ever, only as formless light; faces of prophets or righteous figures only as light.
- Any scripture quotation needs an authentic source and the owner's confirmation.
- Art is **pixel art**, not 3D. Every creature, rock and plant should be drawn individually.

## Game design rules
- Trailer first, then straight into play. During play the only UI is the settings gear, top left.
- Menu: continue / new game / 3 save slots (protected deletion with restore) / settings / about. No level list.
- Touch controls: invisible joystick, swipes, automatic jumping where natural, gesture quests with hints.
- No music during gameplay; ambient sound matters most.
- Quests must not repeat each other; earlier choices matter later; the cat is a real helper.
- Parallax worlds; giants are revealed partially. Watch for detached hands, misplaced eyes, flat-cut sprites.
- **Saves must survive updates**: never rename existing zone ids or flags without a migration (see `play()` in `ep1/web/ui.js`).

## Layout
- `ep1/web/` — the game, runs as static files. Logical height 270, width 400-640, drawn at 2x.
  - `core.js` engine, loading, input, sound, saves; `game.js` rendering and movement;
    `levels.js` zones 1-11 (road → spring); `levels2.js` part two (storm, body, dam, home); `ui.js` menus.
  - `data.json` zone geometry and sprite manifest (generated); `a/` sprites and sounds (generated); `a/intro.mp4` trailer.
- `ep1/zones.py` zone geometry (source of truth). `export.py` sprites, `paint.py` grounds and parallax,
  `colo.py` mountain guardian, `sfx.py`/`sfx2.py` synthesized sounds.
- `ep1/fix_art.py` post-processes giant art from the pristine copies in `ep1/orig/`. Run it after every `export.py`.
- `art/` shared drawing modules. `trailer/` trailer sources.

## Commands
```sh
pip install -r requirements.txt && python3 -m playwright install --with-deps chromium   # ffmpeg is also needed
python3 -m http.server 8000 -d ep1/web      # play (404s for img.json / snd.json are expected here)
sh ep1/regen.sh                             # regenerate all art and sound, then build ep1/dist
python3 ep1/build.py                        # only pack ep1/web into ep1/dist
python3 ep1/test/smoke.py                   # screenshots of menu and zones
python3 ep1/test/bot.py [zone ...]          # bot playthrough
```

### Bot output
These messages are known and harmless: two 404s (img.json/snd.json), `go fail mason to 1440/1480`,
`go fail lake to 135`, `FAIL ending @storm` after spring (spring now continues into part two),
`go fail home to 2160` (reunion cutscene takes over). All 15 zones should advance; `home` must not report `ended`.

## State
- Episode 1 is playable start to end, 15 zones, about 17 simulated minutes for the bot.
- Not yet verified: play on a real phone, sound judged by ear, human playtime (target 20-25 minutes).
- Episode 2 («Номаи шаҳри хомӯш») is only announced.

## Not in the repository
- Source music tracks and the third-party sound library used by the trailer mix. Set `MUSIC` / `SFX_DIR` for
  `trailer/`, `MENU_MUSIC` for the menu loop in `sfx.py` (without it the committed `menu.mp3` is kept).
- Trailer capture frames and rendered videos.

## Publishing
`ep1/dist/` is published as a claude.ai artifact (title «Ҷӯйи бобо», id `db239014-24c1-4ca8-a51d-a576a31bb750`; the older id `e44f28cb-…` was not reachable); Episode 2: `7c0a789b-e4d3-4714-9f07-16c6f2098d51`
with the `db` and `user` capabilities; progress is stored per user and mirrored in localStorage.
Read the artifact's current version before republishing, and publish only when the owner asks.

## Episode 2 («Борон», placeholder title) — `ep2/`
Same engine forked (`ep2/web/`), new files: `weather.js` (rain/wind/lightning/water simulation), `lib.js` (helpers, ORDER), `levels3-5.js` (14 zones: field, bed, grave, rainroad, mill, grove, ravine, cliff, dunes, ruins, alchemy, valley, tree, oasis).
Art/sound: `ep2/export.py`, `paint.py`, `sfx.py`, `creatures.py`, `props.py`. `sh ep2/regen.sh` rebuilds everything + `ep2/dist`. Save key `joyi-bobo-ep2-save-v1`.
Tests: `python3 ep2/test/shot.py zone x sec out.png [flags]`, `python3 ep2/test/bot.py [zone ...]`. Script and choice table: `ep2/SCRIPT.md`.
Gotchas: never run two `cut()`s that both call `say()` at once (the first dialogue deadlocks); `nextZone()` returns if `Z.leaving` is already set; `z.start` is called from `enterZone`.
Open: trailer `a/intro2.mp4` (30-35 s), phone playtest, scripture confirmation, Ep1 fixes (after Ep2 is done).

Both episodes download once (progress 0→100 %, `DL` in core.js, Cache API with IndexedDB fallback, `manifest.json` from build.py) and then run offline. Ep1 has two ~20 s interludes (`ep1/clips/make.py`, played after zones river and cave).
