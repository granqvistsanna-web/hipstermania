"""Bygg tempoklippningen från 003 v10 och de två nya Flow-tagningarna."""
from pathlib import Path
import json, sys, subprocess, tempfile, os, threading
from functools import lru_cache
import numpy as np
import cv2 as cv
from concurrent.futures import ThreadPoolExecutor
from klipp import changes,times,revise,black,end,base,src,episode,prepare,keep,pos
options=sys.argv[2:]
scratch=tempfile.TemporaryDirectory(prefix='Publik-tempo-')
work=Path(sys.argv[1]).absolute() if len(sys.argv)>1 else Path(scratch.name)
work.mkdir(exist_ok=True,parents=True)
sys.argv[1:]=[str(work)]
sys.path[:0]=[str(src/'kod'),str(episode.parent)]
from characterlook import polish
assert polish
for cmd,tool,test in [('node','grafik.cjs','text/sub73.png'),('node',str(base/'mobil.cjs'),'tva-sms.ok'),('python3',str(base/'mix.py'),'ingrid-mix.ok'),('node',str(base/'text.cjs'),'ingrid-text.ok')]:
 marker=work/test
 refresh=not marker.exists()
 if test=='tva-sms.ok' and not refresh:
  sources=[base/'mobil.cjs',src/'kod/sms.cjs',src/'manus-v9.txt',base/'Emma-bakgrund.png']
  refresh=any(p.stat().st_mtime>marker.stat().st_mtime for p in sources)
 if refresh:
  subprocess.run([cmd,tool,str(work)]+([json.dumps(changes)] if test=="ingrid-text.ok" else []),cwd=src/'kod',check=True)
  if test.endswith('.ok'):(work/test).touch()
import film as f
import export as ex
from figurton import polished
from montage import paste,blend,keyed,smooth,clamp
f.starts[1]=65
last=f.shots.index('Axel')
f.shots[last:]=['Svart']
f.starts[last:]=[black,end]
f.rows[70]=['134.880','4','-']
revise(f.rows)
for i,n in times.items():f.frames[i]=n
f.blink[1][0]=6.24
old_act=f.act
def act(n,j):
 g,b,m=old_act(n,j)
 if j and 1355<=n<1395:return 'side',0,m
 if j and 419<=n<466 and g=='down':g='side'
 return g,b,m
f.act=ex.act=act
state=threading.local()
from detaljer import install
install(f)
# Det lågmälda "Ja" hörs före den första starka vokalen.
for n,mouth in enumerate('fbbf',1366):f.speech[n,1]=mouth
original=f.performer
@lru_cache(None)
def still(k):
 v=cv.VideoCapture(str(base/'Ingrid-lyssnar.mp4'))
 v.set(1,k)
 ok,r=v.read()
 assert ok
 v.release()
 b,a=keyed(cv.resize(r,(648,1152),interpolation=cv.INTER_AREA))
 y,x=np.ogrid[:1152,:648]
 m=1.-.094*((x-345)/400)**2-.075*clamp((y-680)/420)
 b=np.uint8(np.clip(b*m[:,:,None]*[.982,.978,.986]+[3.,0.,3.],0,255))
 return b,a
def pose(n):
 # Stilla poser mellan klippen. Större lutning när Ingrid lyssnar på Emma.
 if n<419:return 1
 if n<860:return 2
 if n<1182:return 1
 if n<2319:return 3
 if n<2797:return 2
 if n<3200:return 1
 return 0
