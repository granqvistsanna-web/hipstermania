#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if ! node -e "require('playwright')" 2>/dev/null; then
 export NODE_PATH="/tmp/hip411/node_modules:${NODE_PATH:-}"
fi
if [[ -z "${D:-}" ]];then
 export D="$(mktemp -d /tmp/balkong07.XXXXXXXX)"
 cleanup=1
fi
echo "$D"
if [[ "${1:-}" != encode ]];then node render.cjs; fi
film=../helfilm-v2/Hipstermania-Balkongen
ff=(ffmpeg -v error -y)
"${ff[@]}" -i "$film.wav" -af atrim=start_sample=1680000:end_sample=1838000,asetpts=PTS-STARTPTS -c:a aac -b:a 224k "$D/replik.m4a"
encode=(-map 0:v -map 1:a -c:v libx264 -crf 13 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a copy -movflags +faststart)
"${ff[@]}" -framerate 24 -i "$D/m%d.jpg" -i "$D/replik.m4a" -vf scale=out_color_matrix=bt709:out_range=tv "${encode[@]}" 07-Mesh.mp4
"${ff[@]}" -ss 35 -i "$film.mp4" -i "$D/replik.m4a" -vf "trim=end_frame=79,setpts=PTS-STARTPTS" "${encode[@]}" 07-V2.mp4
python3 - <<'LABEL'
from PIL import Image,ImageFont,ImageDraw
import os
head=Image.new("RGB",(2560,80),"#131C29")
d=ImageDraw.Draw(head)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',30)
for x,t in [(38,'V2'),(1318,'MESH FRÅN STORYBOARD')]:
 d.text((x,40),'07    /',fill='#D59169',font=font,anchor='lm')
 d.text((x+115,40),t,fill='#F5DABC',font=font,anchor='lm')
head.save(os.environ['D']+'/head.png')
LABEL
"${ff[@]}" -i 07-V2.mp4 -i 07-Mesh.mp4 -i "$D/head.png" -filter_complex "[0:v][1:v]hstack=inputs=2,scale=2560:720:flags=lanczos,pad=2560:832:0:80:color=0x131C29,drawbox=x=1278:y=80:w=4:h=720:color=0x131C29:t=fill[b];[b][2:v]overlay=0:0:repeatlast=1[v]"  -map '[v]' -map 1:a -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart 07-Jamforelse.mp4
python3 kontroll.py
if [[ "${cleanup:-}" == 1 ]];then
 for file in "$D"/m[0-9]*.jpg "$D/motion.json" "$D/head.png" "$D/replik.m4a"; do unlink "$file"; done
 rmdir "$D"
fi
