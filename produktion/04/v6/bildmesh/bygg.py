"""Byt hela GOP:ar utan att röra övriga bildpaket eller den granskade mixen."""
from pathlib import Path
import os,json,subprocess as sp,sys
src=Path(__file__).parent.resolve()
os.chdir(src.parents[3]/'renders/bildmesh6')
ranges=json.loads((src/'utsnitt.json').read_text())
def run(*a):sp.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
def packets(p):
 return sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,flags','-of','csv=p=0',p],text=True).splitlines()
def count(p):
 return int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',p]))
def build(tag):
 portrait=tag=='p'
 old=src.parent/'granskning'/('Toalettkon-v6'+('-9x16' if portrait else '')+'.mp4')
 target=src/('Toalettkon-bildmesh-'+('9x16' if portrait else '16x9')+'.mp4')
 keys=sorted([int(x.split(',')[0]) for x in packets(old) if 'K' in x]+[5285])
 cuts=[];prev=0
 for a,b in ranges:
  start=max(i for i in keys if i<=a)
  stop=min(i for i in keys if i>=b)
  assert prev<=start and all(Path(f'{tag}/{i:05}.jpg').is_file() for i in range(a,b))
  if start>prev:cuts.append((prev,start,False))
  cuts.append((start,stop,True))
  prev=stop
  for x,y in [(start,a),(b,stop)]:
   if x<y:run('-ss',str(x/24),'-i',old,'-map','0:v','-frames:v',str(y-x),'-q:v','1','-start_number',str(x),tag+'/%05d.jpg')
 cuts.append((prev,5285,False))
 parts=[]
 for j,(a,b,patch) in enumerate(cuts):
  p=f'{tag}/seg{j}.mp4'
  if patch:
   args=['-framerate','24','-start_number',str(a),'-i',tag+'/%05d.jpg','-map','0:v']
   if portrait:args+=['-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1','-colorspace','bt709','-c:v','h264_videotoolbox','-b:v','11500k','-bf','0','-g','12']
   else:args+=['-vf','setsar=1','-pix_fmt','yuvj420p','-colorspace','bt470bg','-c:v','libx264','-preset','veryfast','-threads','6','-crf','15','-level','4.0']
  else:args=['-ss',str(a/24),'-i',old,'-map','0:v','-c:v','copy']
  run(*args,'-frames:v',str(b-a),'-video_track_timescale','24',p)
  assert count(p)==b-a,(p,count(p),b-a)
  print(tag,a,b,patch,flush=True)
  parts.append(f"file '{p}'\nduration {(b-a)/24:.9f}\n")
 join=Path(tag+'.txt')
 join.write_text(''.join(parts))
 temp=Path(tag+'-hel.mp4')
 run('-f','concat','-safe','0','-i',join,'-i',old,'-map','0:v','-map','1:a','-map','1:s?','-c','copy','-video_track_timescale','24','-movie_timescale','88200','-movflags','+faststart',temp)
 assert sorted(int(x.split(',')[0]) for x in packets(temp))==list(range(5285))
 temp.replace(target)
 for i in range(len(parts)):Path(f'{tag}/seg{i}.mp4').unlink()
for tag in sys.argv[1:] or ['w','p']:build(tag)
