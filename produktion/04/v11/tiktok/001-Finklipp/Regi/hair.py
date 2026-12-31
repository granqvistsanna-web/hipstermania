import numpy as np, cv2 as cv
from source720 import frame
from math import sin,pi,cos
from functools import lru_cache
def motion(k,t):
 # Håret sitter på samma led som pannan. Handleden och kroppen går i ordinarie takt.
 if k.startswith(('Emma-','Ingrid-')):
  e=k.startswith('Emma');r=t*pi/95
  phi=.21 if k.endswith('tal') else 1.67
  swing=(2.9 if e else 2.2)*sin(r)**2*(sin(2*r+phi)+.43)
  dip=(1.9 if e else 1.5)*sin(2*r)**2
  return ((169,202,225,360) if e else (179,207,274,360)),swing,dip
 if k=='T08':
  # Se tröjan utan att vända från profil till andra sidan.
  r=t*pi/95
  return (179,207,310,360),-7.7*sin(r)**2,3.8*sin(r)**2
 if k in ['T17','T18','T19','T22']:
  r=t*pi/95
  return (100,227,264,228),1.9*sin(r)**2,1.3*sin(2*r)**2
 return None
def centre(k,t,x,y,a,m):
 f=motion(k,t)
 if not f:return x,y,a,m
 (u,v,cut,right),s,d=f
 dx,dy=x-u,y-v;theta=s*pi/180
 return u+dx*cos(theta)-dy*sin(theta),v+dx*sin(theta)+dy*cos(theta)+d,a+s,m
@lru_cache(maxsize=12)
def cel(k,t):
 z=frame(k,t);f=motion(k,t)
 if not f:return z
 (u,v,cut,right),s,d=f
 u,v,cut,right,d=u*2,v*2,cut*2,right*2,d*2
 # Samma papperskant som i första bildrutan. Halsfästet tonas in över 16 pixlar.
 b=frame(k,0)[:cut,:right]
 M=cv.getRotationMatrix2D((u,v),-s,1);M[1,2]+=d
 # Rör aldrig krage eller axel. Fall av till exakt grundposen vid halsen.
 yy,xx=np.indices((cut,right),dtype='float32')
 a=np.clip((min(cut,v+48)-yy)/60,0,1);a=a*a*(3-2*a)
 if right<720:a*=np.clip((right-xx)/32,0,1)
 inv=cv.invertAffineTransform(M).astype('float32')
 tx=xx+a*((inv[0,0]-1)*xx+inv[0,1]*yy+inv[0,2])
 ty=yy+a*(inv[1,0]*xx+(inv[1,1]-1)*yy+inv[1,2])
 lay=cv.remap(b,tx,ty,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
 alpha=np.clip((cut-yy)/22,0,1)
 if right<720:alpha*=np.clip((right-xx-np.clip((yy-400)*1.8,0,134))/18,0,1)
 out=z.copy();alpha=alpha[:,:,None]
 out[:cut,:right]=np.rint(lay*alpha+z[:cut,:right]*(1-alpha))
 return out
