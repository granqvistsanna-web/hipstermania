"""Andra Långgatan. Separat fasad, rök, tomma grepp, ansikten och ljus."""
import cv2 as cv
import numpy as np
from functools import lru_cache
from klipp import base,episode
from montage import clamp,blend,keyed,paste,smooth
import figurton

@lru_cache(None)
def street_data():
 bg=cv.imread(str(episode/'bakgrunder/A-Gatan.png'))
 bg=cv.resize(bg,(1080,1920),interpolation=cv.INTER_CUBIC)
 # Ljus från fönstret stryker från vänster över trottoaren.
 Y,X=np.ogrid[:1920,:1080]
 window=np.exp(-((X-225)/258)**2-((Y-1020)/650)**2).astype('f')
 cap=cv.VideoCapture(str(base/'01-Ute.mp4'))
 assert cap.get(5)==24 and cap.get(7)==96
 return bg,window,cap

def stroke(b,pts,col,w):
 cv.polylines(b,[np.rint(np.array(pts)*8).astype('int32')],False,col,w,cv.LINE_AA,3)

@lru_cache(2)
def first_pose(k):
 cap=cv.VideoCapture(str(base/'01-Ute.mp4'))
 for _ in range(k+1):
  ok,r=cap.read()
  assert ok
 cap.release()
 return r

def settle_head(r,k):
 # Näsan flyttar sig från (444,279) till (436,288) i första lutningen.
 # Följ bågen runt halsen med samma rörelse för hår, ansikte och huvud.
 # Utgå från slutposen utan att blanda två konturer i samma bild.
 u=min(1.,k/13)
 rest=(1-u)**3*(1+3*u+6*u*u)
 dx,dy=8*rest,-9*rest
 if rest>0:
  mat=cv.getRotationMatrix2D((436,288),-4.1*rest,1)
  mat[:,2]+=[dx,dy]
  inv=cv.invertAffineTransform(mat)
  y,x=np.mgrid[145:427,371:689].astype('f')
  w=clamp((422-y)/88)
  w=w*w*(3-2*w)
  sx=x+w*((inv[0,0]-1)*x+inv[0,1]*y+inv[0,2])
  sy=y+w*(inv[1,0]*x+(inv[1,1]-1)*y+inv[1,2])
  r[145:427,371:689]=cv.remap(r,np.float32(sx),np.float32(sy),cv.INTER_CUBIC)
 return 436+dx,288+dy

