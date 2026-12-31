"""Pappersytan sitter på Emmas page, i huvudets lokala koordinater."""
import cv2 as cv
import numpy as np
from functools import lru_cache

@lru_cache(maxsize=1)
def paper():
 v=cv.VideoCapture('../../../../../002-TikTok-Dela-kort.mp4')
 v.set(cv.CAP_PROP_POS_FRAMES,143)
 ok,z=v.read();v.release()
 assert ok and z.shape[:2]==(1920,1080)
 # En bit ostörd pappersstruktur till vänster om Emmas glasögon i 002.
 a=cv.cvtColor(z[804:988,18:242],cv.COLOR_BGR2GRAY).astype(np.float32)
 grain=a-cv.GaussianBlur(a,(31,31),7)
 grain=np.clip(grain,-12,56)
 # Gör en sammanhängande yta med överlappande pappersbitar.
 rng=np.random.default_rng(42)
 p=np.zeros((600,820),'float32');q=p.copy()
 y,x=np.indices(grain.shape,dtype='float32')
 feather=np.minimum(np.minimum(x,223-x),np.minimum(y,183-y)).clip(0,25)/25
 for j in range(0,415,135):
  for i in range(0,595,161):
   r=np.s_[j:j+184,i:i+224]
   p[r]+=cv.flip(grain,int(rng.integers(-1,2)))*feather
   q[r]+=feather
 return (p/np.maximum(q,.01))[32:552,32:674]

def finish_hair(c,k,source,t=0):
 if k not in ('T05','T06','T07','T09','T12','T13','T16','T20','T24','T25','T34','T35','T39','T42','T44','T45') and not k.startswith('Emma-'):return
 pair=k in ('T09','T39','T45')
 small=k in ('T34','T35','T42','T44')
 # Masken stoppas vid halsen. Egen kantlinje och lugg får ligga kvar.
 crop=c[:255 if pair else 324 if k=='T34' else 288 if small else 452,:650]
 # Använd råbilden före färgljuset. Det röda axelpartiet får aldrig bli hår.
 b,g,r=cv.split(source[:crop.shape[0],:650,:3].astype('int16'))
 deep=k in ('T34','T35')
 mask=(r>g+14)&(r<(126 if deep else 109))&(g<61)&(b<86)&(r-g<(91 if deep else 67))
 filled=cv.morphologyEx(mask.astype('uint8'),cv.MORPH_CLOSE,np.ones((7,7),np.uint8))
 filled=cv.morphologyEx(filled,cv.MORPH_OPEN,np.ones((5,5),np.uint8))
 if k=='T34':
  # Projektionslinjen följer sidsvepet ned till hårspetsen vid väskans rem.
  # Mät i huvudets egna koordinater så att varken röda tröjan eller remmen färgas.
  from hair import tracks
  px,py,angle=tracks[k][t]
  d=np.radians(angle)
  yy,xx=np.ogrid[:len(filled),:filled.shape[1]]
  v=-(xx-2*px)*np.sin(d)+(yy-2*py)*np.cos(d)
  u=(xx-2*px)*np.cos(d)+(yy-2*py)*np.sin(d)
  filled[v>103.45-.022*u]=0
 n,l,st,_=cv.connectedComponentsWithStats(filled)
 if n<2:return
 idx=1+int(st[1:,4].argmax());x,y,w,h,area=st[idx]
 if area<5500:return
 m=(l[y:y+h,x:x+w]==idx).astype('uint8')
 # Undvik enstaka ljusa korn och skiftningar utefter konturen.
 m=cv.GaussianBlur(cv.erode(m,np.ones((3,3),'uint8'),borderType=cv.BORDER_CONSTANT,borderValue=0).astype('float32'),(5,5),.85)
 patch=crop[y:y+h,x:x+w]
 # Samma kornstorlek i förhållande till huvudet. Dämpa strukturen i luggen.
 scale=.56 if pair else .70 if small else 1.
 tex=paper()
 M=np.float32([[scale,0,w*.5-321*scale],[0,scale,-26*scale]])
 from hair import tracks,centre,motion
 if k in tracks and k!='T05':
  xx,yy,rot=tracks[k][t]
  if motion(k,t):xx,yy,rot,_=centre(k,t,xx,yy,rot,1.)
  px,py,angle0=tracks[k][0]
  # Fäst strukturen vid tinningen i stället för vid den rörliga maskkanten.
  origin=(374.,258.)
  M=cv.getRotationMatrix2D(origin,-(rot-angle0),scale)
  M[:,2]+=[2*xx-x-origin[0],2*yy-y-origin[1]]
 grain=cv.warpAffine(tex,M,(w,h),borderMode=cv.BORDER_REFLECT)
 fx=np.arange(w,dtype='float32')/w
 grain*=np.clip(1.05-(fx-.36)*2,.36,1.05)
 tone=np.float32([33,19,64])+grain[:,:,None]*.97
 ink=np.clip(patch-np.float32([34,19,67]),-21,24)*.09
 patch+=m[:,:,None]*(tone+ink-patch)

