#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=../../../../renders/social-v9
ffmpeg -v error -y -framerate 24 -i "$work/%d.jpg" -i "$work/mix.wav" -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 4 -preset veryfast -crf 15 -c:a aac -b:a 192k -movflags +faststart Socialliberal.mp4
