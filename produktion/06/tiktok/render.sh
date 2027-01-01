#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
work=${1:-$(mktemp -d /tmp/Lista003.XXXXXXXX)}
if [ ! -e "$work/text" ]; then node bygg.cjs "$work"; fi
node klubb.cjs "$work"
clang++ -O3 -ffast-math -std=c++17 kamera.cpp -o "$work/film"
(cd "$work"; ./film) | ffmpeg -y -v error -f rawvideo -s 720x1280 -pix_fmt rgb24 -framerate 24 -i - -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 16 -g 48 "$work/video.mp4"
python3 ljud.py "$work"
ffmpeg -v error -y -i "$work/video.mp4" -i "$work/mix.wav" -c:v copy -c:a aac -b:a 224k -movflags +faststart -metadata title="Hipstermania 003 · Lista · Bildmanus" Lista-TikTok.mp4
