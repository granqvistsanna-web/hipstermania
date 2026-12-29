"""Skarva mellan I-bilder och behåll manus 6-mixen bit för bit."""
import os,subprocess,sys
from pathlib import Path
src=Path(__file__).resolve().parent
work=src.parents[3]/'renders/kontroll6'
old=work/'fore/Toalettkon-v6.mp4'
os.chdir(work)
def run(*a):
 subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
def count(f):
 return int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f]))
if 'p' in sys.argv:
 assert count('p/film.mp4')==5285
 os.replace('p/film.mp4',src/'Toalettkon-v6-9x16.mp4')
if 'w' in sys.argv:
 sys.path.insert(0,str(src.parent))
 from helvetica import styled
 styled(src/'Toalettkon-v6.srt',work/'text.ass')
 parts=[]
 for part,file,start,n in [('in',old,0,3614),('door','w/film.mp4',0,894),('out',old,4508,777)]:
  target=part+'.mp4'
  run('-ss',str(start/24),'-i',file,'-map','0:v','-c:v','copy','-frames:v',str(n),'-video_track_timescale','24',target)
  assert count(target)==n
  parts.append(f"file '{target}'\nduration {n/24:.9f}\n")
 Path('join.txt').write_text(''.join(parts))
 run('-f','concat','-safe','0','-i','join.txt','-i',old,'-i','text.ass','-map','0:v','-map','1:a','-map','2:s','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=swe','-disposition:s:0','default','-video_track_timescale','24','-movflags','+faststart','full.mp4')
 assert count('full.mp4')==5285
 os.replace('full.mp4',src/'Toalettkon-v6.mp4')
 for part in ['in','door','out']:Path(part+'.mp4').unlink()
