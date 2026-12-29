#!/bin/bash
set -eu
cd "$(dirname "$0")/../../../.."
dir=produktion/04/3d/papper
tmp=renders/3d/papper
mkdir -p "$tmp/film"
node -e 'require("sharp")("backgrounds/04-ko.png").resize(1920).blur(2).png().toFile("renders/3d/papper/kuliss.png")'
"${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --python-exit-code 1 -P "$dir/papper.py" -- film "$@"
cp "$tmp/film/0084.png" "$dir/Papper.png"
ffmpeg -v error -y -framerate 24 -start_number 1 -i "$tmp/film/%04d.png" -frames:v 120 -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -movflags +faststart "$dir/Papper.mp4"
if [ -f "$dir/../Dubbelkollen.mp4" ]; then
  ffmpeg -v error -y -i "$dir/../Dubbelkollen.mp4" -i "$dir/Papper.mp4" -filter_complex "[0:v]scale=1280:720[a];[1:v]scale=1280:720[b];[a][b]hstack=inputs=2[v]" -map '[v]' -c:v libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart "$dir/Jamforelse.mp4"
  node "$dir/jamfor.cjs"
fi
