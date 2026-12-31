"""På tre. Skilda upptakter i rörelse och ljus. Alla tider gäller källrutorna i klockan."""
from math import cos,sin,pi
from functools import lru_cache
import cv2 as cv,numpy as np
from spel import key,ease,gate
from typotempo import dest
from effects import glint
from reflex import pool,fleck
def phase(j):return dest(j)-dest(4117)
def source(j,k):
 # Stöveln lämnar golvet på "ett". Gympaskon lämnar golvet först inför "två".
 n=phase(j)
 if k=='T35':
  return round(np.interp(n,[0,11,15,24,32,70],[5,16,20,34,47,85]))
 return round(np.interp(n,[0,18,31,34,43,51,70],[0,0,13,16,32,47,66]))
def body(j,k):
 n=phase(j)
 # Vila på det verkliga stödbenet. Publik och golv ligger helt stilla.
 if k=='T35':
  s=.85;px,py=265,1247;ax,ay=210,1012
  angle=key(n,0,0,8,1.9,17,-.65,28,-1.7,35,-1.05,48,-.41,52,1.32,58,.28,66,.15)
 else:
  s=.885;px,py=257,1217;ax,ay=418,981
  angle=key(n,0,0,11,.62,29,1.25,34,2.1,43,-2.16,49,-2.9,53,.13,57,-.8,65,-.2)
 if k=='T35' and 4131<=j<4149:
  s=3.10;ax=169;ay=1029
  # Skon går igenom bilden i sin egen bana.
  angle=0.
 return s,ax-s*px*.5,ay-s*py*.5,float(angle),px,py
def transform(j,k):
 _,_,_,a,px,py=body(j,k)
 return cv.getRotationMatrix2D((px,py),-a,1)
def position(j,k,x,y,ang):
 *_,a,px,py=body(j,k)
 tx,ty=transform(j,k) @ np.array([x*2,y*2,1.])
 return tx*.5,ty*.5,ang+a
def rotate(img,j,k):
 return cv.warpAffine(img,transform(j,k),img.shape[1::-1],flags=cv.INTER_LINEAR,borderValue=(0,0,0,255))
def lens(j):
 if j<4117:
  t=key(j,4077,0.,4082,.04,4090,.78,4101,.96,4116,1.)
  return 1+.43*t,.29,.489
 if j<4131:
  u=ease(j,4117,4131)
  return 1.058+.071*u,.51,.525
 if j<4149:
  u=ease(j,4131,4147)
  return 1.017+.082*u,.57,.60
 n=phase(j)
 # Öka spänningen med en kort, accelererande inåkning. Låt vakten bryta den på "nej".
 r=key(n,31,1.072,38,1.093,51,1.218,54,1.07,58,1.083,63,1.08)
 return r,.515,.526
@lru_cache(maxsize=3)
def lightfield(shoe):
 Y,X=np.mgrid[0:1280,0:720].astype('float32')
 center=405 if not shoe else 508
 top=414 if not shoe else 678
 def beam(pos,y,slant,l,w):
  return np.exp(-((X-pos+(Y-y)*slant)/(l+np.maximum(Y-516,0)*w))**2-((Y-y)/(632 if not shoe else 519))**2)
 gold=beam(274 if not shoe else 432,top,.32,84 if not shoe else 138,.108)
 side=beam(460 if not shoe else 589,top,.30,87,.09)
 edge=np.exp(-((X-center)/387)**2-((Y-top)/508)**2)
 return np.float32((.39+.32*edge)[:,:,None]),gold[:,:,None]*np.float32([11,38,76]),side[:,:,None]*np.float32([48,31,11])
def floor(im,x,y,w,h,opacity):
 x,y=round(x),round(y)
 l=max(0,x-w);t=max(0,y-h);r=min(720,x+w);b=min(1280,y+h)
 if r<=l or b<=t:return
 yy,xx=np.mgrid[t:b,l:r].astype('float32')
 ellipse=np.clip(1.-((xx-x)/w)**2-((yy-y)/h)**2,0.,1.)
 area=im[t:b,l:r]
 area[:]=area*(1.-opacity*ellipse**2)[:,:,None]
