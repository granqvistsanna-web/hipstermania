#!/bin/bash
set -eu
mkdir -p "$2"
ffmpeg -y -v warning -nostdin -stats_period 10 -progress "$2/spelning.log" -readrate 1 -i "$1" -filter_complex "[0:v]split=2[out][s];[s]fps=2,scale=126:224:flags=area,tile=8x5[sheet];[0:a]asplit=2[oa][listen]" -map '[out]' -map '[oa]' -f null - -map '[sheet]' -fps_mode passthrough -q:v 3 "$2/%03d.jpg" -map '[listen]' -ar 24000 -ac 1 "$2/lyssna.wav"
