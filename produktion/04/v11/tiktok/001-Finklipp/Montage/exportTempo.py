from effects import fx
import ansats
from reflex import accents
from light import finish
from tempoFlow import single,placed,props
from typotempo import title,timeline,dest,N
import cv2 as cv,numpy as np
cv.setNumThreads(2)
def paint(q):
 j=timeline[q];im=finish(single(j),j)
 z,x,y=1,.5,.5
 for a,b,r,u,v in [(0,48,1.17,.60,.56),(60,101,1.04,.5,.5),(121,146,1.1,.5,.81),(193,227,1.14,.5,.74),(1174,1296,1.10,.5,.42),(1815,1874,1.10,.5,.44),(2027,2065,1.08,.5,.43),(2615,2689,1.08,.5,.44),(2922,2976,1.09,.5,.5),(3473,3501,2.50,.81,.634),(3811,3874,1.092,.52,.48)]:
  if a<=j<b:
   z,x,y=r,u,v
   if a in (0,1174,2615,3811):
    t=(j-a)/(b-a);z=1+(r-1)*t*t*(3-2*t)
 if 4077<=j<4191:z,x,y=ansats.lens(j)
 if 480<=j<520:
  u=min(1,(j-480)/24);z=1+.15*u*u*(3-2*u);x,y=.50,.56
 if 5324<=j<5483:
  u=min(1.,(q-dest(5324))/74);z=1+.079*u*u*(3-2*u);x,y=.5,.6
 h,w=im.shape[:2]
 if z!=1:
  sc=1080*z/w
  im=cv.warpAffine(im,np.float32([[sc,0,1080*(1-z)*x],[0,sc,1920*(1-z)*y]]),(1080,1920),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
 elif w!=1080:im=cv.resize(im,(1080,1920),interpolation=cv.INTER_CUBIC)
 props.cans(im,j,placed,(z,x,y))
 ansats.ink(im,j)
 return title(accents(fx(im,j),j),q)
