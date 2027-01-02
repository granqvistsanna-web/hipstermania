#!/bin/zsh
set -eu
cd "${0:A:h}"
ffmpeg -v error -y -i 17-Okej.mp4 -i 51-Svaren.mp4 -filter_complex '[0:v]trim=start_frame=23:end_frame=86,setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=49:end_frame=99,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0,scale=720:1280,split=2[n][s];[n]setpts=PTS-STARTPTS[n1];[s]setpts=2*(PTS-STARTPTS),fps=24[s1];[n1][s1]concat=n=2:v=1:a=0,fps=24[v]' -map '[v]' -an -c:v libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart Greppkontroll.mp4
