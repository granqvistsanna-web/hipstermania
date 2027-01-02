"""Låt en flaga lossna under klippet. Bara partiklar, ingen ny gest."""
from film import *
from math import sin,cos,exp
# Lossning, storlek, starthastighet längs x, fallfart, luftmotstånd, fas och glöd.
flakes=[(-.9,5.75,-1.92,36,2.4,.75,.7),(.15,2.87,.94,25,2.3,1.8,.42),
        (.87,3.54,-2.36,28,2.68,3.9,.05),(2.32,2.4,-.78,23,2.72,5.1,.08)]
def fall(s,v,tau):
 return 4+v*s-(v-3)*tau*(1-exp(-s/tau))
def fleck(p,k,x,y):
 for release,r,drift,terminal,tau,phase,glowing in flakes:
  s=k-2473-release
  if s<0 or s>=23:continue
  # Luftmotståndet bromsar mindre korn tidigare. Samma vind som i regnet.
  height=fall(s,terminal,tau)
  dy=terminal-(terminal-3)*exp(-s/tau)
  cx=x+drift*s-.068*height+min(1,s/3)*sin(phase+s*.72)*5.3
  cy=y+height
  if cy>H+17:continue
  x0,x1=max(0,int(cx)-16),min(W,int(cx)+17)
  y0,y1=max(0,int(cy)-18),min(H,int(cy)+20)
  if y0>=y1:continue
  X0=X[:,x0:x1]-cx;Y0=Y[y0:y1]-cy
  angle=phase+s*.57;c=cos(angle);t=sin(angle)
  rr=r*(.57+.32*(.5+.5*cos(phase+s*1.35)))
  alpha=np.zeros((y1-y0,x1-x0),'f')
  for timeoffset in [-.12,-.06,0,.06,.12]:
   xv=X0-drift*timeoffset;yv=Y0-dy*timeoffset
   u=xv*c+yv*t;d=yv*c-xv*t
   alpha+=np.float32(.2*ease((1.13-np.hypot((u+.13*d)/r,(d+.35*np.sin(u*.87))/rr))*(rr/.91)))
  light=glowing*exp(-s/3.3)
  col=(np.float32([174,183,195])+np.float32([-117,-56,57])*light)*(.9+.1*sin(phase+s*.74))
  alpha*=.94*(1-.46*ease((s-5)/13))
  target=p[y0:y1,x0:x1]
  target[:]=byte(target+(col-target)*alpha[:,:,None])
def scene(n,k,t):
 assert n in (11,12) and b.cameras[10]==b.cameras[11]
 p=a.fixed(12).copy()
 for e in (False,True):a.playface(p,n,k,e)
 if k<2499:
  x,y,z,side=next(q for q in v.control(n)[2] if q[3])
  assert abs(x-719)<2 and abs(y-1522)<2,(x,y)
  fleck(p,k,x,y)
 return v.weather(p,n,k,t)
if __name__=='__main__':render('prov/v06/10.mp4',2473,2939,scene,15)
