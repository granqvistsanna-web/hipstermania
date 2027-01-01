"""Emmas bågar, ritade en gång i huvudets koordinater som i 002."""
from functools import lru_cache
import math
import cv2 as cv
import numpy as np

@lru_cache(maxsize=3)
def acetate(scale):
 # Amberfärgad acetat med mörka fläckar som följer varje ring.
 if scale<8:
  return cv.resize(acetate(8),(124*scale,64*scale),interpolation=cv.INTER_AREA)
 y,x=np.indices((64*scale,124*scale),dtype=np.float32)/scale
 x-=62;y-=32
 r=np.hypot(abs(x)-28.85,y)
 ring=abs(r-25.5)<2.95
 hinge=(abs(x)>50)&(abs(x)<60)&(abs(y+2)<4.0)
 bridge=(abs(x)<5)&(abs(y+1-.06*x*x)<3.35)
 mask=(ring|hinge|bridge).astype('float32')
 rng=np.random.default_rng(2027)
 v=np.zeros_like(x)
 for size,amount in [(8,.12),(23,.065),(76,.05),(240,.05)]:
  v+=amount*cv.resize(rng.standard_normal((size,2*size)).astype('float32'),x.shape[::-1],interpolation=cv.INTER_CUBIC)
 v+=.68-.06*y/26
 for side in (-1,1):
  for i in range(16):
   a=(i+rng.uniform(-.32,.32))*math.pi/8
   u=28.85*side+25.7*math.cos(a);w=25.7*math.sin(a)
   cv.ellipse(v,(round((u+62)*scale),round((w+32)*scale)),(round(scale*rng.uniform(1.8,4.7)),round(scale*rng.uniform(1.2,4.6))),math.degrees(a),0,360,rng.uniform(-.14,.28),-1)
 # Oregelbundna fläckar i flera storlekar, även på skalmar och brygga.
 for u in (-58,-54,-2,2,53,58):
  cv.circle(v,(round((u+62)*scale),round((30+rng.uniform(-3,3))*scale)),int(scale*1.35),.12,-1)
 def noise(n):
  return cv.resize(rng.standard_normal((n,n*2)).astype('float32'),x.shape[::-1],interpolation=cv.INTER_CUBIC)
 v=cv.remap(v,(x+62+noise(24)*.67)*scale,(y+32+noise(24)*.67)*scale,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
 v=(cv.GaussianBlur(v,(11,11),2.4)+noise(42)*.107+noise(148)*.07).clip(0,1)
 v+=.095*(abs(x)>47)+.05*hinge
 edge=np.clip((r-26.7)*1.1,0,1)*np.clip((-y-(abs(x)-28.85)*.55)/21,0,1)
 bgr=np.float32([13,23,66])+v[:,:,None]*np.float32([14,58,108])+edge[:,:,None]*np.float32([21,37,44])
 return np.dstack((bgr*mask[:,:,None],mask))

def glasses(img,x,y,z,ang):
 scale=2 if z<1.6 else 4
 t=math.radians(ang);c=math.cos(t)*z/scale;s=math.sin(t)*z/scale
 half=math.ceil(67*z)+2
 l=max(0,int(x)-half);top=max(0,int(y)-half)
 roi=img[top:max(0,int(y)+half),l:max(0,int(x)+half)]
 if not roi.size:return
 M=np.float32([[c,-s,x-l-scale*(62*c-32*s)],[s,c,y-top-scale*(62*s+32*c)]])
 art=cv.warpAffine(acetate(scale),M,roi.shape[1::-1])
 roi[:]=np.rint(art[:,:,:3]+roi*(1-art[:,:,3:]))
