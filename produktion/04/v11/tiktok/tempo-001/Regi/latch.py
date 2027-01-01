"""Låssidan i kortsekvensen. Gemensamma mått för närbilder och tvåbilder."""
import cv2 as cv
import numpy as np
from functools import lru_cache

def movement(k,t):
 # Följ underarmen från armbågen, med handen och kortet på samma led.
 u=np.clip((t-13)/26,0,1) if k=='T29' else 1.
 v=np.clip((t-6)/73,0,1) if k=='T33' else 0.
 ease=lambda a:a*a*(3-2*a)
 return float(4*ease(u)+2*ease(v)),float(6*ease(u)+9*ease(v))

def forearm(img,shift):
 # Hela handen rör sig stelt. Tona av förflyttningen längs ärmen.
 if callable(shift):return shift(img)
 dx,dy=shift
 if not dy:return img
 x0=304;y0=360;y1=890
 y,x=np.indices((y1-y0,img.shape[1]-x0),dtype='float32')
 u=np.clip(x/164,0,1)*np.clip(y/125,0,1)*np.clip((y1-y0-y)/120,0,1)
 u=u*u*(3-2*u)
 out=img.copy()
 out[y0:y1,x0:]=cv.remap(img,x+x0-2*dx*u,y+y0-2*dy*u,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
 return out

@lru_cache(maxsize=12)
def hardware(seam,scale,by):
 # Ett stilla dörrblad från samma scen. Handtaget går in över dörrbladet.
 src=cv.imread('frames/t3749.jpg')
 y,x=np.indices((1280,720-seam),dtype='float32')
 k=(720/188)/scale
 u=690-x*k
 v=772+(y-1280)*k+(by-244)*(720/188)
 # Förläng bara den tomma dörrytan utanför trycket.
 u=342+np.abs(u-342)
 return cv.remap(src,u,v,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)

def door(bg,seam,scale,by):
 if 0<=seam<720:
  top=max(0,round(1280+(12-by)*scale))
  bottom=min(1280,round(1280+(367-by)*scale))
  bg[top:bottom,seam:]=hardware(seam,scale,by)[top:bottom]

# Tempo 14: halvor av en partagning. Genomskinligt är (0,0,0,255) i det förmultiplicerade lagret.
def left(img,split=649):
 out=img.copy();out[:,split:]=(0,0,0,255)
 return out

def right(img,split=649):
 out=img.copy();out[:,:split]=(0,0,0,255)
 return longer(out,38)

def longer(img,rows=36):
 # Kläderna fortsätter rakt ned under tagningens nederkant.
 return cv.copyMakeBorder(img,0,rows,0,0,cv.BORDER_REPLICATE)
