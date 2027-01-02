"""T5. Separera örhängen, grepp och rem. Inga nya poser i D-serien."""
from film import *
from spel_v1 import apply
from omtag import join,translate,tracks,reference,bag,sources,warp
from manus_v07 import lo,hi
real_take=a.take
@lru_cache(1)
def paperhand():
 # Bara kulören på tryckets kontur. Spårningen och den synliga cigaretten
 # kommer direkt från det godkända lagret.
 im=a.orig(False)[0].copy()
 q=im[584:865,675:884]
 bl,green,rd,alpha=cv.split(q.astype('f'))
 y,x=np.ogrid[:q.shape[0],:q.shape[1]]
 ex=ease((rd-118)/47)*ease((rd-bl-39)/27)*ease((green-rd*.63+3)/21)
 ex*=ease((y-10)/14)*ease((237-y)/42)
 # Avgränsa mot papperscigaretten ovanför och remmen nedanför.
 ex*=ease((rd*.746-bl)/34)
 ex*=1.-ease((y-138)/22)*ease((112.-x)/12)*ease((bl-121)/37)
 green-=ex*np.maximum(0,green-rd*.636)
 bl+=ex*np.maximum(0,rd*.45-bl)
 rd+=ex*np.maximum(0.,222-rd)*.2
 q[:,:,:3]=byte(cv.merge([bl,green,rd]))
 return im
@lru_cache(1)
def premul():
 return cv.cvtColor(paperhand(),cv.COLOR_RGBA2mRGBA)
@lru_cache(1)
def band():
 sh=bag(False).copy()
 # Följ sömmen precis som i blosset. Den avklippta remmen viker undan
 # bakom arm och axel. Gör det före förflyttning och innan handen ligger över.
 x=np.arange(466,518,dtype='f')[None,:]
 y=np.arange(453,519,dtype='f')[:,None]
 u=x-476.
 top=466.1+.138*u+.0134*u*u
 width=13.7-.141*u
 q=sh[453:519,466:518]
 tilt=ease((y-top+.73)/1.52)*ease((top+width-y+.8)/1.6)*ease((513-x)/11)
 mix=ease((x-469)/8)[:,:,None]
 col=np.float32([174,204,233])*(1.-.135*ease(u/23))[:,:,None]
 q[:,:,:3]=byte(q[:,:,:3]*(1-mix)+col*mix)
 q[:,:,3]=byte(q[:,:,3]*(1-mix[:,:,0])+255*tilt*mix[:,:,0])
 return sh
def take(n,c,j):
 if c[0]!='D':return real_take(n,c,j)
 layer,mat,raw,cam=reference(n,False)
 pts,loc=tracks(c);hm,gm=pts[j];track=loc[j]
 src=a.key(sources[False].get(c,j))
 # Sätt remmen på den rörliga sömmen.
 dx=track[2,0]*.6+track[1,0]*.4;dy=track[1,1]*.58+track[2,1]*.42
 sh=cv.warpAffine(band(),translate(dx,dy),(720,1280),flags=cv.INTER_LINEAR)
 y,x=np.ogrid[:1280,:720]
 mask=(src[:,:,0].astype('f')>src[:,:,2]+14.)&(x>439+dx)&(y>555+dy)&(y<792+dy)
 sh[:,:,3][mask]=0
 over(src,sh)
 rim=src[:,:,3]<240
 src[:,:,3][rim]=byte(src[:,:,3][rim]*.66)
 plate=warp(cam,cv.GaussianBlur(src,(5,5),.66))
 for head,T in ((True,hm),(False,gm)):
  M=join(cam,T)
  inv=cv.invertAffineTransform(M)
  x=inv[0,0]*X.astype('f')+inv[0,1]*Y.astype('f')+inv[0,2]
  y=inv[1,0]*X.astype('f')+inv[1,1]*Y.astype('f')+inv[1,2]
  if head:
   w=ease((428-y)/21)*ease((501-x)/48+ease((360-y)/45))
   tmp=warp(join(M,raw),layer)
  else:
   # Sätt handen ovanpå, men lämna fritt ovanför yttersta örringen
   # (som längst till x 472, y 370 i handens lokala koordinater).
   tmp=cv.cvtColor(warp(join(M,raw),premul()),cv.COLOR_mRGBA2RGBA)
   w=ease((x-470)/13)*ease((y-357)/16)*ease((547-y)/34)
   # Vid mötet ska inte kanten av originalpåsen förskjuta det rörliga bandet.
   strap=ease((y-453)/14)*ease((505-x)/12)
   blue,gr,rd,al=cv.split(tmp.astype('f'))
   hand=ease((rd-122)/44)*ease((rd*.78-gr)/14)*ease((rd-blue-25)/35)*ease((al-92)/52)
   w*=1-strap*(1-hand)
  plate=cv.blendLinear(tmp,plate,w,1-w)
 tr=join(cam,hm,cv.invertAffineTransform(cam))
 handtr=join(cam,gm,cv.invertAffineTransform(cam))
 return plate,(tr,handtr)
def setup():
 a.take=take;a.staged.cache_clear();apply('v07')
def scene(n,k,t):
 assert n in (5,6,8,9)
 return a.scene(n,k,None if lo<=k<hi else t)
def check(tag):
 setup()
 for k in (949,987,1003,1670,1696,1716,1744,2068,2105,2116,2124,2211):
  n,t=cue(k)
  cv.imwrite(str(out('kontroll/'+tag+'-%04d.png'%k)),scene(n,k,t))
  print(k,flush=True)
def write(ver):
 setup()
 for index,left,right in [(5,865,1309),(7,1572,2068),(8,2068,2243)]:
  render('prov/%s/%02d.mp4'%(ver,index),left,right,scene,15)
if __name__=='__main__':
 if 'test' in sys.argv:check('d10')
 else:write('v10')

