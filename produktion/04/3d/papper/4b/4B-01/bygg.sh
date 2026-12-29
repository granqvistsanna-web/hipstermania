#!/bin/bash
set -eu
cd "$(dirname "$0")"
tmp=../../../../../../renders/3d/4B-01
mix=../../../../v4/kort/mix.wav
if [ "${1:-}" != encode ]; then
  node film.cjs plan
  "${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --python-exit-code 1 -P huvuden.py -- full "$@"
  node film.cjs film
fi
# Round both absolute cut boundaries to whole samples at 44.1 kHz.
ffmpeg -v error -y -framerate 24 -start_number 0 -i "$tmp/cut/%03d.png" -i "$mix" -i 4B-01.srt \
  -map 0:v -map 1:a -map 2:s -af 'atrim=start_sample=698250:end_sample=872812,asetpts=PTS-STARTPTS' \
  -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -c:s mov_text \
  -metadata:s:a:0 language=swe -metadata:s:s:0 language=swe -disposition:s:0 0 -movflags +faststart "$tmp/4B-01.mp4"
mv "$tmp/4B-01.mp4" 4B-01.mp4
for f in 0 94; do
  ffmpeg -y -v error -i 4B-01.mp4 -vf "select=eq(n\\,$f)" -frames:v 1 -update 1 "$(printf '4B-01-%03d.png' "$f")"
done
python3 kontroll.py
