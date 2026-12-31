#!/bin/bash
# Kort smakprov på de två nya bilderna, med samma ljud som i filmen.
set -euo pipefail
cd "$(dirname "$0")"
: "${D:?Ange mappen från bygg.sh}"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/Balkongen-scenprov.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
# Rutan börjar på 2955. Den andra delen börjar sex rutor före ”Hälsa.”.
for k in 21 22 27 28; do printf "file '%s/film%s.mp4'\n" "$D" "$k"; done > "$tmp/scener.ffconcat"
f="Nya-scener-v8.mp4"
nice -n 8 ffmpeg -y -nostdin -v error -threads 2 -filter_complex_threads 2 -f concat -safe 0 -i "$tmp/scener.ffconcat" \
  -i "$D/Tempo.wav" -filter_complex "
  [0:v]select='lt(n,97)+gte(n,141)',settb=1/24,setpts=N,scale=810:1440:flags=lanczos,setsar=1,sidedata=mode=delete:type=ICC_PROFILE[vid];
  [1:a]asplit=2[first][last];
  [first]atrim=start_sample=$((2000*2955)):end_sample=$((2000*3052)),asetpts=N/SR/TB,afade=in:ns=576,afade=out:ss=$((2000*97-864)):ns=864[a];
  [last]atrim=start_sample=$((2000*3320)):end_sample=$((2000*3445)),asetpts=N/SR/TB,afade=in:ns=576[b];
  [a][b]concat=n=2:v=0:a=1[aud]" -map '[vid]' -map '[aud]' \
  -c:v libx264 -preset fast -threads 3 -crf 17 -r 24 -g 24 -pix_fmt yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 \
  -c:a aac -b:a 224k -movflags +faststart -movie_timescale 48000 -map_metadata -1 "$tmp/$f"
[[ $(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$tmp/$f") == 222 ]]
[[ $(ffprobe -v error -select_streams a:0 -show_entries stream=duration_ts -of csv=p=0 "$tmp/$f") == 444000 ]]
ffmpeg -v error -xerror -threads 2 -i "$tmp/$f" -f null -
cp "$tmp/$f" "$f.ny"
mv "$f.ny" "$f"
echo "$f · 222 rutor. Emmas knackning och den sista ciggen."
