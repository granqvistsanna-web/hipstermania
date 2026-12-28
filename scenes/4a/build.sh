#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")/../.."
mkdir -p renders
python3 scenes/4a/sound.py
node scenes/4a/render.cjs | ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - -i renders/4a.wav -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart renders/4A-Burkarna.mp4
