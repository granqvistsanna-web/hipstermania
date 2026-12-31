#!/bin/bash
# Fristående smakprov ur den kontrollerade helfilmen. Alla rutor räknas från noll.
set -euo pipefail
cd "$(dirname "$0")"
film=../../../002-TikTok-Tempo-v7.mp4
[[ -s "$film" ]]
temp=$(mktemp -d "${TMPDIR:-/tmp}/Balkongen-utdrag.XXXXXXXX")
trap 'rm -rf "$temp"' EXIT
utdrag() {
  local name=$1 start=$2 count=$3 width=$4
  # Börja avkodningen på en hel sekund före klippet. Trimma därefter
  # bildrutor och sampel från samma nollpunkt.
  local seek=$((start/24))
  start=$((start-24*seek))
  local samplestart=$((2000*start)) samplestop=$((2000*(start+count)))
  local stop=$((start+count)) output="$temp/${name##*/}"
  nice -n 8 ffmpeg -y -v error -nostdin -threads 2 -filter_threads 2 -ss "$seek" -i "$film" \
    -map 0:v:0 -map 0:a:0 -vf "trim=start_frame=$start:end_frame=$stop,setpts=PTS-STARTPTS,scale=$width:-2:flags=lanczos,setsar=1" \
    -af "atrim=start_sample=$samplestart:end_sample=$samplestop,asetpts=N/SR/TB,afade=t=in:ns=576,afade=t=out:ss=$((2000*count-864)):ns=864" \
    -c:v libx264 -preset fast -crf 17 -threads 3 -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
    -pix_fmt yuv420p -g 24 -movflags +faststart -c:a aac -b:a 224k -movie_timescale 48000 -map_metadata -1 "$output"
  [[ $(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$output") == "$count" ]]
  [[ $(ffprobe -v error -select_streams a:0 -show_entries stream=duration_ts -of csv=p=0 "$output") == "$((count*2000))" ]]
  mkdir -p "$(dirname "$name")"
  cp "$output" "$name.prov"
  mv "$name.prov" "$name"
}
utdrag omtag/Ingrid-och-basisten.mp4 1171 253 810
utdrag Instagram-2014.mp4 1489 201 720
utdrag Fimpar.mp4 2538 215 810
utdrag Johan-v7.mp4 2652 142 810
utdrag Balkongdorren.mp4 2652 537 810