def backdrop(im,j):
 if j<4077 or j>=4191:return
 shoe=4131<=j<4149
 n=phase(j)
 stage=gate(j,4078,4090,4173,4179)
 dark,warm,blue=lightfield(shoe)
 strength=.88*stage
 accent=stage*(.76+.22*gate(j,4082,4088,4091,4099)+.18*gate(n,7,12,16,28)+.27*gate(n,32,44,47,53))
 im[:]=np.clip(im*(1+strength*(dark-1))+(warm+blue)*accent,0,255)
 if j<4117:return
 if shoe:
  floor(im,205,1028,205,28,.76)
  floor(im,472,1028,174,26,.76*(1-ease(n,15,22)))
  return
 for k in ('T35','T36'):
  s,dx,dy,a,px,py=body(j,k)
  x=dx+s*.5*px;y=dy+s*.5*py
  floor(im,x+23,y+2,130,16,.68)
  floor(im,x,y-1,51,7,.89)
  rise=ease(source(j,k),12,33)
  floor(im,x+63+48*rise,y+2,45+round(rise*24),8,.79*(1-rise*.89))
def swish(im,pos,theta,d,length,width,amount):
 # Två papperskurvor som följer fotens riktning.
 if amount<=.025:return
 def p(x,y):return pos[0]+x*cos(theta)-y*sin(theta),pos[1]+x*sin(theta)+y*cos(theta)
 lo=[];hi=[]
 for u in np.linspace(0,1,18):
  w=width*(.07+.93*sin(pi*u)**1.17)
  v=d*u*(1-u)
  lo.append(p(u*length,v-w));hi.append(p(u*length,v+w))
 a=np.int32(lo+hi[::-1]);l,t,w,h=cv.boundingRect(a)
 l=max(l-2,0);t=max(t-2,0);w+=5;h+=5
 r=im[t:t+h,l:l+w]
 if not r.size:return
 tmp=r.copy()
 cv.fillPoly(tmp,[a-[l,t]],(136,201,253),cv.LINE_AA)
 cv.addWeighted(r,1-amount,tmp,amount,0,r)
def ink(im,j):
 if j<4077 or j>=4191:return
 n=phase(j)
 if j<4117:
  # Snabb reflex över Emmas bågar när hon antar utmaningen.
  flash=gate(j,4086,4090,4091,4096)
  if flash>.01:
   z,u,v=lens(j)
   X=(.306*z+u*(1-z))*1080;Y=(.507*z+v*(1-z))*1920
   glint(im,X,Y,125,32*flash,.34*flash)
 elif j<4131:
  pool(im,548,1028,477,728,.058*gate(n,3,8,9,16))
 elif j<4149:
  k=gate(n,17,22,25,30)
  t=ease(n,17,30)
  swish(im,(659+140*t,1552-298*t),-1.09,-66,104+100*k,4,.93*k)
  swish(im,(704+119*t,1567-326*t),-1.03,-43,75+65*k,2.8,.63*k)
  pool(im,740,1322-300*t,333,406,.085*k)
  for i in range(7):
   v=n-17-i%3
   if v>=0:fleck(im,645+(i*6-15)*v,1525-v*(10+i*3)+v*v,3+i%3,.64*gate(v,-1,1,2,9))
 elif j>=4152:
  k=gate(n,36,41,43,49)
  t=ease(n,34,49)
  swish(im,(757+107*t,1479-195*t),-.99,-26,45+55*k,2.5,k*.88)
  swish(im,(779+113*t,1484-191*t),-.91,-11,28+37*k,1.8,k*.74)
  pool(im,832,1198,217,279,.08*k)
