"""Ljudsatta utdrag ur montage 04, med några bildrutor runt varje ändring."""
from pathlib import Path
import subprocess as sp
path=Path(__file__).resolve().parent
film=path/'Balkongen-004.mp4'
ranges=[(378,469),(1075,1301),(1458,1533),(1833,2015),(2736,2864)]
args=[];fx=[];streams=''
for i,(a,b) in enumerate(ranges):
 args+=['-ss',str(a/24),'-t',str((b-a)/24),'-i',str(film)]
 fx+=[f'[{i}:v]scale=1920:1080,setsar=1,setpts=PTS-STARTPTS[v{i}]',f'[{i}:a]asetpts=PTS-STARTPTS,afade=in:d=0.024,afade=out:st={(b-a)/24-.034}:d=0.033[a{i}]']
 streams+=f'[v{i}][a{i}]'
fx.append(streams+f'concat=n={len(ranges)}:v=1:a=1[v][a]')
sp.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',';'.join(fx),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-threads','4','-crf','16','-c:a','aac','-b:a','192k','-movflags','+faststart',str(path/'Balkongen-004-utdrag.mp4')],check=True)
