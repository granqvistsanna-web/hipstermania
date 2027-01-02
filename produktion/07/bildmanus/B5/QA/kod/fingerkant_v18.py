"""T5, de två tidigare komponerade utsnitten med samma grepp som i D.
Använd fingerpapper från v10. Oförändrad alfa, oförändrade rörelser och kameror.
"""
import emma_v08 as e
from ingrid_v10 import paperhand
from film import *
flat_orig=a.flat
@lru_cache(2)
def flat(n,emma):
 old,_=flat_orig(n,emma)
 if n!=1 or emma:return old,None
 src,mat,raw,cam=a.reference(n,False)
 new=a.warp(mat,paperhand())
 assert np.array_equal(old[:,:,3],new[:,:,3])
 diff=cv.absdiff(old,new)
 mask=((np.max(diff[:,:,:3],axis=2)>0)&(old[:,:,3]>2))
 y,x=np.nonzero(mask)
 print('Fasta handen',n,x.min(),x.max(),y.min(),y.max(),len(x),flush=True)
 assert x.min()>861 and x.max()<1027 and y.min()>1050 and y.max()<1227
 return new,None
@lru_cache(1)
def side():
 # Bild 7 har samma hand och ett redan belyst, tryckt bakgrundslager.
 # Representera endast skillnaden i papprets kulör. Behåll kornet utanför alfan.
 src,mat,raw,cam=a.reference(7,False)
 im=a.fixed(7).copy()
 old=a.warp(mat,src)
 new=a.warp(mat,paperhand())
 assert np.array_equal(new[:,:,3],old[:,:,3])
 box=np.s_[1366:1810,991:1080]
 alpha=old[box][:,:,3]
 original=cv.imread(str(v.space/'figur7.png'),0)[box]
 assert cv.mean(cv.absdiff(original,alpha))[0]<.02
 m=alpha.astype('f')/255
 mix=a.vign[box]*m
 delta=(new[box][:,:,:3].astype('f')-old[box][:,:,:3].astype('f'))*mix[:,:,None]
 img=im[box]
 # Vid den redan lagrade JPG-kanten har färgen halv upplösning.
 # Tona av mot handens inre färg så att grönkorrigeringen inte lämnar en rosa linje.
 nxt=img.astype('f')+delta
 bb,gg,rr=cv.split(nxt)
 floor=np.maximum(.644*rr+.023*bb,bb+.19*(rr-bb))
 nxt[:,:,1]=np.maximum(gg,np.minimum(img[:,:,1],floor))
 img[:]=byte(nxt)
 print('Färg på två fingrar',np.sum(np.max(np.abs(delta),axis=2)>2),flush=True)
 return im
def scene(n,k,t):
 if n==1:return e.scene(n,k,t)
 assert n==7
 pic=side().copy()
 for emma in (False,True):a.playface(pic,n,k,emma)
 return v.weather(pic,n,k,t)
def prepare():
 e.setup()
 a.flat=flat
 a.staged.cache_clear()
def proof():
 prepare()
 for k,r in [(115,np.s_[1000:1390,840:1080]),(1400,np.s_[1360:1820,953:1080])]:
  n,t=cue(k)
  if n==1:
   a.flat=flat_orig;a.staged.cache_clear()
   old=e.scene(n,k,t)
   a.flat=flat;a.staged.cache_clear()
  else:old=a.scene(n,k,t)
  new=scene(n,k,t)
  y,x=np.nonzero(np.any(old!=new,axis=2))
  assert len(x)>40
  print(k,len(x),x.min(),x.max(),y.min(),y.max(),flush=True)
  chk=cv.absdiff(old,new)
  chk[r]=0
  assert np.max(chk)==0
  cv.imwrite(str(out('kontroll/tryck-v18-'+str(k)+'.png')),np.hstack([old[r],new[r]]))
def run():
 prepare()
 render('prov/v18/01.mp4',60,202,scene,15)
 render('prov/v18/06.mp4',1309,1572,scene,15)
if __name__=='__main__':
 if 'test' in sys.argv:proof()
 else:run()
