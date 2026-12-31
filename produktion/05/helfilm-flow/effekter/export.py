"""Bygg en fristående MP4 med bildexakta pauser och motsvarande SRT."""
import os,subprocess as sp,json,sys,shutil,time
from pathlib import Path
base=Path(__file__).resolve().parent
os.chdir(base)
d=Path(os.environ['D']).resolve()
dst=Path('../../../002-TikTok-effekter.mp4')
ed=json.loads(Path('../dialog-v3/klipp.json').read_text())
ranges={int(k):v for k,v in json.loads(Path('delar.json').read_text()).items()}
cuts=ed['cuts']
def rows(path):
 return json.loads(path.read_text())
def ff(*opts):
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-filter_complex_threads','1',*map(str,opts)],check=True)
def stamp(f):
 m,u=divmod(round(f*1000/24),60000)
 return f'00:{m:02}:{u//1000:02},{u%1000:03}'
def probe(file):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
items=[];frames=[]
for n,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
 clean=d/'original'/f'film{n}.mp4'
 out=d/f'film{n}.mp4'
 clip=out if n not in [1,3,7,10,13,16] else clean
 if '--wait' in sys.argv:
  for _ in range(120):
   if (clip.parent/f'data{n}.json').exists():break
   time.sleep(2)
 if not (clip.parent/f'data{n}.json').exists() or n in ranges and not (clean.parent/f'data{n}.json').exists():
  print('Saknas',n,flush=True)
  if '--partial' in sys.argv:continue
  raise FileNotFoundError(clip)
 data=rows(clip.parent/f'data{n}.json')
 if n in ranges or n==27:
  merged=d/f'scen{n}.mp4'
  args=['-threads',2,'-i',out]
  filters=[];tags=[]
  def run(i,start,end,extra=0):
   if start>=end:return
   name=f'[v{len(tags)}]'
   trail=',tpad=stop_mode=clone:stop='+str(extra) if extra else ''
   filters.append(f'[{i}:v]trim=start_frame={start}:end_frame={end},setpts=PTS-STARTPTS{trail}'+name)
   tags.append(name)
  if n==27:
   run(0,0,3777-a,24);run(0,3777-a,b-a)
  else:
   x,y=ranges[n]
   assert len(data)==y-x,(n,len(data))
   old=rows(clean.parent/f'data{n}.json')
   assert len(old)==b-a
   data=old[:x-a]+data+old[y-a:]
   args+=['-threads',2,'-i',clean]
   run(1,0,x-a)
   if n==15:
    run(0,0,1,9);run(0,1,y-x)
   else:run(0,0,y-x)
   run(1,y-a,b-a)
  filters.append(''.join(tags)+f'concat=n={len(tags)}:v=1:a=0[v]')
  if not merged.exists() or merged.stat().st_mtime<max(out.stat().st_mtime,clean.stat().st_mtime if n!=27 else 0):
   print('Klipper',n,flush=True)
   ff(*args,'-filter_complex',';'.join(filters),'-map','[v]','-c:v','libx264','-threads',3,'-r',24,'-preset','veryfast','-crf',15,'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',merged)
  clip=merged
 assert [z['t'] for z in data]==list(range(a,b)),n
 frames+=data
 count=b-a+{15:9,27:24}.get(n,0)
 if '--partial' in sys.argv:continue
 s=probe(clip)[0]
 print(n,count,s['nb_frames'],flush=True)
 assert int(s['nb_frames'])==count and (s['width'],s['height'])==(1080,1920),(n,s)
 items.append(f"file '{clip.relative_to(d)}'\nduration {count/24:.9f}\n")
if '--partial' in sys.argv:sys.exit(0)
assert len(frames)==3784
captions=[]
for i,(a,b,text) in enumerate(ed['subs'],1):
 for frame in frames[a:b]:
  size,x,y,x1,y1,lines=frame['text']
  assert x>=79 and x1<=923 and y>=220 and y1<=400,(i,frame['text'])
  assert ' '.join(lines)==' '.join(text.split())
 start=a+9*(a>=2592)
 end=b+9*(b>2592)+24*(b>=3777)
 captions.append(f'{i}\n{stamp(start)} --> {stamp(end)}\n'+'\n'.join(lines)+'\n\n')
(d/'seq.ffconcat').write_text(''.join(items))
tmp=d/'master.mp4'
ff('-f','concat','-safe',1,'-i',d/'seq.ffconcat','-i',d/'effekter.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','-metadata','title=Hipstermania 002 · Balkongen · Effekter','-metadata:s:a:0','language=swe',tmp)
v,a=probe(tmp)
assert abs(float(a['duration'])-3817/24)<.003 and int(v['nb_frames'])==3817
pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts','-of','csv=p=0',tmp]).splitlines()
assert sorted(map(int,pts))==list(range(0,3817*512,512))
print('Avkodar',v['nb_frames'],v['duration'],a['duration'],flush=True)
ff('-threads',3,'-xerror','-i',tmp,'-progress',d/'decode.log','-f','null','-')
shutil.copyfile(tmp,dst)
dst.with_suffix('.srt').write_text(''.join(captions))
print(dst,len(captions),v['duration'],a['duration'])
