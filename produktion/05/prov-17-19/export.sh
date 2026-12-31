#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ "${1:-}" != mix ]; then
  node render.cjs
fi
python3 ljud.py
for v in A B; do
  vf="scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
  if [ "$v" = B ]; then
    vf="select='not(between(n,96,107))',setpts=N/(24*TB),$vf"
  fi
  ffmpeg -y -v error -framerate 24 -start_number 0 -i work/b%d.jpg -i work/$v.wav \
    -vf "$vf" -r 24 -c:v libx264 -threads 4 -preset veryfast -crf 15 -pix_fmt yuv420p \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 224k -ar 48000 \
    -movflags +faststart "Balkongen-17-19-$v.mp4"
  ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,nb_frames,duration,sample_rate,channels -of compact "Balkongen-17-19-$v.mp4"
done
