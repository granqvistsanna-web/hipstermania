"""B5 + fyra Flow-källor. Bygg från befintlig bildmanusrenderare utan att skriva i B5-originalet."""
import os,sys,subprocess as sp,json,shutil
from pathlib import Path
from functools import lru_cache
import cv2 as cv,numpy as np
QA=Path(__file__).resolve().parents[2]
root=QA/'kallor/v00'
katalog=QA.parents[1]/'kod'
os.environ.update(VERSION='B2',KUR='1',SPEL='1',VADER='1',PLATS='2',CHARACTER_LOOK='polished')
for name in ['EXTERIOR','ANKOMST']:os.environ.pop(name,None)
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vader as v,bygg as b
from spel004 import faces
from bygg import byte,sat,over
assert b.style.polish and b.style.neck_style['tracking']=='auto' and v.f+60==3476
dst=QA/'prov'
W,H=1080,1920
cv.setNumThreads(3)
def ease(x):
 z=sat(x);return z*z*(3-2*z)
def read(letter):
 cap=cv.VideoCapture(str(root/'tagningar'/(letter+'.mp4')))
 assert cap.get(cv.CAP_PROP_FPS)==24 and cap.get(cv.CAP_PROP_FRAME_COUNT)==96
 for j in range(96):
  ok,frame=cap.read();assert ok
  yield j,frame
 cap.release()
def smooth(arr,r=2):
 a=np.array(arr,dtype='f')
 return cv.GaussianBlur(a[:,None],(1,r*2+1),r*.57).reshape(a.shape)
# Rörelsemätning i 720p. Hår, blick och grepp är fasta i klipplagren.
def measure():
 pin=[];stance=[];muzzle=[]
 for j,a in read('A'):
  y,x=np.nonzero(a[300:550,560:715,1]<91)
  muzzle.append([x.mean(),y.mean()])
 for j,a in read('B'):
  if not j:ref=a[434:515,425:510].copy()
  m=cv.matchTemplate(a[400:540,390:540],ref,cv.TM_CCOEFF_NORMED)
  _,_,_,(u,w)=cv.minMaxLoc(m)
  val=m[w-1:w+2,u]
  pin.append(w-34+.5*(val[0]-val[2])/(val[0]+val[2]-2*val[1]+1e-8))
 for j,a in read('D'):
  bb,g,r=cv.split(a.astype('int16'));mask=g<np.maximum(bb,r)+60
  stance.append([np.where(mask[918:928])[1].max(),np.where(mask[1034:1046])[1].max(),
                 np.where(mask[765:828])[1].min()])
 return smooth(muzzle,1),smooth(pin),smooth(stance)
nose,pin,hip=measure()
def matrix(n,x,y,z):
 cx,top,w=b.cameras[n-1];s=1080/w
 return np.float32([[s*z/2,0,540+s*(x-cx)],[0,s*z/2,s*(y-top)]])
def warp(mat,img):return cv.warpAffine(img,mat,(W,H),flags=cv.INTER_CUBIC)
Y,X=np.ogrid[:H,:W]
vign=np.float32(.998-.075*((X-539)/540)**2-.055*((Y-883)/971)**2-.27*sat((Y-1380)/541)**1.4)
grain=np.random.default_rng(42).standard_normal((H,W),dtype='f')*4.9
grain+=cv.GaussianBlur(grain,(0,0),2)*3
@lru_cache(1)
def background(n):
 os.chdir(b.here)
 try:return warp(matrix(n,-45,0,1),b.bg(0))[:,:,:3].copy()
 finally:os.chdir(b.here.parent)
@lru_cache(3)
def actor(key):
 # Samma paper/lighting och originalrigg som i B5. actor applicerar automatisk
 # halsskugga efter glasögon, före eventuell beskärning. Behåll bara ett lager.
 os.chdir(b.here)
 try:return b.actor(key if key!=1 else 1,key==1)
 finally:os.chdir(b.here.parent)
# Flytta bara originalhundens huvud med den spårade nosen. B5-kopplet slutar vid halsbandet.
def dog(pic,k):
 j=9+k if k<21 else k-21+52
 # Avklingning inom det lilla lyftet. Håll sedan den lyssnande posen.
 d=nose[j]-nose[9]
 weight=np.clip((d@[ -12,-15])/369.,0,1)
 if weight<.002:return
 # Lokal pivot i B5/resenar.js. Nedskalad nos rör sig knappt en pixel.
 patch=pic[1316:1359,692:730].copy()
 y,x=np.mgrid[0:43,0:38].astype('f')
 a=np.arctan2(-d[1],230.)*ease((34-y)/9)*ease((y-5)/8)*ease((x-1)/5)*ease((37-x)/5)
 a=np.clip(a,0,.071)
 u=x-14;v0=y-37
 pic[1316:1359,692:730]=cv.remap(patch,14+u*np.cos(a)-v0*np.sin(a),37+v0*np.cos(a)+u*np.sin(a),cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT)

@lru_cache(1)
def setupc():
 layer,x,y,z=actor(5);m=matrix(3,x,y,z)
 rest=warp(m,layer)
 mf=m.copy();mf[:,:2]*=2/1.25;mf[0,2]-=40*mf[0,0]
 os.chdir(b.here)
 try:fore=b.actor(3,True)[0]
 finally:os.chdir(b.here.parent)
 fore[:,:,:3]=byte(.65*fore[:,:,:3])
 front=warp(matrix(3,-335,513,1),cv.GaussianBlur(fore,(0,0),6))
 bags=[cv.resize(cv.imread(str(root/'lager'/(c+'-pase.png')),-1),(720,1280),interpolation=cv.INTER_AREA) for c in 'CD']
 return rest,front,mf,bags,{}
def ember(pic,x,y):
 x,y=round(x),round(y)
 y0,y1=max(y-60,0),min(y+61,H);x0,x1=max(x-60,0),min(x+61,W)
 if y1<=y0 or x1<=x0:return
 rr=(X[:,x0:x1]-x)**2+(Y[y0:y1]-y)**2
 p=pic[y0:y1,x0:x1]
 p[:]=byte(p+np.exp(-rr[:,:,None]/1000)*np.float32([6,33,66])+np.exp(-rr[:,:,None]/93)*np.float32([44,106,210]))
 cv.circle(pic,(x,y),5,(162,233,255),-1,cv.LINE_AA)
def frame(n,k,t):
 if n==0 and k<60:
  pic=v.still(0).copy();dog(pic,k)
  return v.weather(pic,0,k,t)
 return v.draw(n or -1,k,t)