@lru_cache(maxsize=1)
def blond():
 # Korn från Ingrids knut i Balkongen, mappat längs samma huvud som ögonankaret.
 cap=cv.VideoCapture('../../../../../002-TikTok-Dela-kort.mp4')
 cap.set(1,270)
 ok,z=cap.read();cap.release();assert ok
 patch=cv.cvtColor(z[482:604,558:734],cv.COLOR_BGR2GRAY).astype('float32')
 noise=np.clip(patch-cv.GaussianBlur(patch,(27,27),6),-10,15)
 rng=np.random.default_rng(411)
 grain=rng.normal(0,2.1,(526,596)).astype('float32')
 for y0 in range(0,418,100):
  for x0 in range(0,482,151):
   h=min(122,len(grain)-y0);w=min(176,grain.shape[1]-x0)
   f=cv.flip(noise,int(rng.integers(-1,2)))[:h,:w]
   grain[y0:y0+h,x0:x0+w]+=f*1.27
 return grain

def finehair(k,b,g,r,a):
 # Även innerkanten i de smala springorna mellan de ljusa hårslingorna ska vara genomskinlig.
 if k in ('T04','T24','T27','T28','T37'):return None
 top=300 if k in ('T43','T42','T44','T34','T35','T36') else 218 if k in ('T39','T45','T09') else 407
 b=b[:top].astype('float32');g=g[:top].astype('float32');r=r[:top].astype('float32')
 factor=np.clip((g-b-22)/43,0,1)*np.clip((g-77)/47,0,1)
 slot=np.clip((g-r+13)/66,0,.98)*factor
 a[:top]=np.maximum(a[:top],slot)
 return top
def neutralise(c,h):
 if h is None:return
 # Rensa grönt där det ursprungliga hårstrecket saknar en ren grön granne.
 p=c[:h]
 b,g,r=cv.split(p)
 mask=np.clip((g-b-10)/44,0,1)*np.clip((g-r+28.)/26,0,1)
 p[:,:,1]=g-mask*np.maximum(0,g-(.79*r+.21*b))
def hairlight(c,z,k,t):
 if k!='T43':return
 from hair import tracks
 # Styr ytan med hela huvudets rörelse. Kornet byter inte fas mellan rutor.
 h,w=305,344;r0=179
 a,b,theta=tracks[k][t]
 mat=cv.getRotationMatrix2D((286,262),-theta,.73)
 mat[:,2]+=[a*2-r0-286,b*2-262]
 tex=cv.warpAffine(blond(),mat,(w,h),borderMode=cv.BORDER_REFLECT_101)
 region=c[:h,r0:r0+w];B,G,R=cv.split(z[:h,r0:r0+w].astype('float32'))
 gold=np.clip((G-B-53.)/26.,0,1)*np.clip((R-G-11.)/27.,0,1)*np.clip((R-152.)/61.,0,1)
 mask=cv.GaussianBlur(gold,(3,3),.69)
 region+=mask[:,:,None]*(tex[:,:,None]*1.18+np.float32([-1,1,2]))
 # Diskret varm kant i stället för en grön glipa mellan slingorna.
 b,g,r=cv.split(region)
 region[:,:,1]=np.where((g>b+28)&(g>r-7),np.minimum(g,r*.89+b*.11),g)
