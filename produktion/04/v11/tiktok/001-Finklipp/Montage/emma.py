"""Lokal teckning i riggens koordinater. Allt följer huvudets enda vridning."""
import numpy as np, cv2 as cv
from math import cos,sin,pi
from functools import lru_cache
import spel
S=4
U,V=63,33
A=cv.LINE_AA
def pt(x,y):return round((x+U)*S),round((y+V)*S)
def points(x,y):return np.rint(np.column_stack((x+U,y+V))*S).astype('int32')
def stroke(z,pts,col,w):
 cv.polylines(z,[np.int32([pt(x,y) for x,y in pts])],False,col,round(S*w),A)
def oval(z,x,y,rx,ry,col):
 cv.ellipse(z,pt(x,y), (max(1,round(rx*S)),max(1,round(ry*S))),0,0,360,col,-1,A)
def over(z,patch,mask):
 m=cv.merge([mask]*3)
 cv.add(cv.multiply(z[:,:,:3].copy(),255-m,scale=1/255),cv.multiply(patch,m,scale=1/255),z[:,:,:3])
@lru_cache(maxsize=1)
def frame():
 # Två rundade ringar i brunsköldpadd, fästena ligger bakom glasen.
 Y,X=np.indices((98*S,126*S),dtype='float32')
 X=X/S-U;Y=Y/S-V
 radius=np.hypot(abs(X)-26,Y)
 th=np.arctan2(Y,abs(X)-26)+.78*(X<0)
 paint=.29*np.sin(th*19+1.45*np.sin(th*13+1.6)+.41*radius)+.21*np.sin(th*32+radius*.53)+.30*np.sin(th*7)+.13*np.sin(th*43+radius*.81)
 noise=np.random.default_rng(413).normal(size=X.shape).astype('float32')
 amber=np.clip(.44+paint+.22*noise,0,1)
 patch=np.float32([14,26,63])+amber[:,:,None]*np.float32([12,34,58])+noise[:,:,None]*4
 patch+=np.maximum(0,(np.abs(X)-52)/7)[:,:,None]*np.float32([3,14,24])
 mask=(np.clip(.5+S*(2.32-abs(radius-25.7)),0.,1.)*255).astype('uint8')
 for side in (-1,1):
  cv.rectangle(mask,pt(50*side,-4),pt(57*side,2.4),255,-1,A)
  cv.rectangle(mask,pt(1*side,-2.8),pt(4.5*side,1.4),255,-1,A)
 return np.clip(patch,0,255).astype('uint8'),mask
def lips(z,side,h,w,te,to,smile,joy):
 # Samma tider och fonem. Mungiporna kan le även på öppna vokaler.
 s=float(np.clip(smile/8,-.72,1.))
 x0=side*3.;y0=40+.31*min(h,6)-.48*s
 open_=spel.ease(h,0,2.8)
 soft=max(0.,s);wide=1.53*soft+joy*2.7
 w=max(5.1,w+1.35)+wide
 h=max(0,h*.93)
 a=np.linspace(-1,1,39);arc=np.maximum(0,1-a*a);x=x0+w*a
 lift=(.85+1.93*s+1.74*joy)
 base=y0-lift*a*a-.64*a*s
 top=base-h*.83*arc**.74
 bottom=base+h*1.05*arc**.77
 def band(lo,hi,col):
  p=np.vstack([points(x,lo),points(x[::-1],hi[::-1])])
  cv.fillPoly(z,[p],(*col,255),A)
 upper=top-(1.26+.54*open_+(1-.79*joy)*.95*np.sin(abs(a)*pi*1.8))*(arc**.62)
 lower=bottom+2.07*arc**.62
 band(upper,lower,(56,9,147))
 if h>.26:
  band(top,bottom,(35,21,53))
  amt=te*.52
  if amt>.05:
   band(top+.08,top+np.minimum(2.36,(bottom-top)*amt)*np.maximum(0,1-(a/.93)**8),(191,230,254))
  if to>.1:
   tongue=np.maximum(0,1-(a/.71)**2)
   band(bottom-(bottom-top)*to*.60*tongue,bottom,(101,67,194))
 elif s>.35:
  cv.polylines(z,[points(x,base)],False,(46,14,92,255),round(S*.94),A)
 if joy<.15:
  stroke(z,[(x0-w*.23,y0+h*1.05+1.1),(x0,y0+h*1.05+1.36),(x0+w*.17,y0+h*1.05+1.04)],(111,90,221,255),.58)
