"""Två fingrar framför tuben, i samma lokala koordinater i båda tryckpassen."""
from math import cos,sin,radians
import cv2 as cv,numpy as np
def grip(img,x,y,s,a=0):
 # Smal papperskant. Greppet fortsätter in i handflatan från kroppstagningen.
 X,Y=np.float32([x,y])
 angle=radians(a);cs,sn=cos(angle),sin(angle)
 l=max(0,int(X-33*s));t=max(0,int(Y-33*s));r=min(img.shape[1],int(X+33*s));b=min(img.shape[0],int(Y+33*s))
 if l>=r or t>=b:return
 yy,xx=np.mgrid[t:b,l:r].astype('float32');xx=(xx-X)/s;yy=(yy-Y)/s
 u=xx*cs+yy*sn;v=-xx*sn+yy*cs
 roi=img[t:b,l:r]
 def smooth(z):
  z=np.clip(z,0,1)
  return z*z*(3-2*z)
 def coat(mask,color):
  h=roi[:,:,:3]
  h[:]=np.clip(h+(color-h.astype('float32'))*mask[:,:,None],0,255)
  if roi.shape[2]>3:roi[:,:,3]=np.maximum(roi[:,:,3],mask*255)
 def finger(ax,ay,bx,by,h0,h1,thumb):
  dx,dy=bx-ax,by-ay
  along=np.clip(((u-ax)*dx+(v-ay)*dy)/(dx**2+dy**2),0,1)
  du=u-ax-dx*along;dv=v-ay-dy*along
  d=np.sqrt(du**2+dv**2)-h0-(h1-h0)*along
  drop=np.sqrt((du+.37)**2+(dv-.54)**2)-h0-(h1-h0)*along
  zone=np.clip((11.3-abs(u))/.9,0,1)*np.clip((23.1-v)/1.1,0,1)
  shade=(1-smooth(drop/1.76))*zone
  limb=1-smooth((v-24.65)/4.3 if thumb else (u-10.25)/6.7)
  roi[:,:,:3]=roi[:,:,:3]*(1-.30*shade[:,:,None])
  aa=.83/s+.12
  tone=np.array([104,135,212]if s>=3 else [117,149,225],np.float32)
  shade=2.3*np.sin(u*.75+v)+1.4*np.sin(v*1.63+du)
  tone=tone+(shade-3.1*du-1.6*dv+3.1*along)[:,:,None]
  grain=np.mod((189.19*xx+117.3*yy)**2,7)-3
  tone+=grain[:,:,None]*.7
  outline=1-smooth((v-23.6)/1.2 if thumb else (u-10.0)/2.8)
  coat((1-smooth(.5+(d-.31)/(2*aa)))*outline,np.float32([55,65,136]))
  coat((1-smooth(.5+(d+.11)/(2*aa)))*limb,tone)
 finger(-8.27,13.4,-8.12,26.,3.55,4.52,True)
 finger(8.43,8.42,16.12,14.4,2.57,3.45,False)
