from pathlib import Path
import os,json,subprocess as sp,sys
os.chdir(Path(__file__).parent)
d=Path(os.environ['D'])
src=Path('../../helfilm-flow/ingrid/Balkongen-Ingrid.mp4')
cuts=json.load(open('klipp.json'))['cuts']
original=json.load(open('../../helfilm-hybrid/slut-johan/klipp.json'))['cuts']
def ff(*args):
 sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)
def frames(f):
 return int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f]))
new=[2,3,5,6,7,8,9,11,12,15,17,18,24]
lines=[]
for i,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
 p=d/f'film{i}.mp4'
 if i not in new:
  if not p.exists():ff('-ss',f'{original[i-1]/24:.6f}','-i',src,'-map','0:v','-frames:v',b-a,'-c:v','copy',p)
 elif 'extract' in sys.argv:continue
 assert frames(p)==b-a,(i,b-a)
 if i in new:
  metrics=json.load(open(d/f'data{i}.json'))
  assert len(metrics)==b-a
  if i not in [2,6,11]:assert any(r.get('I',[0]*4)[3]>0 for r in metrics),i
 lines.append(f"file '{p}'\nduration {(b-a)/24:.9f}\n")
if 'extract' in sys.argv:sys.exit(0)
(d/'film.ffconcat').write_text(''.join(lines))
out=Path('../../../002-Ingrid.mp4')
ff('-f','concat','-safe',0,'-i',d/'film.ffconcat','-i','002-Ingrid.wav','-i','002-Ingrid.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','256k','-c:s','mov_text','-metadata:s:s:0','language=swe','-disposition:s:0','0','-movflags','+faststart',d/out.name)
assert frames(d/out.name)==cuts[-1]
ff('-xerror','-i',d/out.name,'-map','0:v','-map','0:a','-f','null','-')
(d/out.name).replace(out)
print(out,cuts[-1],'rutor')
