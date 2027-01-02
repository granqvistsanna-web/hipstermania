"""Lyssna, invänta svaret och läsa om. Originalriggarnas ögonlock, bryn och mun."""
from functools import lru_cache
import cv2 as cv
import numpy as np
from polish import planes,frames,f

def smooth(x,l,r):
 v=np.clip((x-l)/(r-l),0.,1.)
 return v*v*(3.-2.*v)

def byte(x):return np.uint8(np.clip(np.rint(x),0,255))

@lru_cache(4)
def mouth(frame,x,y,w,h):
 # Plocka munnen ur den slutbelysta huvudfilmen vid samma bord.
 img=list(frames(f,frame,frame+1))[0]
 return tuple(plane[y//k:(y+h)//k,x//k:(x+w)//k].astype('f')
              for k,plane in zip((1,2,2),planes(img)))

def lids(n,img):
 # Lyft överlocket 5 px på originalriggens teckning. Behåll blicken
 # och ögonvitans nedre båge. All förflyttning tas upp ovanför pupillspetsen.
 ease=smooth(n,2324,2328)*(1.-smooth(n,2335,2341))
 if ease<=0:return
 for k,layer in zip((1,2,2),planes(img)):
  for l,t,w,h,cx,cy,angle in [(202,982,132,70,266.,1014.3,-.033),(350,964,160,70,429.,996.,.001)]:
   r=layer[t//k:(t+h)//k,l//k:(l+w)//k]
   v,u=np.mgrid[:h//k,:w//k].astype('f')
   x=l+k*u+(k-1)*.5
   y=t+k*v+(k-1)*.5
   a=y-cy-angle*(x-cx)
   delta=5.1*ease
   dy=delta*smooth(a,-25,-14)*(1.-smooth(a,7.-delta,15))
   dy*=smooth(u*k,1,9)*smooth(u*k,w-1,w-9)
   r[:]=cv.remap(r,u,np.float32(v+dy/k),cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)

def brows(n,img):
 # På "hela kvällen" kommer de inre brynändarna upp med en rutas mellanrum.
 # Ge dem vikten före "Du" och anslut till det befintliga lyftet på "skojar".
 for k,layer in zip((1,2,2),planes(img)):
  for l,t,w,h,near in ((206,910,124,80,False),(360,890,136,82,True)):
   delay=0 if near else 1
   # Ursprungliga bryn går redan upp 4,8 respektive 1,4 px på ruta 2341–42.
   # Anslut mjukt till det läget utan ett extra lyft mitt i repliken.
   remaining=.40 if near else .17
   target=1.-(1.-remaining)*smooth(n,2335,2342)
   ease=smooth(n,2325+delay,2330+delay)*target-remaining*smooth(n,2340,2342)
   if ease<=0:continue
   region=layer[t//k:(t+h)//k,l//k:(l+w)//k]
   v,u=np.mgrid[:h//k,:w//k].astype('f')
   x=l+k*u+(k-1)*.5
   y=t+k*v+(k-1)*.5
   if near:
    shape=934.2+.00335*(x-430)**2
    strength=np.clip((476-x)/98,0,1)
    mask=smooth(x,367,374)*smooth(x,482,475)
    lift=ease*(3.4+14*strength)
   else:
    shape=957.2+.0054*(x-280)**2
    strength=np.clip((x-225)/77,0,1)
    mask=smooth(x,218,225)*smooth(x,312,304)
    lift=ease*(1.9+10.7*strength)
   # Följ varje målad båge och dess smala skugga. Undanta hår och ögonlock.
   base=region.astype('f')
   edge=mask*smooth(abs(y-shape),21,15)
   bare=cv.remap(base,u+(9 if not near else -10)/k,v-32/k,cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
   clean=base+(bare-base)*edge
   mvx=u+ease*strength*(1.2 if near else -1.)/k
   mvy=v+lift/k
   def ink(img):
    return cv.remap(img,np.float32(mvx),np.float32(mvy),cv.INTER_CUBIC,borderMode=cv.BORDER_CONSTANT)
   moved=ink(edge)
   region[:]=byte(clean*(1-moved)+ink(base*edge))

def wait_for_ingrid(img):
 # Emmas sista neutrala mun före leendet, ruta 2493 plus åtta källrutor.
 art=mouth(2501,336,890,84,48)
 for k,layer,ink in zip((1,2,2),planes(img),art):
  y,x=np.mgrid[890:938:k,336:420:k].astype('f')
  m=smooth(abs(x-377),35,27)*smooth(abs(y-911),17,12)
  out=layer[890//k:938//k,336//k:420//k]
  out[:]=byte(out+(ink-out)*m)

def corners(img,amount,closer):
 # Samma två slutna munformer i de båda närbilderna. Följ mitten av
 # läpplinjen i varje teckning så att den förblir en enda röd kontur.
 straight=mouth(3047,654,802,136,76)
 smile=mouth(3055,654,802,136,76)
 cx,cy,z=(702.,959.5,8./7) if closer else (719.,839.5,1.)
 l,t=(628,922) if closer else (654,802)
 w,h=(156,82) if closer else (136,76)
 a=amount
 for k,layer,rest,happy in zip((1,2,2),planes(img),straight,smile):
  out=layer[t//k:(t+h)//k,l//k:(l+w)//k]
  y,x=np.mgrid[:h//k,:w//k].astype('f')
  sub=(k-1)*.5
  X=(x*k+l+sub-cx)/z
  Y=(y*k+t+sub-cy)/z
  u=(X-6.5*a)/(33.-2.*a)
  # Två fästpunkter för mungiporna. Den bortre stannar lite högre.
  flat=-1.24*u
  arc=.12-.90*u-7.5*u*u-1.6*u**4
  delta=Y-((1.-a)*flat+a*arc)
  u0=719.+33.*u
  v0=839.5+flat+delta*9./(9.+3.*a)
  u1=725.5+31.*u
  v1=839.5+arc+delta*12./(9.+3.*a)
  def take(src,px,py):
   return cv.remap(src,np.float32((px-654-sub)/k),np.float32((py-802-sub)/k),cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
  pigment=(1.-a)*take(rest,u0,v0)+a*take(happy,u1,v1)
  m=smooth(abs(X-3),45,39)*smooth(abs(Y+3),20,15)
  out[:]=byte(out+(pigment-out)*m)

def play(n,img):
 if 2325<=n<2341:lids(n,img)
 if 2326<=n<2342:brows(n,img)
 if 2494<=n<2509:wait_for_ingrid(img)
 if 3046<=n<3050:corners(img,smooth(n,3045,3050),False)
 if 3139<=n<3152:corners(img,1.-smooth(n,3147,3152),True)
 return img
