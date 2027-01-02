#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
ffmpeg -v error -y -i Kostymbyxorna-B-textprov.mp4 -i Kostymbyxorna-C-textprov.mp4 -filter_complex "[0:v]scale=540:960:flags=lanczos,pad=548:960:0:0:color=0x251A22[b];[1:v]scale=540:960:flags=lanczos[c];[b][c]hstack=inputs=2[v]" -map '[v]' -an -crf 16 -c:v libx264 -preset veryfast -pix_fmt yuv420p -movflags faststart Kostymbyxorna-B-C.mp4
