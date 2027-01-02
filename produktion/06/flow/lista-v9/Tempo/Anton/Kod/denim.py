"""Tvättsvart denim. Behåll vävens riktning, linjerna och färgfältens skuggor."""
import cv2 as cv
import numpy as np

def smooth(x,l,r):
 v=np.clip((x-l)/(r-l),0,1)
 return v*v*(3.-2.*v)

def cloth(rgb,alpha):
 # Arbeta i det blå källtyget före färgsättningen. Ljusa enskilda
 # fibrer följer samma färg som tyget men har högre luminans än sömmen.
 im=rgb[515:906]
 b,g,r=cv.split(im.astype('f'))
 luma=.18*b+.55*g+.27*r
 blue=smooth(b-r,2,14)*smooth(b-g,0,9)
 interior=cv.erode(alpha[515:906],np.ones((3,3),'uint8'))
 mask=blue*smooth(interior,.55,.98)
 # Ta bort prickarna ur underlaget för den kantbevarande filtreringen.
 # Lägg tillbaka en liten del av originalets lokala tryck i samma position.
 median=cv.medianBlur(luma,5)
 residual=luma-median
 trimmed=median+np.clip(residual,-18.,12.)
 base=cv.bilateralFilter(trimmed,11,13.,3.25)
 val=.84*base+.16*trimmed
 amount=mask*smooth(median,148.,103.)*smooth(median,28.,63.)
 # Intill kragen och fickan måste varken mörk skugga eller ljus söm
 # flyta in i denimen.
 near=mask*smooth(residual,24.,58.)*smooth(median,164.,108.)
 delta=(val-luma)*np.maximum(near,amount)
 out=rgb.copy()
 out[515:906]=np.uint8(np.clip(np.rint(im+delta[:,:,None]),0,255))
 return out

def seams(graded,rgb,alpha):
 # Filtrera längs sömmen, inte tvärs över den. Strukturens huvudriktning
 # följer axelsömmen även när Anton höjer axlarna.
 region=np.s_[515:906]
 v=graded[region].copy()
 b,g,r=cv.split(rgb[region].astype('f'))
 blue=smooth(b-r,3,14)*smooth(b-g,0,9)
 nearby=cv.dilate(blue,cv.getStructuringElement(cv.MORPH_ELLIPSE,(17,17)))
 mask=nearby*smooth(r-g,50,24)*smooth(alpha[region],.76,1.)
 gray=cv.cvtColor(v,cv.COLOR_BGR2GRAY)
 def gauss(u):return cv.GaussianBlur(u,(11,11),2.1)
 dx=cv.Sobel(gray,cv.CV_32F,1,0)
 dy=cv.Sobel(gray,cv.CV_32F,0,1)
 aa=gauss(dx*dx-dy*dy)
 ab=gauss(2*dx*dy)
 strength=cv.magnitude(aa,ab)
 direction=cv.phase(aa,ab)*.5
 tx=-np.sin(direction)
 ty=np.cos(direction)
 h,w=gray.shape
 y,x=np.mgrid[:h,:w].astype('f')
 line=v*.22
 for dist,amt in ((1.,.19),(2.,.13),(3.,.07)):
  for d in (-dist,dist):
   line+=amt*cv.remap(v,x+tx*d,y+ty*d,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
 coherence=strength/(gauss(dx*dx+dy*dy)+1.)
 weight=mask*smooth(coherence,.29,.8)*smooth(strength,1100,4200)
 v+=.9*weight[:,:,None]*(line-v)
 # Dämpa små reflexer i uppskalningens ljusa dubbelkant.
 v-=np.maximum(0,v-139)*(.63*mask[:,:,None])
 graded[region]=v
 return graded
