"""Läs Flow-filer i 720p. Rörelsepunkterna i riggen är i halva upplösningen."""
import cv2 as cv,numpy as np,csv,functools
with open('Klipp.csv',encoding='utf-8-sig') as file:
 names={r[3][:-4]:r[4] for r in list(csv.reader(file,delimiter=';'))[1:]}
@functools.lru_cache(maxsize=3)
def source(key):
 c=cv.VideoCapture('../../flow-001/Klipp-001/Flow-720p/'+names[key])
 assert c.isOpened() and c.get(7)==96 and c.get(5)==24,key
 return c
@functools.lru_cache(maxsize=16)
def raw(key,j):
 c=source(key)
 if c.get(1)!=j:c.set(1,j)
 ok,z=c.read()
 assert ok and min(z.shape[:2])==720,(key,j)
 return z
Y,X=np.mgrid[:1280,:720].astype('float32')*.5
def frame(key,i):
 if not key.startswith('T'):return raw(key,i)
 k=int(key[1:])
 maps={1:([0,5,39,95],[0,2,36,36]),2:([0,24,44,55,95],[16,16,6,0,0]),3:([0,23,32,59,95],[0,8,68,95,95]),12:([0,43,52,95],[0,43,43,0]),14:([0,7,9,65,95],[0,0,18,74,95]),15:([0,39,53,95],[76,29,29,76]),16:([0,42,52,95],[83,18,18,83]),23:([0,12,38,53,75,95],[36,36,53,53,36,36]),25:([0,95],[95,0]),32:([0,26,34,48,60,95],[18,18,48,51,55,95]),33:([0,26,34,53,95],[14,14,44,50,95])}
 a,b=maps.get(k,([0,95],[0,95]));j=round(np.interp(i,a,b));z=raw(key,j).copy()
 if k in [1,2,3]:
  # Keep beer hand and torso on the first frame from this take.
  border=np.where(Y>409,193,166) if k==1 and j<=22 else 156
  alpha=np.clip((X-border)/8,0,1)*np.clip((Y-120)/22,0,1)
  z=cv.convertScaleAbs(z+(raw(key,0).astype('float32')-z)*alpha[:,:,None])
 if k in (32,33):
  # Preserve the unmodified head and body. Anchor the outer corner and distribute the wrist translation up the sleeve.
  if i<34 and j>20:j=18 if k==32 else 14;z=raw(key,j).copy()
  b0,g,r=cv.split(z[:690,460:].astype(int));ys,xs=np.where((r>125)&(r>g*1.65)&(g<112));idx=np.argmax(xs+ys*.85)
  tx,ty=333-(230+xs[idx]/2),319-ys[idx]/2
  f0=np.clip((X-113)/91,0,1);u=f0*f0*(3-2*f0)
  z=cv.remap(z,(X-u*float(tx))*2,(Y-u*float(ty))*2,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
 if k in (14,15,37):
  # The first few edge pixels can cut into the cloth. Continue the curved sleeve using its own edge.
  if k==37:z=cv.flip(z,1)
  y0,y1=(540,920) if k!=37 else (560,908)
  mask=z[y0:y1,0,1]<124;ys=np.where(mask)[0]+y0
  if len(ys)>1:
   d=(ys[-1]-ys[0]+1)/2
   for y in ys:
    dy=abs((y-ys.mean())/d)
    length=int(max(0,(1-dy**2)*d*d/140))
    if length>0:
     vals=z[y,6:6+length][::-1].copy()
     z[y,:length]=vals
  z=cv.copyMakeBorder(z,0,0,18,0,cv.BORDER_REPLICATE)
  z[:,:18]=(14,243,9)
  if len(ys)>1:
   for y in ys:
    length=min(16,round(max(0,1-((y-ys.mean())/d)**2)*d*d/124))
    if length:z[y,18-length:18]=z[y,24:24+length][::-1]
  z=z[:,:720]
  if k==37:z=cv.flip(z,1)
 if k in (5,6,7,8,29,32,33):
  pad=28 if k<8 else 10
  if k==8:z=cv.flip(z,1)
  t=cv.copyMakeBorder(z,0,0,pad,0,cv.BORDER_REPLICATE);t[:,:pad]=z[0,0]
  yy=np.flatnonzero(z[:,0,1]<124)
  if len(yy)>1:
   d=len(yy)/2;mid=yy.mean()
   for y in yy:
    w=min(pad-4,round(max(0,1-((y-mid)/d)**2)*d*d/(94 if k<8 else 34)))
    if w:t[y,pad-w:pad]=z[y,4:4+w][::-1]
  z[:,:200]=cv.resize(t[:,:200+pad],(200,1280),interpolation=cv.INTER_AREA)
  if k==8:z=cv.flip(z,1)
 return z
