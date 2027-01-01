"""Bygg visningsklipp av samma kodade bildrutor som helfilmen."""
from klipp import base,pos,end
from pathlib import Path
import subprocess as sp,sys
work=Path(sys.argv[1]).absolute()
for name,first,stop,start,cut in [('Intro',0,10,7,670),('Slutet',49,57,3148,end)]:
 listing=work/(name+'.txt')
 listing.write_text(''.join(f"file 't{k}.mp4'\n" for k in range(first,stop)))
 duration=(pos[cut]-pos[start])/24
 sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listing,'-ss',str(pos[start]/24),'-t',str(duration),'-i',work/'tempo.wav','-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288','-video_track_timescale','12288','-c:a','aac','-b:a','256k','-af',f'afade=in:d=0.01,afade=out:st={duration-.06}:d=0.06','-movflags','+faststart',base/(name+'.mp4')],check=True)
 print(name,duration)
