#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
film=../../../../ljus/002-Balkongen.mp4
if [[ "$(python3 -B -c 'import sys; sys.path.insert(0,"../../../.."); from characterlook import emma_neck_shadow; print(int(emma_neck_shadow))')" == 0 ]]; then
  film=../../../../002-TikTok-Tempo-v14-polerad.mp4
fi
# Originalhastighet. Varje intervall börjar och slutar på en hel ruta.
args=()
chain=""
i=0
for range in 2954:3142; do
  start=${range%:*}
  n=$((${range#*:}-start))
  args+=(-ss "$(awk -v t="$start" 'BEGIN{printf "%.9f",t/24}')" -t "$(awk -v n="$n" 'BEGIN{printf "%.9f",n/24}')" -i "$film")
  chain+="[$i:v][$i:a]"
  ((i+=1))
done
ffmpeg -v error -nostdin -y "${args[@]}" -filter_complex "${chain}concat=n=$i:v=1:a=1[v][a]" \
  -map '[v]' -map '[a]' -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p \
  -c:a aac -b:a 224k -movflags +faststart 002-v14-Overlamning.mp4
ffmpeg -v error -xerror -i 002-v14-Overlamning.mp4 -f null -
