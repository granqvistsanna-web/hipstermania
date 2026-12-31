#!/bin/bash
set -eu
cd "$(dirname "$0")"
# Identiska utsnitt, en bildpunkt i videon per bildpunkt i arbetskopian.
# Vänster är Glöden, höger är nya 002.
ffmpeg -v error -y -i kontakt/Fyra-utdrag.mp4 -i "$D/film1.mp4" -i "$D/film10.mp4" -i "$D/film16.mp4" -i "$D/film23.mp4" \
-filter_complex "
 [1:v][2:v][3:v]concat=n=3:v=1:a=0,trim=end_frame=199,setpts=PTS-STARTPTS[ab];
 [ab][4:v]concat=n=2:v=1:a=0,settb=1/24,setpts=N[new];
 [0:v]settb=1/24,setpts=N,crop=956:720:'if(lt(n,72),490,if(lt(n,168),960,if(lt(n,199),470,620)))':'if(lt(n,72),360,if(lt(n,168),0,if(lt(n,199),260,90)))',pad=964:720:0:0:color=0x161a28[l];
 [new]crop=956:720:'if(lt(n,72),490,if(lt(n,168),960,if(lt(n,199),470,620)))':'if(lt(n,72),360,if(lt(n,168),0,if(lt(n,199),260,90)))'[r];
 [l][r]hstack=shortest=1,trim=end_frame=246[out]" -map '[out]' -an -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p -r 24 -movflags +faststart skarpt/Hander-fore-efter.mp4
