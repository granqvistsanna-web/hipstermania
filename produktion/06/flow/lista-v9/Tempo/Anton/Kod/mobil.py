"""Två sms på samma låsskärm i närbild och på bordet."""
from functools import lru_cache
import cv2 as cv
import numpy as np
from edit import yuv,planes
from timing import ids,START,ANDRA,SLUT

def ease(a):
 q=np.clip(a,0.,1.)
 return q*q*(3.-2.*q)

@lru_cache(None)
def paper():
 # Samma ljus och korn som scen.py och film.py använder på bordet.
 y,x=np.ogrid[:1920,:1080]
 v=1.-.245*np.minimum(1,((x-535)/782)**2+((y-851)/1164)**2)**1.85
 grain=np.random.default_rng(16).normal(0,2.4,(1920,1080)).astype('f')
 return np.repeat(v.astype('f')[...,None],3,axis=2),cv.merge([grain+2,grain,grain+1])

def finish(pic):
 v,noise=paper()
 return cv.addWeighted(cv.multiply(pic,v,dtype=cv.CV_32F),1.,noise,1.,0,dtype=cv.CV_8U)

@lru_cache(None)
def close(key):
 # Samma glasskugga och dämpning av prickarna som i Finjustering.
 img=finish(cv.imread('phone-'+key+'.png'))
 clean=finish(cv.imread('phone-clean.png'))
 y,x=np.ogrid[:1920,:1080]
 c,s=np.cos(np.deg2rad(5.3)),np.sin(np.deg2rad(5.3))
 u,v=(x-532)*c+(y-962)*s,(y-962)*c-(x-532)*s
 glass=ease((392-abs(u))/4)*ease((697-abs(v))/5)
 shade=.42*ease((v-110)/165)+.18*ease((-v-210)/120)
 ink=np.max(cv.absdiff(clean,img),axis=2)
 shade*=1-ease((ink.astype('f')-9)/45)
 return np.uint8(np.rint(img*(1-(shade*glass)[:,:,None])))

@lru_cache(4)
def dissolve(phase):
 first=close('first')
 both=close('text')
 return yuv(cv.addWeighted(first,1-phase/3,both,phase/3,0))

def messages():
 for i in range(START,SLUT):
  yield dissolve(min(3,max(0,i-ANDRA+1)))

@lru_cache(None)
def screen(key):
 pic=cv.imread('cell0'+key+'.png')
 y,x=np.ogrid[-69:69,-127:127]
 c,s=np.cos(np.deg2rad(58)),np.sin(np.deg2rad(58))
 u,v=x*c+y*s/.42,-x*s+y*c/.42
 patch=pic[1367:1505,251:505]
 glint=np.exp(-((u+36)/39)**2-((v+57)/65)**2)
 glint*=np.clip((49-np.abs(u))/2,0,1)*np.clip((85-np.abs(v))/4,0,1)
 a=np.float32(glint*(.051 if key.endswith('lit') else .125))
 patch[:]=cv.blendLinear(patch,np.full_like(patch,[153,193,248]),1.-a,a)
 return patch

@lru_cache(12)
def table(both,dx,dy,mix):
 # Exakt perspektiv från publik.cjs. Bara notisens yta går över källbilden.
 pic=screen('bothlit' if both else 'lit')
 if mix<1:pic=cv.addWeighted(screen('dark'),1-mix,pic,mix,0)
 y,x=np.ogrid[-69:69,-127:127]
 c,s=np.cos(np.deg2rad(58)),np.sin(np.deg2rad(58))
 u,v=x*c+y*s/.42,-x*s+y*c/.42
 if both:
  hot=np.exp(-((x+378-456)/368)**2-((y+1436-1570)/288)**2)
  pic=cv.addWeighted(pic,1,np.float32(hot[:,:,None]*[0,3,7]),1,0,dtype=cv.CV_8U)
 # Håll ramen, bordets skugga och statusfältet utanför. En pixel mjuk kant.
 alpha=ease((47.-abs(u))/2)*ease((v+32)/3)*ease(((58 if both else 19)-v)/3)
 block=np.s_[1367+dy:1505+dy,251+dx:505+dx]
 vmap,noise=paper()
 patch=cv.addWeighted(cv.multiply(pic,vmap[block],dtype=cv.CV_32F),1.,noise[block],1.,0,dtype=cv.CV_8U)
 rgb=np.zeros((1920,1080,3),'uint8');rgb[block]=patch
 matte=np.zeros((1920,1080),'f');matte[block]=alpha
 if both:
  rgb=cv.resize(rgb[42:1674,83:1001],(1080,1920),interpolation=cv.INTER_CUBIC)
  matte=cv.resize(matte[42:1674,83:1001],(1080,1920),interpolation=cv.INTER_LINEAR)
 left,top=(198,1578) if both else (246,1370)
 part=np.s_[top:top+132,left:left+308]
 layers=[]
 for j,img in enumerate(planes(yuv(rgb))):
  k=2 if j else 1
  reg=np.s_[top//k:(top+132)//k,left//k:(left+308)//k]
  mask=cv.resize(matte[part],(308//k,132//k),interpolation=cv.INTER_AREA)
  layers.append((reg,mask,img[reg].copy()))
 return layers

def projected(i):
 if 3031<=i<3044:
  # Samma två pulser och samma upptoning som i film.vibrate.
  t=(int(ids[i])-312)/24-121.32
  dx=[0,-3,3,-2,2,-1,0,0,2,-2,2,-1,1,0,0,0][round(t*24)]
  layers=table(False,dx,round(dx*.4),float(ease(t/.12)))
 elif 3161<=i<3231:
  layers=table(True,0,0,1.)
 else:return None
 return layers

def surface(i,frame):
 layers=projected(i)
 if layers is None:return frame
 for channel,(reg,mask,img) in zip(planes(frame),layers):
  a=channel[reg]
  a[:]=np.uint8(np.rint(a*(1-mask)+img*mask))
 return frame
