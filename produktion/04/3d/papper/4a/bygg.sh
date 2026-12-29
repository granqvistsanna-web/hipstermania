#!/bin/bash
set -eu
cd "$(dirname "$0")"
node film.cjs plan
"${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --python-exit-code 1 -P huvuden.py -- full "$@"
node film.cjs film
python3 kontroll.py
node bildplan.cjs
ffmpeg -v error -y -ss 15.5 -t 5.5 -i Burkarna-Papper.mp4 -vf "setpts=2*PTS,scale=1280:720,fps=24" -an -crf 16 -pix_fmt yuv420p -movflags +faststart Grepp-halvfart.mp4
