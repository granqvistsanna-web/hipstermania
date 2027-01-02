"""Håll redan skapade montagebitar lokala till efter leveranskontrollen på iCloud."""
import concurrent.futures as cf,os,sys,resource
from montage import *
def hold():
 chosen=[]
 for version in ('v17','v18','v19'):
  A=path(version)
  if A.is_file():chosen.extend([A,A.with_suffix('.srt'),A.with_name('montage.txt'),A.with_name('val.json'),*map(Path,manifest(version))])
  chosen.extend(sorted(A.parent.glob('[0-9][0-9].mp4')))
 for pattern in ['Leverans-v*/*','prov/T5?-v18/*','prov/T3?-v19/*','kontroll/film-v*.json','kontroll/rutor-v*.npz','Ljud-v01/*v0*.*','manus-v07/*','kontroll/ljusprov-*.png']:
  chosen.extend(Path('.').glob(pattern))
 files=list(dict.fromkeys([p for p in chosen if p.is_file()]))
 keep=[]
 def ready(p):
  assert QA in p.resolve().parents
  f=p.open('rb')
  f.read(1);keep.append(f)
  if str(p).endswith('.mp4') and getattr(p.stat(),'st_flags',0)&0x8000:sp.run(['chflags','nohidden',str(p)],check=True)
  return p
 print('Antal',len(files),flush=True)
 with cf.ThreadPoolExecutor(5) as pool:
  for f in cf.as_completed([pool.submit(ready,p) for p in files]):
   if f.exception():print('Kontrollera',f.exception(),flush=True)
 print('Redo',len(keep),flush=True)
 if 'behall' in sys.argv:sys.stdin.readline()
 for f in keep:f.close()
if __name__=='__main__':hold()
