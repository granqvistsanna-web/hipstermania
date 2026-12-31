from typotempo import *
import subprocess as sp,json
from pathlib import Path
os.chdir('tempo')
def stream(fn):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',fn]))['streams']
name='001-TikTok-Tempo.mp4'
parts=[0,60,520,1658,3367,4191,5180,5529]
with open('concat.txt','w')as f:
 for a,b in zip(parts,parts[1:]):
  fn='v%d.mp4'%a
  dur=dest(b)-dest(a);v=stream(fn)[0]
  assert int(v['nb_frames'])==dur,(a,b,v)
  print("file '%s'\nduration %.9f"%(fn,dur/24),file=f)
sp.run('ffmpeg -v error -y -f concat -safe 0 -i concat.txt -i tempo.wav -map 0:v -map 1:a -c:v copy -video_track_timescale 24000 -movie_timescale 352800 -c:a aac -b:a 256k -ac 2 -metadata:s:a:0 language=swe -metadata'.split()+['title=Hipstermania 001 · Toalettkön','-movflags','+faststart',name],check=True)
v,a=stream(name)
print(v['codec_name'],v['width'],v['height'],v['avg_frame_rate'],v['nb_frames'],v['duration'],a['codec_name'],a['channels'],a['duration'])
pts=sorted(map(int,sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',name]).split()))
assert pts==list(range(0,N*1000,1000))
