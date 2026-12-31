#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
src=../../helfilm-hybrid/Hipstermania-Balkongen
: "${D:?Ange mapp med bildrutor}"
enc=(-c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart -c:a aac -b:a 224k)
ffmpeg -v error -y -ss 103 -t 9.5 -i "$src.mp4" -framerate 24 -start_number 2544 -i "$D/%d.jpg" -ss 103 -t 9.5 -i "$src.wav" -filter_complex '
[0:v]split=2[a][b];
[a]trim=end_frame=72,setpts=PTS-STARTPTS[before];
[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,trim=end_frame=60,setpts=PTS-STARTPTS[test];
[b]trim=start_frame=132:end_frame=228,setpts=PTS-STARTPTS[after];
[before][test][after]concat=n=3:v=1:a=0,fps=24[out]' -map '[out]' -map 2:a "${enc[@]}" Balkongen-18-Flow.mp4
ffmpeg -v error -y -ss 106 -t 2.5 -i "$src.mp4" -ss 3 -t 2.5 -i Balkongen-18-Flow.mp4 -i "$D/label0.png" -i "$D/label1.png" -ss 106 -t 2.5 -i "$src.wav" -filter_complex '
[0:v][1:v]vstack=2,scale=1120:1260:flags=lanczos,setsar=1,split=2[a][b];
[a][2:v]overlay,setpts=PTS-STARTPTS[normal];
[b][3:v]overlay,setpts=2*(PTS-STARTPTS),tpad=stop_mode=clone:stop=1,fps=24,trim=end_frame=120[slow];
[normal][slow]concat=n=2:v=1:a=0,fps=24[out];
[4:a]afade=t=out:st=2.46:d=0.04,apad=whole_dur=7.5[audio]' -map '[out]' -map '[audio]' "${enc[@]}" Jamforelse-18.mp4
