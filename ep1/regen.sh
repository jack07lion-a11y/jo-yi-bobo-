#!/bin/sh
# rebuild every sprite, background and sound from code, in the order they depend on each other
set -e
cd "$(dirname "$0")"
python3 export.py     # sprites + data.json
python3 fix_art.py    # completes the giants (reads orig/)
python3 paint.py      # grounds + parallax layers
python3 ../ep2/export2.py  # episode 2 layers, grounds, sprites (patches data.json)
python3 colo.py       # mountain guardian + tree hand
python3 sfx.py        # sounds
python3 sfx2.py       # rain, thunder
python3 build.py      # dist/
