"""Kontrollera varje helbild i båda jämförelsekolumnerna efter kodning mot rätt källtid.
Detaljutsnitt och förklarande text granskas i den spelade filen för sig.
"""
from jamfor_v02 import SECTIONS
from kontroll import dec,sha
from montage import *
import numpy as np, cv2 as cv,zlib
cv.setNumThreads(2)
def compare(v,delivery=False):
 duo=Path('prov','Jamforelse-'+v,'Fore-och-efter-004-'+v+'.mp4')
 tab=json.loads(duo.with_suffix('.json').read_text())
 assert len(tab)==len(SECTIONS)
 crc=[np.load('kontroll/rutor-'+p+'.npz')['ruta'] for p in ('v00',v)]
 if delivery:
  other=Path('Leverans-'+v)/duo.name
  assert sha(duo)==sha(other)
  duo=other
 b=(Path('Leverans-'+v)/path(v).name) if delivery else path(v)
 cur=iter(dec(duo))
 results=[]
 for j,(a,z,title,*_) in enumerate(SECTIONS):
  t=tab[j]
  assert t==dict(namn=title,start=len(results),original=a,langd=z-a)
  streams=[iter(dec(p,a,z)) for p in [path('v00'),b]]
  for n in range(a,z):
   im,full,_=next(cur)
   row=[len(results),j,n]
   for col,(g,x) in enumerate(zip(streams,(18,549))):
    raw,pix,uv=next(g)
    assert zlib.crc32(raw)==crc[col][n],(n,col)
    small=cv.resize(pix,(513,912),interpolation=cv.INTER_AREA)
    crop=full[238:1150,x:x+513]
    diff=cv.absdiff(small,crop)
    row.extend([cv.mean(diff)[0],cv.countNonZero(cv.compare(diff,16,cv.CMP_GE))])
   results.append(row)
  for g in streams:assert next(g,None) is None
  print(title,a,z,'motsvarar källrutorna',flush=True)
 assert next(cur,None) is None
 r=np.array(results)
 assert len(r)==sum(z-a for a,z,*_ in SECTIONS)==798
 print('Största medelavvikelse i luminans per bild',round(np.max(r[:,3]),3),round(np.max(r[:,5]),3),flush=True)
 assert max(r[:,3].max(),r[:,5].max())<2.1
 fn='kontroll/jamfor-'+('leverans-' if delivery else '')+v+'.csv'
 np.savetxt(fn,r,fmt=['%d']*3+['%.5f','%d']*2,delimiter=',',header='ruta,del,kallruta,diff_y_A,stora_A,diff_y_B,stora_B',comments='')
if __name__=='__main__':compare(sys.argv[1],'leverans' in sys.argv)
