"""B4 lägger 002:s ansiktsriggar på stilla kroppar. Inga kamerarörelser."""
import json,zlib,os
from pathlib import Path
from functools import lru_cache
import cv2 as cv,numpy as np
from bygg import over,cameras,setup,b5,SIZE
tmp=Path('kod/prov')
positions=json.loads((tmp/'spel.json').read_text())
@lru_cache(28)
def sprite(n,e,key):
 cx,top,w=cameras[n-1]
 X,Y=setup(n,e)[-2:]
 z=1080/w
 factor=z*(.95 if e else (.91 if n==14 else 1.02)*.909)
 if b5 and not e:factor*=SIZE
 x=round(540+(X-cx)*z-110*factor)
 y=round((Y-top)*z-72*factor)
 rgba=np.frombuffer(zlib.decompress((tmp/f'ansikten/{key}.bin').read_bytes(),-15),np.uint8).reshape(570,660,4)
 layer=cv.cvtColor(rgba,cv.COLOR_RGBA2BGRA)
 bounds=(54,69,545,396) if e else (171,110,336,385)
 i,j,u,v=bounds
 layer=layer[j:j+v,i:i+u]
 r=factor/3
 x+=round(i*r);y+=round(j*r)
 # Samma toning som på kroppen, filtrering med förmultiplicerad alfa.
 premul=cv.cvtColor(layer,cv.COLOR_RGBA2mRGBA)
 buf=cv.resize(premul,(round(u*r),round(v*r)),interpolation=cv.INTER_AREA if r<1 else cv.INTER_CUBIC)
 layer=cv.cvtColor(buf,cv.COLOR_mRGBA2RGBA)
 Y,X=np.ogrid[y:y+len(layer),x:x+layer.shape[1]]
 gain=.998-.075*((X-539)/540)**2-.055*((Y-883)/971)**2-.27*np.clip((Y-1380)/541,0,1)**1.4
 layer[:,:,:3]=np.uint8(.5+layer[:,:,:3]*gain.astype('f')[:,:,None])
 return layer,x,y
def faces(pic,n,k):
 for j,p in enumerate(positions[str(k)]):
  if p is not None:over(pic,*sprite(n,j==0,p[0]))
def wire(pic):
 # Kontaktledningens höjd följer strömavtagarens skena.
 cv.line(pic,(724,901),(1080,955),(51,33,45),2,cv.LINE_AA)
 cv.line(pic,(953,835),(953,936),(51,33,45),1,cv.LINE_AA)
 return pic
def arrive(j):
 pic=cv.imread(str(tmp/('kur/infart.png' if b5 else 'infart.png')))
 train=cv.imread(str(tmp/f'fram{j}.png'),-1)
 wire(pic)
 field=train[735:1610,590:,:3]
 grain=np.random.default_rng(42).standard_normal(field.shape[:2],dtype='f')
 field[:]=np.uint8(np.clip(field.astype('f')*.93+np.float32([5,2,6])+3.4*grain[:,:,None],0,255))
 over(pic,train)
 return pic