@lru_cache(maxsize=36)
def listen(p,hand,gaze,brow,mouth):
 v,a=original(1,hand,gaze,brow,mouth)
 if p==0:return v,a
 v=v.copy();a=a.copy()
 # Möt det målade grundlagret över armbågarna. Handen och mobilens
 # kontakt ligger i ett sammanhållet lager i mobilposen.
 if not hand:
  b,al=still(62 if p==1 else 48)
  face=f.expression(1,gaze,brow,mouth)
  b=b.copy()
  x,y=(189,359) if p==1 else (192,357)
  paste(b,face,x,y)
  w=np.broadcast_to(clamp((881-np.arange(1152)[:,None])/90),(1152,648)).copy()
  v=blend(v,b,w)
  a=a*(1-w)+al*w
 # Sänk axeln mot Emma runt stödet på bordet, med oförändrad bordskontakt.
 rot,drop={1:(4.4,24),2:(6.5,31),3:(4.8,27)}[p]
 yy,xx=np.mgrid[:1152,:648].astype('f')
 mat=cv.getRotationMatrix2D((315,948),rot,1)
 mat[1,2]+=drop
 inv=cv.invertAffineTransform(mat)
 weight=clamp((949-yy)/164)
 weight=weight*weight*(3-2*weight)
 X=xx+weight*((inv[0,0]-1)*xx+inv[0,1]*yy+inv[0,2])
 Y=yy+weight*(inv[1,0]*xx+(inv[1,1]-1)*yy+inv[1,2])
 X,Y=X.astype('f'),Y.astype('f')
 return cv.remap(v,X,Y,cv.INTER_CUBIC),cv.remap(a,X,Y,cv.INTER_LINEAR)
def cast(j,hand,*expression):
 if not j:return original(j,hand,*expression)
 return listen(state.pose,hand,*expression)
# Registret för ansikten måste skilja på hållningarna.
@lru_cache(maxsize=40)
def paint(p,fn,*args):
 if fn==cast and args[0]:
  v,a=listen(p,*args[1:])
  return polished(v),a
 return old_paint(fn,*args)
old_paint=f.painted
f.performer=cast
f.painted=lambda fn,*args:paint(state.pose,fn,*args)
def picture(n):
 state.pose=pose(f.starts[f.shot(n)])
 if n<65:
  from gata import street
  return street(n-7)
 return f.render(n,polish=polish)

def build(k):
 a,b=f.starts[k:k+2]
 frames=[n for n in range(a,b) if keep[n]]
 name=f.shots[k]
 paths=[work/f'{t}{k}.mp4' for t in 'ct']
 for path in paths:
  if path.exists():path.unlink()
 sub=name!='Svart' and (name=='Sms' or any(len(f.rows[f.cue(n)])>3 for n in frames))
 writers=[ex.enc(path) for path in paths[:2 if sub else 1]]
 last=None
 for n in frames:
  key=(ex.token(n),f.cue(n),pose(n))
  if key!=last:
   img=picture(n)
   assert f.cue(n)!=6
   data=[img.tobytes()]
   if sub:data.append(f.sub(img,n).tobytes())
   last=key
  for enc,x in zip(writers,data):enc.stdin.write(x)
 for enc in writers:
  enc.stdin.close()
  assert enc.wait()==0
 if not sub:os.link(*paths)
 print('OK',k+1,name,len(frames),flush=True)

def join():
 prepare(work)
 for tag in 'tc':
  manifest=work/f'tempo-{tag}.txt'
  manifest.write_text(''.join(f"file '{tag}{k}.mp4'\n" for k in range(len(f.shots))))
  dest=base/('003-Lista'+('-utan-text' if tag=='c' else '')+'.mp4')
  subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(manifest),'-i',str(work/'tempo.wav'),'-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288','-video_track_timescale','12288','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest)],check=True)

 subprocess.run([sys.executable,'-B',str(base/'utdrag.py'),str(work)],check=True)

if __name__=='__main__':
 if 'prov' in options:
  for title,ids in [('sitt',[79,240,600,868,1182,1299,1772,2028,2670,3200]),('ute',[7,17,25,37,48,64])]:
   if title not in options:continue
   imgs=[cv.resize(f.sub(picture(n),n),(288,512),interpolation=cv.INTER_AREA) for n in ids]
   n=len(ids)//2
   cv.imwrite(str(work/(title+'.jpg')),np.vstack([np.hstack(imgs[:n]),np.hstack(imgs[n:])]),[1,96])
 elif 'join' in options:join()
 else:
  todo=[int(x)-1 for x in options] if options else list(range(len(f.shots)))
  with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(build,todo))
  if not options:join()
