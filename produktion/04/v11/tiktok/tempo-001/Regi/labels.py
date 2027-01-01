"""Tryck från slots.png i slutupplösning. Lock, grepp och botten hör till tagningen."""
import json,math
from functools import lru_cache
import numpy as np
import cv2 as cv
from props import sprite

# Sigillets mitt i 720p, diameter och lutning per källruta. Vid korsning ritas främsta burken sist.
with open('slots-tracks.json') as f:tracks=json.load(f)
fixed={}
for names,xywa in [
 ('T12 T16 T20 T24 T25 Emma-vila',(323,545,95,0)),
 ('Ingrid-tal Ingrid-lyssna Ingrid-vila T01 T02 T03',(401,651,99,0)),
 ('T14 T15',(420,651,99,0)),
 ('T17 T22',(296,779,90,0)),('T19',(472,791,84,0))]:
 for key in names.split():fixed[key]=[xywa]
fixed['T35']=[(304,398,63,0),(429,398,63,0)]

@lru_cache(maxsize=2)
def print_art(tight):
 # Bevara tunna staplar och guldlinjer vid nedskalning.
 art=cv.resize(sprite('slots')[:,:,:3],(440,960),interpolation=cv.INTER_AREA)
 if tight:
  # Undvik lösa bokstavsfragment i smala glipor vid knogarna.
  art[447:501,106:334]=art[501:555,106:334]
 return art

def redraw(im,layers,zoom,cx,cy):
 for k,t,s,dx,dy in layers:
  cans=tracks[k][t] if k in tracks else fixed.get(k,())
  sc=.75*zoom*s
  for x,y,w,a in cans:
   X=1.5*zoom*dx+1080*(1-zoom)*cx+x*sc
   Y=1.5*zoom*dy+1920*(1-zoom)*cy+y*sc
   label(im,k,t,X,Y,w*sc,a,x,y)

def label(im,k,t,x,y,w,a,sx,sy):
 w=float(w)
 if w<16:return
 l=max(0,int(x-1.6*w));r=min(im.shape[1],int(x+1.6*w))
 u=max(0,int(y-.8*w));b=min(im.shape[0],int(y+1.64*w))
 if l>=r or u>=b:return
 region=im[u:b,l:r]
 yy,xx=np.indices((b-u,r-l),dtype='float32')
 yy+=u-y;xx+=l-x
 c=math.cos(math.radians(a))/w;s=math.sin(math.radians(a))/w
 X=xx*c+yy*s;Y=yy*c-xx*s
 # Samma radie som burken. Låt det övre bandet följa locket.
 depth=.94 if k in ('T07','T06','T39','T35') else 1.
 V=Y/depth
 m=np.minimum(.491-abs(X),np.minimum(V+.218+.13*X*X,1.36-V-.14*X*X))
 if k=='T06':
  # Blixtlåset har en fast båge i källan även när burkarna höjs.
  edge=609-.00125*(sx+X*88-339)**2
  m=np.minimum(m,(edge-sy)/88-Y)
 if k=='T39' and (t<59 or sx<520):m=np.minimum(m,(.87-V)*.09)
 if k=='T25':m=np.minimum(m,(.96-V)*.045)
 # Skydda fingrar, kläder och väskkanten även vid två samtidiga grepp.
 B,G,R=cv.split(region.astype('int16'))
 finger=(R>104)&(R-G>35)&(G>55)&(G>R*.395)&(B>G-46)&(B<R-37)
 finger&=(B>58)|(G>82)
 finger=cv.morphologyEx(finger.astype('uint8'),cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(9,9)))
 finger=cv.dilate(finger,np.ones((3,3),'uint8'))
 cloth=((R>G*1.72)&(G<52)&(V>.53))|((B>G+16)&(V>.55))
 # Sigillet är också rött. Ta bara med sammanhängande fingrar över texten.
 n,ids,stats,_=cv.connectedComponentsWithStats(finger)
 keep=stats[:,cv.CC_STAT_AREA]>.055*w*w
 keep[0]=False
 finger=keep[ids].astype('uint8')
 if k!='T25':finger[(V<.22)&(abs(X)<.31)]=0
 if k not in ('T09','T25','T39','T18'):finger[V<.29]=0
 # Bevara huden ända fram till greppet och mjuka upp trappstegen.
 soft=cv.GaussianBlur(finger.astype('float32'),(0,0),max(1.3,w*.015))
 finger=np.clip((soft-.27)*2.6,0,1)
 if k in ('T06','T07'):cloth|=(G<36)&(R<66)
 if k=='T25':
  sleeve=((R>G*1.55)&(G<49)&(B>G+4)).astype('uint8')
  sleeve=cv.morphologyEx(sleeve,cv.MORPH_CLOSE,np.ones((4,4),'uint8'))
  _,idx,areas,_=cv.connectedComponentsWithStats(sleeve)
  cloth|=(idx>0)&(areas[idx,4]>.18*w*w)&((abs(X)>.21)|(V>.19))
  if not 44<=t<=62:finger[V<.24]=0
 if k=='T39' and 58<=t<=78 and sx>520:
  # Under bytet syns ett extra mörkrött märke under texten i råfilmen.
  cloth[:]=False
  finger[(V>.45)&(V<.79)&(abs(X)<.21)&(B<70)]=0
  m=np.minimum(.491-abs(X),np.minimum(V+.26+.13*X*X,1.31-V-.165*X*X))
  m=np.minimum(m,(1.32-V)*.15)
 front=cv.GaussianBlur(np.maximum(cloth,finger),(5,5),.85)
 alpha=np.clip(m*w*.68,0,1)*(1-front)
 # Öka läsbarheten hos logotypen ovanför den översta knogen.
 tight=k not in ('T07','T19','T35')
 label=cv.remap(print_art(tight),220+X*376,254+V*370,cv.INTER_CUBIC)
 region[:]=np.clip(region+(label.astype('float32')-region)*alpha[:,:,None],0,255)
