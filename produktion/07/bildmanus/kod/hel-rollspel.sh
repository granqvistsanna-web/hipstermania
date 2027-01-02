#!/bin/sh
# Utdraget hämtas alltid från den fullständiga, aktuella B5-filmen.
set -eu
cd "$(dirname "$0")/../B5"
test "$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 Kostymbyxorna-B5.mp4)" = 3476
cp -p Kostymbyxorna-B5.mp4 Kostymbyxorna-B5-Rollspel.mp4
ffmpeg -v error -y -i Kostymbyxorna-B5.mp4 -vf 'trim=start_frame=2939,setpts=PTS-STARTPTS' -an -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 14 -g 48 -movflags +faststart Rollspel-7D.mp4
