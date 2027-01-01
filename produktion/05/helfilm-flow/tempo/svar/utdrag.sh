#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
film=../../../../002-TikTok-Tempo-v12-polerad.mp4
# Originalhastighet. Varje intervall börjar och slutar på en hel ruta.
args=()
chain=""
i=0
for range in 171:219 712:760 1052:1100 1331:1379 1723:1771 2454:2502; do
  start=${range%:*}
  n=$((${range#*:}-start))
  args+=(-ss "$(awk -v t="$start" 'BEGIN{printf "%.9f",t/24}')" -t "$(awk -v n="$n" 'BEGIN{printf "%.9f",n/24}')" -i "$film")
  chain+="[$i:v][$i:a]"
  ((i+=1))
done
ffmpeg -v error -nostdin -y "${args[@]}" -filter_complex "${chain}concat=n=$i:v=1:a=1[v][a]" \
  -map '[v]' -map '[a]' -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p \
  -c:a aac -b:a 224k -movflags +faststart 002-v12-Finputs.mp4
ffmpeg -v error -xerror -i 002-v12-Finputs.mp4 -f null -
