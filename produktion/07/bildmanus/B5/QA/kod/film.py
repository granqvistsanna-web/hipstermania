"""Läs in baspaketet utan att öppna någon av dess utdata för skrivning."""
from pathlib import Path
import os,sys,subprocess as sp,hashlib,json,time,re
QA=Path(__file__).resolve().parents[1]
BASE=QA/'kallor/v00'
MASTER=BASE/'Kostymbyxorna-B5-Flow.mp4'
sys.path.insert(0,str(QA/'kod/bas'))
sys.dont_write_bytecode=True
import omtag as a
from omtag import cv, np, v, b, sp4, byte, over, sat, ease, lru_cache, W,H,X,Y
from riggbank_v01 import register
register(sp4,QA)
assert a.QA==QA and b.here==QA.parents[1]/'kod'
assert b.style.look==b.style.settings['default']=='polished'
assert b.style.neck_style['enabled'] and b.style.neck_style['tracking']=='auto'
assert len(v.lines)==40 and len(v.order)==40
TRACK=[[-60,0,0,'','']]+v.track
SEQ=[(n,start,t) for start,end,n,who,t in TRACK for k in range(start+60,end+60)]
assert len(SEQ)==3476
def sha(f):
 return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def out(path):
 path=(QA/path).resolve()
 assert QA in path.parents and 'kallor' not in path.relative_to(QA).parts and path!=MASTER
 path.parent.mkdir(exist_ok=True,parents=True)
 return path
@lru_cache(4)
def title(start):return v.captions(start)
def cue(k):
 n,start,t=SEQ[k]
 return n,title(start) if t else None
def checkpath(name):
 path=out(name)
 if path.exists():raise FileExistsError(path)
 return path
def render(file,start,end,scene,crf=15,preset='veryfast',extra=()):
 file=checkpath(file)
 tmp=checkpath(file.with_name('.'+file.stem+'-bygge.mp4'))
 args='ffmpeg -v error -n -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264'.split()+['-preset',preset,'-crf',str(crf),'-g','48',*extra,'-movflags','+faststart',str(tmp)]
 print('Utdata',file,flush=True)
 proc=sp.Popen(args,stdin=sp.PIPE)
 tm=time.monotonic();last=None
 try:
  for k in range(start,end):
   n,t=cue(k)
   if n!=last:print(n,k,round(time.monotonic()-tm,2),flush=True)
   last=n
   pic=scene(n,k,t)
   assert pic.shape==(H,W,3) and pic.dtype==np.uint8
   proc.stdin.write(memoryview(np.ascontiguousarray(pic)))
 finally:
  proc.stdin.close();err=proc.wait()
 assert err==0
 assert not file.exists()
 tmp.rename(file)
 if sys.platform=="darwin":sp.run(["chflags","nohidden",str(file)],check=True)
 print('Klar',str(file.name),start,end,round(time.monotonic()-tm,2),sha(file),flush=True)
def view_bgr(filepath,nums):
 cap=cv.VideoCapture(str(filepath))
 j=0
 for n in nums:
  if n<j or n-j>48:cap.set(cv.CAP_PROP_POS_FRAMES,n);j=n
  while j<n:assert cap.grab();j+=1
  ok,img=cap.read()
  assert ok
  j+=1
  yield n,img
 cap.release()
if __name__=='__main__':
 # Återskapa den allra första filen från den sparade kodversionen som kontroll.
 if sys.argv[1:] == ['forsta']:
  import inspect
  old=(BASE/'omtag-v1.py').read_text()
  s=old[old.index('def take('):old.index('# En kroppsrörelse')]
  exec(s,a.__dict__)
  render('kontroll/omtag-v1-repro.mp4',0,3476,a.scene)
 elif sys.argv[1:] == ['nara']:
  render('kontroll/nara-v00-repro.mp4',2068,2473,a.scene)
 else:raise SystemExit('Ange forsta eller nara')
