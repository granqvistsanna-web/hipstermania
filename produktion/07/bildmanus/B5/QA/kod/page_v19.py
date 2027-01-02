"""T3, avlägsna bara den gamla tagningens lösa hårrester under originalpagen.
Ingen ny skuggning, huvudrotation, ansiktsretusch eller bildsammanslagning.
"""
from film import *
import emma_v08 as e
import fingerkant_v18 as f
from loskant_v02 import dust
old=e.body
records={}
def body(c,j,img,hm,gm,loc):
 base=old(c,j,img,hm,gm,loc)
 bad,main=dust(c,j,base,hm,gm)
 alpha=base[:450,:,3]
 before=alpha.copy()
 alpha[bad]=0
 assert not np.any((before!=alpha)&(main>0))
 ys,xs=np.where(before!=alpha)
 records[(c,j)]=[c,j,len(xs),int(min(xs)) if len(xs) else 0,int(max(xs)) if len(xs) else 0,int(min(ys)) if len(xs) else 0,int(max(ys)) if len(xs) else 0]
 return base
def register():
 f.prepare()
 e.body=body
 a.staged.cache_clear()
def test():
 register()
 for k,r in [(135,(158,1061,580,1312)),(239,(265,1073,657,1375)),(2292,(605,1111,910,1360)),(2297,(577,1104,918,1375)),(2331,(588,1044,931,1369))]:
  n,t=cue(k)
  e.body=old;a.staged.cache_clear()
  before=e.scene(n,k,t)
  e.body=body;a.staged.cache_clear()
  after=e.scene(n,k,t)
  d=cv.absdiff(before,after)
  ys,xs=np.nonzero(np.max(d,axis=2))
  print(k,len(xs),'av',1080*1920,'gräns',xs.min(),xs.max(),ys.min(),ys.max(),'över 12',np.sum(np.max(d,axis=2)>12),flush=True)
  x,y,u,v=r
  cv.imwrite(str(out('kontroll/los-prov-%d.jpg'%k)),np.hstack([q[y:v,x:u] for q in (before,after)]),[cv.IMWRITE_JPEG_QUALITY,98])
def make():
 register()
 for section,start,end in [(1,60,202),(2,202,496),(9,2243,2473)]:
  render('prov/v19/%02d.mp4'%section,start,end,e.scene,15)
 assert len(records)==253
 rows=['tagning,kallruta,antal,x0,x1,y0,y1']
 rows+= [','.join(map(str,record)) for record in records.values()]
 out('kontroll/har-v19.csv').write_text('\n'.join(rows)+'\n')
if __name__=='__main__':
 if 'test' in sys.argv:test()
 else:make()
