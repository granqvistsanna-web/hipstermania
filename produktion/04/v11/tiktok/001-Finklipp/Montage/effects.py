"""Små lokala reflexer. Ljuset kommer från föremålet, aldrig en helvit ruta."""
import numpy as np, cv2 as cv
def ease(t):
 t=max(0.,min(1.,t))
 return t*t*(3-2*t)
def glint(z,x,y,r,s,level):
 x,y=round(x),round(y)
 l=max(0,x-r);u=max(0,y-r)
 q=z[u:y+r,l:x+r]
 yy,xx=np.indices(q.shape[:2],dtype='float32')
 yy+=u-y;xx+=l-x
 glow=np.maximum(0,np.exp(-5*(xx*xx+yy*yy)/r**2)-.007)
 if s>0:
  xx,yy=xx+.15*yy,yy-.15*xx
  peak=np.clip(1-((np.abs(xx)/(s*.62))**.55+(np.abs(yy)/s)**.55),0,1)
  glow+=peak*6+np.exp(-(xx*xx+yy*yy)/(.018*s*s))*1.6
 q[:]=np.minimum(255,q+(255.-q)*(glow*level)[:,:,None]*np.float32([.49,.78,1.]))
def fx(im,j):
 if 1637<=j<=1644:
  glint(im,394,1328,245,0,.09*(1-abs(j-1640)/5)**2)
 if 500<=j<=512:
  u=ease((j-500)/4)*(1-ease((j-504)/8))
  glint(im,567,1194,340,86*u,.42*u)
  if j>503:
   t=ease((j-503)/3)*(1-ease((j-506)/5))
   glint(im,639,1089,85,41*t,.41*t)
 if j in range(445,451) or j in range(458,465):
  a=j<451
  glint(im,392 if a else 661,834 if a else 844,174,0,.2*(1-(j-(445 if a else 458))/7)**2)
 return im
