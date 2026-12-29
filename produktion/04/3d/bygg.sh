#!/bin/bash
# Från projektets ursprungliga 2D-bakgrund till Blender och MP4.
set -eu
cd "$(dirname "$0")/../../.."
dir=produktion/04/3d
tmp=renders/3d
mkdir -p "$tmp/film"
blender_bin="${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}"
if [ "${1:-}" != "klipp" ]; then
  node -e 'require("sharp")("backgrounds/04-ko.png").resize(1920).blur(6).png().toFile("renders/3d/kuliss.png")'
  "$blender_bin" -b --factory-startup --python-exit-code 1 -P "$dir/studio.py" -- film poster "$@"
  node "$dir/stilblad.cjs"
fi
for i in {1..120}; do
  test -s "$tmp/film/$(printf '%04d' "$i").png"
done
ffmpeg -v error -y -framerate 24 -start_number 1 -i "$tmp/film/%04d.png" -frames:v 120 -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -movflags +faststart "$dir/Dubbelkollen.mp4"
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,nb_frames,duration,r_frame_rate "$dir/Dubbelkollen.mp4"
if test -s "$tmp/ink.png" && test -s "$tmp/color.png" && test -s "$tmp/clay.png"; then
  node "$dir/visning.cjs"
fi
