#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/../../../.."
d=produktion/04/v11/spel
w=renders/spel11
export NODE_PATH="${NODE_PATH:-$(cat renders/en-blick/node-path)/node_modules}:$PWD/node_modules"
python3 -B "$d/klipp.py"
N=$(node -p "require('./$w/tid.json').length")
PAGES=${PAGES:-4} node "$d/render.cjs" film
ffmpeg -v error -y -i "$w/film-0-$N.mp4" -i "$w/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -metadata:s:a:0 language=swe -movie_timescale 352800 -movflags +faststart -metadata title="Toalettkön och Sejdeln · V11b" "$w/Toalettkon-v11b-9x16.mp4"
mv "$w/Toalettkon-v11b-9x16.mp4" "$d/"
python3 "$d/checkaudio.py"
python3 "$d/motion.py"
python3 "$d/qa.py"
python3 "$d/urval.py"
