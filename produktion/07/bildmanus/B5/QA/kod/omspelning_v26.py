"""Se slutet klippa till exakt tolv svarta och därefter direkt till de 60 gaturutorna.
Återanvänd samma H.264-paket som i kandidaten, även före sista närbilden.
"""
from montage_v21 import *
from kontroll_v21 import dec
from visningslogg import inspect
import numpy as np,zlib
def prepare(v):
 out=Path('prov/Omspelning-'+v)
 target=out/('Slut-och-borjan-'+v+'.mp4')
 files=manifest(v)
 ids=[13,14,0,1]
 length=sum(CUT[i+1]-CUT[i] for i in ids)
 if not target.is_file():
  lst=safe(out/'montage.txt')
  lst.write_text("ffconcat version 1.0\n"+''.join("file '../../%s'\nduration %.9f\n"%(files[i],(CUT[i+1]-CUT[i])/24) for i in ids))
  ff('-f','concat','-safe',0,'-i',lst,'-map','0:v:0','-an','-c:v','copy','-movflags','+faststart',safe(target))
 verify(target,length)
 data=np.load(QA/'kontroll'/('rutor-'+v+'.npz'))['ruta']
 actual=np.uint32([zlib.crc32(raw) for raw,y,uv in dec(target)])
 assert len(actual)==666
 assert np.array_equal(actual,np.r_[data[3012:],data[:202]])
 print(target,'identiska 666 bilder',flush=True)
 return target
def test(first,last):
 a,b=prepare(first),prepare(last)
 tag='Omspelning-'+first+'-'+last
 sp.run(['node','kod/visa-v1.cjs',tag,*[str(p)+'|1|6' for p in (a,b,b,a)]],check=True)
 rows=inspect(Path('visning')/tag)
 assert len(rows)==4 and all(r[-1] for r in rows)
 print('ABBA',len(rows),'spelningar, alla OK')
if __name__=='__main__':
 v=sys.argv[1]
 a=prepare(v)
 tag='Tva-varv-'+v
 sp.run(['node','kod/visa-v1.cjs',tag,*[str(a)+'|1|6']*2],check=True)
 rows=inspect(Path('visning')/tag)
 assert len(rows)==2 and all(r[-1] for r in rows),rows
 print('Två varv utan tapp',flush=True)