def draw(img,row,lip,x,y,scale,ang,side,j):
 look,down,blink,smile,brow,squint=spel.emma(j,*row[9:13])
 who,mouth=lip
 h,w,te,to=mouth if who=='E' and mouth else [0,6,0,0]
 joy=spel.gate(j,478,501,509,523)
 smile=max(smile,joy*9.5) if joy>0 else smile
 if 480<=j<520:h=te=to=0;w=6
 if j in range(522,539):smile=max(smile,5*(1-spel.ease(j,522,535)))
 blink=min(1.,max(0.,blink));down=np.clip(down,-.82,2.1)
 z=np.zeros((98*S,126*S,4),'uint8')
 ink=(33,17,40,255);browcol=(41,26,81,255)
 for d in (-1,1):
  u=26*d
  lift=(3.9 if d==-1 else 1.4)*brow+joy*2.7
  a=np.linspace(-1,1,16);v=-16.6+2.6*a*a-d*.72*a-lift
  cv.polylines(z,[points(u+10*a,v)],False,browcol,round(2.05*S),A)
  dy=1.7*down+blink*3.35+1.54*squint
  tilt=d*.46*(1-.5*blink)+.62*squint
  ey=(1-blink)*(1-.28*squint)
  if ey>.08:
   px=u+8.8*np.clip(look,-1,1)
   y0=.75+dy+(px-u)*tilt/22
   oval(z,px,y0+2.62*ey+.35*down,2.42,3.55*ey,ink)
  a=np.linspace(-1,1,35)
  gr=joy*blink
  eyeline=.71+dy+tilt*a+blink*(1-a*a)*(1.55-6.1*joy)
  cv.polylines(z,[points(u+(23.6-10.2*gr)*a,eyeline)],False,ink,round((2.32+.34*gr)*S),A)
  for du,dv,r in [(-8,26,.84),(-3,28,1.),(1,25,1.23),(5,30,.97),(9.5,26.8,1.03)]:
   oval(z,u+d*du*.92-d*6,dv+3.1-joy*.9,r,r*1.09,(67,84,162,255))
 # Näsans vinkel ligger på kinden i mellanrummet under bryggan.
 stroke(z,[(.7*side,15.2),(6.6*side,24.8),(.9*side,27.7)],(52,57,146,255),2.18)
 lips(z,side,h,w,te,to,smile,joy)
 patch,mask=frame()
 ma=cv.merge([mask]*3)
 z[:,:,:3]=cv.add(cv.multiply(z[:,:,:3],255-ma,scale=1/255),cv.multiply(patch,ma,scale=1/255))
 z[:,:,3]=np.maximum(z[:,:,3],mask)
 # Ljus från telefonen går längs underkanten. Några få sneda reflexer.
 for t,sign in [(205,1),(497,1),(1273,-1),(1551,1),(1585,-1),(3456,1),(4820,1),(5288,-1),(5377,1)]:
  if t<=j<=t+10:
   v=spel.gate(j,t,t+3,t+5,t+10)
   aa=np.linspace(205.,231.,11)+44*(j-t)/10
   u=26*sign
   p=points(u+25.7*np.cos(aa*pi/180),25.7*np.sin(aa*pi/180))
   hi=z.copy();cv.polylines(hi,[p],False,(118,185,235,255),round(1.46*S),A)
   cv.addWeighted(z,1-v*.78,hi,v*.78,0,z)
 if 1510<=j<1627:
  v=spel.gate(j,1511,1538,1617,1627)*.53
  hi=z.copy()
  for d in [-1,1]:
   p=np.arange(52,104)*pi/180
   cv.polylines(hi,[points(26*d+25.65*np.cos(p),25.65*np.sin(p))],False,(252,198,181,255),round(1.18*S),A)
  cv.addWeighted(z,1-v,hi,v,0,z)
 # Premultiplicering och måttlig förfiltrering före storleksbyte.
 b,g,r,a=cv.split(z)
 z=cv.merge([cv.multiply(q,a,scale=1/255)for q in (b,g,r)]+[a])
 if scale<3.2:z=cv.GaussianBlur(z,(7,7),max(.39,.36*S/scale))
 st=scale/S
 M=cv.getRotationMatrix2D((U*S,V*S),-ang,st)
 M[:,2]+=[x-U*S,y-V*S]
 corners=cv.transform(np.float32([[[0,0],[0,98*S],[126*S,0],[126*S,98*S]]]),M)[0]
 l,t=np.maximum(0,np.floor(corners.min(0)).astype(int)-1)
 r,b=np.minimum(img.shape[1::-1],np.ceil(corners.max(0)).astype(int)+1)
 if r<=l or b<=t:return
 M[:,2]-=[l,t]
 lay=cv.warpAffine(z,M,(r-l,b-t),flags=cv.INTER_CUBIC)
 roi=img[t:b,l:r];b,g,r1,a=cv.split(lay)
 cv.multiply(roi,cv.merge([255-a]*3),roi,scale=1/255)
 cv.add(roi,cv.merge([b,g,r1]),roi)
