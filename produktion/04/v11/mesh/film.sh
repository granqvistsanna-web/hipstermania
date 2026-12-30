#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/../../../.."
d=produktion/04/v11/mesh
w=renders/mesh11
export NODE_PATH="${NODE_PATH:-$(cat renders/en-blick/node-path)/node_modules}:$PWD/node_modules"
python3 -B "$d/mix.py"
N=$(node -p "require('./$w/tid.json').length")
PAGES=${PAGES:-4} node "$d/render.cjs" film
ffmpeg -v error -y -i "$w/film-0-$N.mp4" -i "$w/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -metadata:s:a:0 language=swe -movie_timescale 352800 -movflags +faststart -metadata title="Toalettkön och Sejdeln · V11c" "$w/Toalettkon-v11c-9x16.mp4"
mv "$w/Toalettkon-v11c-9x16.mp4" "$d/"
