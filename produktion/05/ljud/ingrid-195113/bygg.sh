#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export D="$(mktemp -d /tmp/ingrid002.XXXXXXXX)"
echo "$D"
if [[ -d /tmp/hip411/node_modules/playwright ]]; then export NODE_PATH="/tmp/hip411/node_modules:${NODE_PATH:-}"; fi
unset SLUT NASA
python3 klipp.py
python3 mix.py
ffmpeg -v error -y -i 002-Ingrid.wav -b:a 224k 002-Ingrid.mp3
node synk.cjs film 7 11 17 24
INGRID=ny node synk.cjs film 2 3 5 6 8 9 12 15 18
python3 film.py
