"""Ljus från kuren och sammanhållna koordinater för Ingrids kropp, ansikte och glöd."""
import cv2 as cv
import numpy as np
from functools import lru_cache

SIZE=1.04

def ingrids_point(n,x,y):
 # Stegets stödjande fot och den stående kroppens lodlinje.
 cx,cy=(550,1745) if n==14 else (531 if n<15 else 561,1530)
 return cx+(x-cx)*SIZE,cy+(y-cy)*SIZE

def lit(v,a,cyan,hair=None):
 # Använd färg från hårets inre ända ut i utfallande alfa.
 # Släpp igenom ansiktet, luggen, handen och cigaretten oförändrade.
 if cyan:
  h=len(hair)
  patch=v[:h];opacity=a[:h]
  interior=cv.erode(hair,np.ones((7,7),np.uint8))
  detect=cv.dilate(hair,np.ones((23,23),np.uint8))
  band=(1-cv.erode(opacity,np.ones((13,13),np.uint8)))*detect
  inside=cv.GaussianBlur(interior,(35,35),6.2)
  cleaned=cv.GaussianBlur(patch.astype('f')*interior[:,:,None],(35,35),6.2)
  cleaned/=np.maximum(.00001,inside[:,:,None])
  w=np.clip(1.7*band,0,1)*(inside>.0001)
  patch[:]=cv.blendLinear(patch,np.uint8(np.clip(cleaned+.5,0,255)),1-w,w)
 # Ljusröret ger ett mjukt nedåtriktat ljus. Ingen symmetrisk konturlinje.
 cloud=cv.GaussianBlur(a,(0,0),12)
 top=np.maximum(0,cloud-np.roll(cloud,12,axis=0))
 falloff=np.clip(1.1-np.arange(len(a),dtype='f')[:,None]/(1390 if cyan else 1100),0,1)
 glint=np.clip(top*2.7,0,1)*falloff
 strength=glint*glint*(.095 if cyan else .26)+falloff*.032
 warm=np.float32([103,168,254])
 return np.uint8(np.clip(.5+v+(warm-v)*strength[:,:,None],0,255))

def ground(pic):
 # Ljuset ligger i stenarnas befintliga speglingar.
 part=pic[1230:]
 y,x=np.ogrid[1230:1920,0:1080]
 b,g,r=cv.split(part.astype('f'))
 weight=np.clip((y-1240+x*.019)/48,0,1)
 pool=np.exp(-((x-552)/700)**2-((y-1740)/647)**2)*weight
 highlight=np.clip((r-35)/75,0,1)
 base=part.astype('f')*np.float32([.85,.94,1.08])+np.float32([6,14,32])
 base+=highlight[:,:,None]*np.float32([6,23,48])
 v=part+(base-part)*pool[:,:,None]
 def cast(cx,cy,w,h):
  return np.exp(-((x-cx)/w)**2-((y-cy)/h)**2)
 # Mjuka skuggor under båda kroppar, mindre avtryck under den lyfta hälen.
 shadow=.39*cast(350,1832,248,45)+.39*cast(804,1789,245,37)
 for cx,cy,w in [(276,1837,82),(410,1840,84),(694,1794,105),(947,1789,58)]:
  shadow+=.57*cast(cx,cy,w,10)+.14*cast(cx,cy+45,w*.65,75)
 part[:]=np.uint8(np.clip(v*(1-.89*np.clip(shadow,0,.92)[:,:,None])+.5,0,255))
