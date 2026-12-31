#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
# Dörröppningen i halvfart, samma 55 bildrutor i båda utsnitten.
ffmpeg -nostdin -loglevel error -y -threads 2 -i "$D/fore/film17.mp4" -threads 2 -i "$D/film17.mp4" -filter_complex_threads 2 -filter_complex "[0:v]trim=end_frame=55,crop=498:548:28:446[a];[1:v]trim=end_frame=55,crop=498:548:28:446[b];[a][b]hstack=inputs=2,setpts=2*PTS" -r 12 -frames:v 55 -an -c:v libx264 -threads 2 -crf 15 -preset veryfast -movflags +faststart Vandning-fore-efter.mp4
