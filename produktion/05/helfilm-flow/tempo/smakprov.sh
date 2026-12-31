#!/bin/bash
# En obruten scen från frågan om Rummet till svaren på balkongen.
set -euo pipefail
cd "$(dirname "$0")"
: "${D:?Ange mappen från bygg.sh}"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/Balkongen-scenprov.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
# Börja två rutor före ”Vad skickade du då?” och sluta efter ”Nu.”.
for k in 14 15 151 16 17 18; do printf "file '%s/film%s.mp4'\n" "$D" "$k"; done > "$tmp/scener.ffconcat"
first=2089
start=2262
end=2794
f="Nya-scener-v7.mp4"
nice -n 8 ffmpeg -y -nostdin -v error -threads 2 -filter_threads 2 -f concat -safe 0 -i "$tmp/scener.ffconcat" \
  -i "$D/Tempo.wav" -map 0:v:0 -map 1:a:0 \
  -vf "trim=start_frame=$((start-first)):end_frame=$((end-first)),settb=1/24,setpts=N,scale=810:1440:flags=lanczos,setsar=1,sidedata=mode=delete:type=ICC_PROFILE" \
  -af "atrim=start_sample=$((2000*start)):end_sample=$((2000*end)),asetpts=N/SR/TB,afade=in:ns=576,afade=out:ss=$((2000*(end-start)-864)):ns=864" \
  -c:v libx264 -preset fast -threads 3 -crf 17 -r 24 -g 24 -pix_fmt yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 \
  -c:a aac -b:a 224k -movflags +faststart -movie_timescale 48000 -map_metadata -1 "$tmp/$f"
[[ $(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$tmp/$f") == 532 ]]
[[ $(ffprobe -v error -select_streams a:0 -show_entries stream=duration_ts -of csv=p=0 "$tmp/$f") == 1064000 ]]
ffmpeg -v error -xerror -threads 2 -i "$tmp/$f" -f null -
cp "$tmp/$f" "$f.ny"
mv "$f.ny" "$f"
echo "$f · 532 rutor. Från frågan till ”Nu.” med ljud."
