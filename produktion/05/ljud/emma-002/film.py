from pathlib import Path
import os,json,subprocess as sp
os.chdir(Path(__file__).parent)
d=Path(os.environ['D'])
src=Path('../../../002-Ingrid.mp4')
cuts=json.load(open('klipp.json'))['cuts']
original=json.load(open('../ingrid-195113/klipp.json'))['cuts']
def ff(*args):
 sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)
def frames(f):
 return int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f]))
new=[2,3,6,8,12,13,14,15,17,21,22]
lines=[]
def append(p,length):
 assert frames(p)==length,(p,length,frames(p))
 lines.append(f"file '{p}'\nduration {length/24:.9f}\n")
def extract(p,start,length):
 ff('-ss',f'{start/24:.6f}','-i',src,'-map','0:v','-frames:v',length,'-c:v','copy',p)
 append(p,length)
for i,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
 p=d/f'film{i}.mp4'
 if i not in new:extract(p,original[i-1],b-a)
 else:
  length=72 if i==22 else b-a
  metrics=json.load(open(d/f'data{i}.json'))
  assert len(metrics)==length and any(r.get('E',[0]*4)[3]>0 for r in metrics),i
  append(p,length)
  if i==22:extract(d/'film22b.mp4',original[i-1]+72,b-a-72)
(d/'film.ffconcat').write_text(''.join(lines))
out=Path('../../../002-Emma-Ingrid.mp4')
ff('-f','concat','-safe',0,'-i',d/'film.ffconcat','-i','002.wav','-i','002.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','256k','-c:s','mov_text','-metadata:s:s:0','language=swe','-disposition:s:0','0','-movflags','+faststart',d/out.name)
assert frames(d/out.name)==cuts[-1]
ff('-xerror','-i',d/out.name,'-map','0:v','-map','0:a','-f','null','-')
(d/out.name).replace(out)
print(out,cuts[-1],'rutor')
