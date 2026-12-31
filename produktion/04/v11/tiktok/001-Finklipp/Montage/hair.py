"""En hel tagning per pose. Sätt huvudrörelsen på halsleden utan dubbla konturer."""
import math,json
import numpy as np, cv2 as cv
from source720 import frame
from functools import lru_cache
tracks=json.load(open('spar.json'))
def motion(k,t):
 # Behåll handen mot höften under hela tröjrepliken. Ingen halv profilvändning.
 if k=='T08':
  return 179,207,-7.7*math.sin(math.pi*t/95)**2,3.8*math.sin(math.pi*t/95)**2
 if k in ('Emma-tal','Emma-lyssna','Ingrid-tal','Ingrid-lyssna'):
  # Vikten stannar i samma tagning. Minska bara de största huvudutslagen.
  a=tracks[k][t][2];ang=-.52*a if k.startswith('Emma') else -.46*a
  return (169,202,ang,0.) if k.startswith('Emma') else (179,207,ang,0.)
 return None
def centre(k,t,x,y,a,m):
 f=motion(k,t)
 if not f:return x,y,a,m
 u,v,s,d=f
 dx,dy=x-u,y-v;theta=s*math.pi/180
 return u+dx*math.cos(theta)-dy*math.sin(theta),v+dx*math.sin(theta)+dy*math.cos(theta)+d,a+s,m
@lru_cache(maxsize=3)
def taper(v):
 # En enda kontinuerlig avbildning av huvud, hår och hals till samma axelfäste.
 y,x=np.indices((v+54,720),dtype='float32')
 a=np.clip((v+40-y)/82,0.,1.);a=a*a*(3-2*a)
 return y,x,a
@lru_cache(maxsize=16)
def cel(k,t):
 z=frame(k,0 if k=='T08' else t)
 f=motion(k,t)
 if not f:return z
 u,v,s,d=f
 if abs(s)<.07:return z
 yy,xx,a=taper(v*2)
 M=cv.getRotationMatrix2D((2*u,2*v),-s,1);M[1,2]+=d*2
 b=cv.invertAffineTransform(M).astype('float32')
 tx=xx+a*((b[0,0]-1)*xx+b[0,1]*yy+b[0,2])
 ty=yy+a*(b[1,0]*xx+(b[1,1]-1)*yy+b[1,2])
 out=z.copy();out[:len(yy)]=cv.remap(z,tx,ty,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
 return out
