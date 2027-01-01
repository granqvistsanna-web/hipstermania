"""Pappersytan sitter på Emmas page, i huvudets lokala koordinater."""
import cv2 as cv
import numpy as np
from functools import lru_cache

@lru_cache(maxsize=1)
def paper():
 v=cv.VideoCapture('../../../../../002-TikTok-Dela-kort.mp4')
 v.set(cv.CAP_PROP_POS_FRAMES,143)
 ok,z=v.read();v.release()
 assert ok and z.shape[:2]==(1920,1080)
 # En bit ostörd pappersstruktur till vänster om Emmas glasögon i 002.
 a=cv.cvtColor(z[804:988,18:242],cv.COLOR_BGR2GRAY).astype(np.float32)
 grain=a-cv.GaussianBlur(a,(31,31),7)
 grain=np.clip(grain,-12,56)
 # Gör en sammanhängande yta med överlappande pappersbitar.
 rng=np.random.default_rng(42)
 p=np.zeros((600,820),'float32');q=p.copy()
 y,x=np.indices(grain.shape,dtype='float32')
 feather=np.minimum(np.minimum(x,223-x),np.minimum(y,183-y)).clip(0,25)/25
 for j in range(0,415,135):
  for i in range(0,595,161):
   r=np.s_[j:j+184,i:i+224]
   p[r]+=cv.flip(grain,int(rng.integers(-1,2)))*feather
   q[r]+=feather
 return (p/np.maximum(q,.01))[32:552,32:674]

def finish_hair(c,k,source,*,texture=True):
 if k not in ('T05','T06','T07','T09','T12','T13','T16','T20','T24','T25','T34','T35','T39','T42','T44','T45') and not k.startswith('Emma-'):return
 pair=k in ('T09','T39','T45')
 small=k in ('T34','T35','T42','T44')
 # Masken stoppas vid halsen. Egen kantlinje och lugg får ligga kvar.
 crop=c[:255 if pair else 288 if small else 452,:650]
 # Använd råbilden före färgljuset. Det röda axelpartiet får aldrig bli hår.
 b,g,r=cv.split(source[:crop.shape[0],:650,:3].astype('int16'))
 deep=k in ('T34','T35')
 mask=(r>g+14)&(r<(126 if deep else 109))&(g<61)&(b<86)&(r-g<(91 if deep else 67))
 filled=cv.morphologyEx(mask.astype('uint8'),cv.MORPH_CLOSE,np.ones((7,7),np.uint8))
 filled=cv.morphologyEx(filled,cv.MORPH_OPEN,np.ones((5,5),np.uint8))
 n,l,st,_=cv.connectedComponentsWithStats(filled)
 if n<2:return
 idx=1+int(st[1:,4].argmax());x,y,w,h,area=st[idx]
 if area<5500:return
 m=(l[y:y+h,x:x+w]==idx).astype('uint8')
 # Undvik enstaka ljusa korn och skiftningar utefter konturen.
 m=cv.GaussianBlur(cv.erode(m,np.ones((3,3),'uint8'),borderType=cv.BORDER_CONSTANT,borderValue=0).astype('float32'),(5,5),.85)
 patch=crop[y:y+h,x:x+w]
 # Samma kornstorlek i förhållande till huvudet. Dämpa strukturen i luggen.
 tone=np.float32([32,17,58])
 if texture:
  scale=.56 if pair else .70 if small else 1.
  tex=paper()
  M=np.float32([[scale,0,w*.5-321*scale],[0,scale,-26*scale]])
  grain=cv.warpAffine(tex,M,(w,h),borderMode=cv.BORDER_REFLECT)
  fx=np.arange(w,dtype='float32')/w
  grain*=np.clip(1.05-(fx-.36)*2,.36,1.05)
  tone=tone+grain[:,:,None]*.72
 ink=np.clip(patch-np.float32([34,19,67]),-21,24)*.24
 if k in ('T42','T44'):
  # Tona ut före käklinjen. Behåll källans hårtoppar, nacke och krage.
  fall=np.clip((.815-np.arange(h,dtype='float32')/h)/.28,0,1)
  m*= (fall*fall*(3-2*fall))[:,None]
 patch+=m[:,:,None]*(tone+ink-patch)
