#!/bin/bash
set -eu
cd "$(dirname "$0")"
printf "file 'original/film10.mp4'\nduration 2.5\nfile 'film11.mp4'\nduration 3.333333333\nfile 'film12.mp4'\n" > "$D/prov.ffconcat"
ffmpeg -v error -y -f concat -safe 1 -i "$D/prov.ffconcat" -ss 69.625 -i "$D/effekter.wav" -map 0:v -map 1:a -t 10.916667 -c:v copy -c:a aac -b:a 224k -movflags +faststart "$D/triangel.mp4"
ffmpeg -xerror -v error -threads 2 -i "$D/triangel.mp4" -f null -
cp "$D/triangel.mp4" ../../../002-Triangeln.mp4
