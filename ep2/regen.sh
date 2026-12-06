#!/bin/sh
# rebuild every sprite, background and sound of episode two from code
set -e
cd "$(dirname "$0")"
python3 export.py     # sprites + data.json
python3 paint.py      # grounds + parallax layers
python3 sfx.py        # sounds
python3 build.py      # dist/
