#!/bin/bash
set -eu
cd "$(dirname "$0")"
film=../../../../002-TikTok-Tempo-v8-polerad-sms-2012-Emma-1-Kalle.mp4
ffmpeg -v error -xerror -y -t 132 -i "$film" -filter_complex \
"[0:v]select='lt(n,363)+between(n,1247,1315)+between(n,1500,1649)+between(n,2950,3148)',setpts=N/24/TB,scale=720:1280[v];
 [0:a]atrim=end_sample=726000,asetpts=PTS-STARTPTS,afade=t=out:st=15.10:d=0.025[a];
 [0:a]atrim=start_sample=2494000:end_sample=2632000,asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st=2.85:d=0.025[b];
 [0:a]atrim=start_sample=3000000:end_sample=3300000,asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st=6.215:d=0.035[c];
 [0:a]atrim=start_sample=5900000:end_sample=6298000,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=8.24:d=0.05[d];
 [a][b][c][d]concat=n=4:v=0:a=1[out]" -map '[v]' -map '[out]' -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p -c:a aac -b:a 224k -movflags +faststart 002-Emma-1-Kalle.mp4
