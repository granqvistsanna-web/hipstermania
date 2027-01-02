#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
mkdir -p tagningar kontroll
for k in "$@"; do
 src="kallor/$k.mp4"
 ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames,duration "$src"
 ffmpeg -loglevel error -i "$src" -map 0:v:0 -an -c:v copy -movflags +faststart -y "tagningar/$k.mp4"
 ffmpeg -loglevel error -i "$src" -vf 'fps=4,scale=153:-2,tile=8x2:padding=2' -q:v 2 -y "kontroll/$k-16.jpg"
done
