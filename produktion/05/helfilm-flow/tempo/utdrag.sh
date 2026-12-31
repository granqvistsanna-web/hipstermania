#!/bin/bash
# Från första helbilden av inlägget till den skarpa närbilden av triangeln.
set -euo pipefail
cd "$(dirname "$0")"
: "${D:?Ange arbetsmappen från ett komplett bygge av Tempo 3}"
[[ -s "$D/film11.mp4" && -s "$D/film12.mp4" && -s "$D/Tempo.wav" ]]
printf 'ffconcat version 1.0\nfile film11.mp4\nduration 4.0\nfile film12.mp4\n' > "$D/instagram.ffconcat"
nice -n 8 ffmpeg -y -v error -nostdin -threads 2 -f concat -safe 1 -i "$D/instagram.ffconcat" -ss 62.041666667 -i "$D/Tempo.wav" -t 8.375 -map 0:v:0 -map 1:a:0 -vf 'scale=720:1280:flags=lanczos,setsar=1,sidedata=mode=delete:type=ICC_PROFILE' -c:v libx264 -preset fast -crf 17 -threads 3 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -pix_fmt yuv420p -g 24 -movflags +faststart -af 'afade=t=in:st=0:d=0.005,afade=t=out:st=8.345:d=0.03' -c:a aac -b:a 192k -movie_timescale 48000 "$D/Instagram-2014.mp4"
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration,width,height -of compact "$D/Instagram-2014.mp4"
[[ $(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$D/Instagram-2014.mp4") == 201 ]]
cp "$D/Instagram-2014.mp4" Instagram-2014.mp4