def street(k, *, detail_frame=None, woman_stop=None, breath=0.):
 # Vid låst kamera och pose har profilriggen och röken en egen bildklocka.
 tick=k if detail_frame is None else detail_frame
 bg,window,cap=street_data()
 if cap.get(1)!=k:cap.set(1,k)
 ok,r=cap.read()
 assert ok
 if woman_stop is not None:
  # Skarven ligger i det gröna mellan rockarna och går runt hans skospets.
  # Håll händerna i fickorna. Bara början av lutningen ovanför armbågen.
  ref=first_pose(0)
  top=first_pose(woman_stop)
  r[:420,365:]=top[:420,365:]
  weight=np.repeat(np.linspace(0,1,72,dtype='f')[:,None],355,axis=1)
  r[420:492,365:]=blend(top[420:492,365:],ref[420:492,365:],weight)
  r[492:930,365:]=ref[492:930,365:]
  r[930:,395:]=ref[930:,395:]
 nose=settle_head(r,k) if woman_stop==7 else None
 pose=0 if woman_stop is not None else k
 b,g,red=cv.split(r.astype('f'))
 skin=(red>190)&(g>122)&(red-g>22)&(g-b>22)
 def feature(x,y,w,h,sign):
  iy,ix=np.nonzero(skin[y:y+h,x:x+w])
  peak=(ix*sign).max()
  return x+int(peak*sign),y+int(np.median(iy[(ix*sign)>=peak-2]))
 man=feature(230,216,112,58,1)
 # När hon kryper ned i halsduken går luggen framför näsan i x-led.
 start=260+int(np.interp(pose,[0,4,10,14,48,54,57],[0,0,30,61,60,35,25]))
 woman=nose if nose is not None else feature(390,start,100,51,-1)
 parts=cv.connectedComponentsWithStats(np.uint8(skin[:445]))[2][1:]
 x,y,w,h,area=next(p for p in parts if 250<p[0]<330 and p[4]>1000)
 finger=(x+34,y+10)
 v,a=keyed(r)
 a=smooth(cv.erode(a,np.ones((3,3),'uint8')),.65)
 a[a<.075]=0
 edge=clamp((.9-a)/.68)
 v[:,:,1]=np.uint8(v[:,:,1]*(1-edge)+np.minimum(v[:,:,1],v[:,:,2]*.74)*edge)
 v=figurton.polished(v)
 v=cv.transform(v,np.float32([[.84,0,0,7],[0,.88,0,1],[0,0,.98,2]]))
 if breath:
  # Följ halsduk och axlar på det frilagda lagret. Hår, haka och fickor ligger kvar.
  y,x=np.mgrid[326:693,372:675].astype('f')
  def ease(t):
   t=clamp(t)
   return t*t*(3-2*t)
  lift=np.float32(breath)*ease((y-331)/69)*ease((666-y)/204)
  mx=x+lift*(530-x)*.014
  my=y+lift*5.2
  roi=np.s_[326:693,372:675]
  rgb=cv.remap(v,mx,my,cv.INTER_CUBIC)
  matte=cv.remap(a,mx,my,cv.INTER_LINEAR)
  v[roi]=rgb
  a[roi]=matte
 # Pappersfigurerna har fast skala. Bara deras kroppsspel hämtas ur Flow.
 z=.702
 vx,vy=237,648
 w,h=round(z*720),round(z*1280)
 p=cv.resize(v,(w,h),interpolation=cv.INTER_AREA)
 alpha=cv.resize(a,(w,h),interpolation=cv.INTER_AREA)
 b=bg.copy()
 cover=np.zeros(b.shape[:2],'f')
 cover[vy:vy+h,vx:vx+w]=alpha
 shadow=np.zeros_like(cover)
 cv.ellipse(shadow,(486,1503),(237,19),0,0,360,.74,-1)
 for xx in (376+round(21*min(1,k/36)),464,585,648):
  cv.ellipse(shadow,(xx,1500),(51,9),0,0,360,.94,-1)
 wall=cv.warpAffine(cover,np.float32([[1,0,-23],[0,1,6]]),(1080,1920))
 wall[:,434:]=0
 shadow=smooth(shadow,8)+smooth(wall,14)*.37
 b=blend(b,np.full_like(b,(27,14,24)),clamp(shadow))
 # Cigarette bakom pekfingret. Rökens fot följer glöden.
 px,py=vx+z*finger[0],vy+z*finger[1]
 end=(px+32,py-6)
 stroke(b,[(px-13,py+2),end],(74,76,108),6)
 stroke(b,[(px-13,py+2),end],(198,218,237),4)
 stroke(b,[(px-11,py+2),(px+6,py)],(56,116,194),4)
 cv.circle(b,tuple(map(round,end)),3,(28,89,255),-1,cv.LINE_AA)
 smoke=np.zeros((240,144),'uint8')
 u=np.linspace(0,1,110)
 t=tick/24
 plume=np.column_stack([44+u*31+np.sin(14*u-4*t)*u*19+np.sin(24*u-6*t)*6*u,221-208*u])
 for i in range(len(u)-1):stroke(smoke,plume[i:i+2],round(204*(1-u[i])**.8),round(4+10*u[i]))
 sh=cv.GaussianBlur(smoke,(15,15),3).astype('f')/255
 x,y=round(end[0])-44,round(end[1])-221
 paste(b,np.full((240,144,3),(211,227,243),'uint8'),x,y,sh)
 paste(b,p,vx,vy,alpha)
 light=window*(.075*np.sin(.16*pose)+.72*max(0,(pose-44)/14))*(1-cover)
 b=cv.addWeighted(b,1,cv.merge([light*2,light*16,light*34]),1,0,dtype=cv.CV_8U)
 # Kort, försiktig infart i gata och figurer tillsammans.
 zoom=1.015+.044*pose/57
 mat=cv.getRotationMatrix2D((511,860),0,zoom)
 frame=cv.warpAffine(b,mat,(1080,1920),flags=cv.INTER_CUBIC)
 def scale(x,y):
  return mat @ (vx+(x+.5)*w/720-.5,vy+(y+.5)*h/1280-.5,1.)
 profile(frame,man,scale,tick,True)
 profile(frame,woman,scale,min(k,woman_stop) if woman_stop is not None else tick,False)
 return frame

