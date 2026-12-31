"""Jämför nya rutor med 004 och gör översikter i arbetsmappen."""
import subprocess as sp,numpy as np,cv2 as cv,json,os,sys
from pathlib import Path
d=Path(os.environ['D'])
cv.setNumThreads(1)
def small(path,n):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-threads','2','-i',path,'-an','-filter_threads','1','-vf','scale=204:115:flags=fast_bilinear','-pix_fmt','bgr24','-threads','1','-f','rawvideo','-']),np.uint8).reshape(n,115,204,3)
if not (d/'ref.npy').exists():np.save(d/'ref.npy',small('../montage-04/Balkongen-004.mp4',3348))
ref=np.load(d/'ref.npy',mmap_mode='r')
rows=[]
for num,a,b,_,_ in json.loads(Path('timeline.json').read_text()):
 if sys.argv[1:] and str(num) not in sys.argv[1:]:continue
 if not (d/f'data{num}.json').exists(): continue
 path=d/f'film{num}.mp4'
 if not (d/f'qa{num}.npy').exists() or path.stat().st_mtime>(d/f'qa{num}.npy').stat().st_mtime:np.save(d/f'qa{num}.npy',small(path,b-a))
 v=np.load(d/f'qa{num}.npy')
 dif=np.abs(ref[a:b].astype('int16')-v).mean((1,2,3))
 peak=np.argmax(dif)
 print(num,round(dif.mean(),2),round(dif.max(),2),a+peak,flush=True)
 x=np.hstack([ref[a+peak],v[peak],v[(b-a)//2]])
 cv.putText(x,str(num),(3,13),cv.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1)
 rows.append(x)
if rows:cv.imwrite(str(d/'qa.jpg'),np.vstack(rows))
