"""Lås ICA-kortets nedre hörn i springan och låt greppet följa med upp."""
import cv2 as cv,numpy as np
from math import sin,cos,radians
from spel import ease,gate,key
from functools import lru_cache

# En placering per tagning och källruta. Samma pose används i båda tryckpassen.
measured={}
def locate(z):
 b,g,r=cv.split(z.astype('int16'))
 mask=((r>101)&(r>g*1.78)&(g<107)&(b<108)).astype('uint8')
 cnt=cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)[0]
 (x,y),(w,h),a=cv.minAreaRect(max(cnt,key=cv.contourArea))
 if h>w:a-=90
 return x/2,y/2,(a+90)%180-90

@lru_cache(maxsize=1)
def field():
 y,x=np.indices((504,720),dtype='float32')
 y=y*.5+207;x=x*.5
 # Axel och armbåge ligger kvar. Sprid handledens förflyttning över underarmen.
 t=np.clip((x-92)/122,0.,1.);t*=t*(3-2*t)
 h=np.clip((y-217)/49,0.,1.);h*=h*(3-2*h)
 # Sväng vid handleden, underarmen följer med från armbågen.
 arm=np.clip((x-77)/147,0.,1.);arm=arm*arm*(3.-2*arm)
 wrist=np.clip((x-200)/32,0.,1.);wrist*=wrist*(3.-2*wrist)
 return x,y,arm*h,wrist
def pose(k,t,z):
 # Standardarm mot bröstet eller på väg ut mot karmen.
 x,y,a=locate(z)
 if k=='T29' and t<31:
  measured[k,t]=x,y,a
  return z
 p=1.;push=0.;release=0.
 if k=='T29':
  if 42<t<=71:
   # Uttag på "Okej". Tagningens väg från bröstet följs i omvänd ordning.
   release=ease(t,43,59)
   angle=24.6*release
  else:angle=a
  p=ease(t,31,38)
  push=1.65*gate(t,33,38,38.5,42)
 elif k=='T32':
  angle=key(t,46,0.,47,0.,48,2.1,49,4.7,50,6.45,51,8.,52,9.25,54,9.,56,9.)
  push=1.5*gate(t,48,51,52,55)
 elif k=='T33':
  angle=key(t,44,9.,45,12.4,46,17.1,47,21.3,48,25.4,49,26.4,53,26.4,58,24.6)
  angle+=key(t,64,0.,67,1.3,69,-.8,72,.25,74,0.,77,1.7,81,0.)
  push=2.1*gate(t,46,49,49,54)+2.5*gate(t,64,67,67,69)+1.9*gate(t,68,69,70,72)+2.7*gate(t,73,77,77,81)
 # Origo är kortets centrum, pivoten finns strax innanför rundningen nederst till höger.
 # Karmens framkant är x=(562-391)/0.82+125. Lägg hörnet drygt en millimeter in.
 u=radians(angle)
 corner=(562.-391)/.82+125+1.18+push
 cx=(1-p)*x+p*(corner-39*cos(u)+23*sin(u))
 cy=(1-p)*y+p*(328.-39*sin(u)-23*cos(u)-.51*push)
 aa=(1-p)*a+p*angle
 measured[k,t]=cx,cy,aa
 xx,yy,f,wrist=field()
 # Små råskillnader skadar inte träffen. Rigid hand, ärmslut och kort till samma fäste.
 v=radians(aa-a);c,s=cos(v),sin(v)
 tx,ty=xx-cx,yy-cy
 ux=x+tx*c+ty*s-xx;uy=y-tx*s+ty*c-yy
 # Handen vrids med kortet, ärmen rör sig i en grundare båge.
 dx=.65*(x-cx)+2.5*s
 dy=1.09*(y-cy)+45*s
 gx=xx+f*(dx+wrist*(ux-dx));gy=yy+f*(dy+wrist*(uy-dy))
 z[414:918]=cv.remap(z,2*gx,2*gy,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
 return z
