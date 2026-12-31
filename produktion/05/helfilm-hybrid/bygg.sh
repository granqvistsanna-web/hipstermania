#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if ! node -e "require('playwright')" 2>/dev/null; then
  for candidate in "$(cat ../../../renders/en-blick/node-path 2>/dev/null || true)/node_modules" /tmp/hip411/node_modules; do
    if [[ -d "$candidate/playwright" ]]; then export NODE_PATH="$candidate:${NODE_PATH:-}"; break; fi
  done
fi
node -e "require('playwright')"
export PYTHONDONTWRITEBYTECODE=1
export D="$(mktemp -d /tmp/balkongen-hybrid.XXXXXXXX)"
printf 'Mellanlagring i %s\n' "$D"
df -h "$D" .
python3 spelare.py
node render.cjs film
python3 export.py
python3 qa.py
python3 synk.py
for file in Hipstermania-Balkongen{,-textad}.mp4 Hipstermania-Balkongen.{wav,srt}; do
  ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,nb_frames,duration,sample_rate,channels -of compact "$file"
done
if [[ "$D" == /tmp/balkongen-hybrid.* ]]; then
 for item in "$D"/film[0-9]*.mp4 "$D"/data[0-9]*.json "$D"/{list.txt,proof.jpg,clean.npy}; do unlink "$item"; done
 rmdir "$D"
fi
