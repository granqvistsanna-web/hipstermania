#!/bin/bash
set -eu
cd "$(dirname "$0")"
# Same source frames side by side, with the original Swedish mix playing once.
ffmpeg -v error -y -i 4B-02-before.mp4 -i 4B-02.mp4 \
  -filter_complex "[0:v]scale=1280:720:flags=lanczos[left];[1:v]scale=1280:720:flags=lanczos[right];[left][right]hstack=inputs=2[v]" \
  -map '[v]' -map 1:a -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -c:a copy -movflags +faststart 4B-02-jamforelse.mp4
