#!/bin/zsh
set -eu
cd "${0:A:h}/.."
ffmpeg -v error -y -i 003-Lista.mp4 -filter_complex '
[0:v]split=4[v1][v2][v3][v4];
[0:a]asplit=4[a1][a2][a3][a4];
[v1]trim=start_frame=1126:end_frame=1187,setpts=PTS-STARTPTS[x1];
[v2]trim=start_frame=1758:end_frame=1813,setpts=PTS-STARTPTS[x2];
[v3]trim=start_frame=2485:end_frame=2575,setpts=PTS-STARTPTS[x3];
[v4]trim=start_frame=2627:end_frame=2684,setpts=PTS-STARTPTS[x4];
[a1]atrim=start_sample=2252000:end_sample=2374000,asetpts=PTS-STARTPTS,afade=in:d=0.03,afade=out:st=2.45:d=0.09[y1];
[a2]atrim=start_sample=3516000:end_sample=3626000,asetpts=PTS-STARTPTS,afade=in:d=0.03,afade=out:st=2.20:d=0.09[y2];
[a3]atrim=start_sample=4970000:end_sample=5150000,asetpts=PTS-STARTPTS,afade=in:d=0.03,afade=out:st=3.65:d=0.09[y3];
[a4]atrim=start_sample=5254000:end_sample=5368000,asetpts=PTS-STARTPTS,afade=in:d=0.03,afade=out:st=2.26:d=0.11[y4];
[x1][y1][x2][y2][x3][y3][x4][y4]concat=n=4:v=1:a=1[v][a]' -map '[v]' -map '[a]' -c:v libx264 -preset veryfast -crf 15 -c:a aac -b:a 256k -movflags +faststart Omtag.mp4