def profile(frame,nose,scale,k,glasses):
 # Båda profilerna ritas på slutbildens rutnät, efter kameraåkningen.
 # En gemensam lokal axel följer nästippen, med positiv u mot örat.
 q=5
 x,y=nose
 mirror=-1 if glasses else 1
 turn=np.clip((y-242)/18,0,1) if glasses else np.clip((y-280)/68,0,1)
 angle=np.deg2rad(10*turn if glasses else -26*turn)
 c,s=np.cos(angle),np.sin(angle)
 ox,oy=scale(x,y)
 left,top=round(ox)-90,round(oy)-72
 dst=frame[top:top+120,left:left+180]
 z=scale(x+1,y)[0]-ox
 size=(dst.shape[1],dst.shape[0])
 # Måla endast detaljerna. Papperet under dem har sin ursprungliga skärpa.
 base=cv.resize(dst,None,fx=q,fy=q,interpolation=cv.INTER_CUBIC)
 layer=base.copy()
 def pt(u,v):
  return np.rint([(ox-left+z*(mirror*c*u-s*v)+.5)*q-.5,
                  (oy-top+z*(mirror*s*u+c*v)+.5)*q-.5]).astype('int32')
 def arc(a,m,b):
  t=np.linspace(0,1,44)[:,None]
  return np.array([pt(*p) for p in (1-t)**2*a+2*t*(1-t)*m+t*t*b])
 def dot(u,v,r,color):
  cv.circle(layer,pt(u,v),round(q*z*r),color,-1,cv.LINE_AA)
 def line(points,w,col):
  width=round(q*z*w)
  cv.polylines(layer,[points],False,col,width,cv.LINE_AA)
  for p in (points[0],points[-1]):cv.circle(layer,p,width//2,col,-1,cv.LINE_AA)
 def rim(u,v,w,h,col,width):
  cv.ellipse(layer,pt(u,v),(round(z*q*w),round(z*q*h)),np.rad2deg(angle),0,360,col,round(width*q*z),cv.LINE_AA)
 def beat(t,val):return np.interp(k,t,val)
 ink=(33,19,34)
 # En mjuk ton i kinden, under ögonlock och fräknar.
 cx,cy=pt(49,4)
 yy,xx=np.ogrid[:layer.shape[0],:layer.shape[1]]
 blush=np.maximum(0,1-((xx-cx)/(q*z*24))**2-((yy-cy)/(q*z*12))**2)**2
 layer[:]=blend(layer,np.full_like(layer,(74,66,201)),np.float32(blush*.19))
 if glasses:
  op=beat([0,33,34,35,37,38,40],[1,1,.65,0,0,.54,1])
  down=beat([0,9,13,31,34,43,48],[.35,.35,.85,.85,1,1,.38])
  eye,bottom=35,-10.5
  rise=beat([0,10,16,24,44,55],[0,0,2.4,.4,0,1.3])
 else:
  op=beat([0,13,14,16,18,20,22],[1,1,.63,0,0,.58,1])
  down=beat([0,9,16,44,48,57],[0,0,.85,.85,0,0])
  eye,bottom=38,-10
  rise=beat([0,11,16,43,51,57],[.8,0,-1,-1,2.2,1.3])
 # Låt iris försvinna bakom locken under blinkningen.
 lid=bottom-9*op
 span=11.2 if glasses else 12.5
 inner,outer=(eye-span,lid+.3),(eye+span,lid-1)
 upper=arc(inner,(eye,lid+5-8*op),outer)
 lower=arc(inner,(eye,lid+5+19*op),outer)
 if op>0:
  mask=np.zeros(layer.shape[:2],'uint8')
  cv.fillPoly(mask,[np.vstack([upper,lower[::-1]])],255,cv.LINE_AA)
  iris=np.full_like(layer,(203,226,250))
  cv.circle(iris,pt(eye-5.3+1.9*down,-16.2+2.7*down),round(5.5*q*z),ink,-1,cv.LINE_AA)
  layer[:]=blend(layer,iris,mask.astype('f')/255)
 line(upper,2.7,ink)
 brow=(-40 if glasses else -33+2*turn)-rise
 line(arc((eye-12,brow),(eye-3,brow-5.6),(eye+12,brow+.1)),3.6,(37,24,46))
 if glasses:
  # Bågens bortre kant ligger framför näsryggen. Lämna luft till brynet.
  tortoise=(37,20,36)
  line(arc((51,-18),(76,-24),(100,-21)),3.8,tortoise)
  rim(10,-14,5,12,(42,24,45),2.6)
  line(arc((14,-15),(17,-19),(19,-16)),3,tortoise)
  rim(35,-15,16.9,17.4,tortoise,3.8)
  line(arc((40,-31),(47,-29),(50,-23)),1.3,(77,71,126))
  line(arc((18,17),(28,19),(37,15.2+turn)),2.45,(56,47,114))
 else:
  for u,v,r in [(44,-1,1.4),(51,2,1.25),(58,-2,1.4),(47,6,1.1)]:
   dot(u,v,r,(57,78,172))
  smile=beat([0,9,18,42,51,57],[1,.85,0,0,.9,1])
  line(arc((18,16),(28,19+smile),(39,16-3.7*smile)),2.6,(62,45,131))
 diff=cv.resize(layer.astype('f')-base.astype('f'),size,interpolation=cv.INTER_AREA)
 dst[:]=np.uint8(np.clip(np.rint(dst+diff),0,255))
