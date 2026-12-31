#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export D="$(mktemp -d /tmp/emma002.XXXXXXXX)"
echo "$D"
if [[ -d /tmp/hip411/node_modules/playwright ]]; then export NODE_PATH="/tmp/hip411/node_modules:${NODE_PATH:-}"; fi
unset SLUT NASA FLOW
python3 klipp.py
python3 mix.py
ffmpeg -v error -y -i 002.wav -b:a 224k 002.mp3
FLOW=1 INGRID=ny node synk.cjs film 2 6
FLOW=1 INGRID=ny node synk.cjs film 3 8 12 14 15
node synk.cjs film 13 17
SLUT=ja node synk.cjs film 21 22
python3 film.py
