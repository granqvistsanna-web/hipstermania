"""Lokalt pappersljus, ringar och två spelrörelser från Ingrids greenscreen."""
import cv2 as cv
import numpy as np
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
from montage import clamp,blend,smooth
import bygg as b

# Pappersbitarna följer huvudet före rotation mot bordet.
rng=np.random.default_rng(301)
def nap(sig):
 n=smooth(rng.normal(size=(570,465)).astype('f'),sig)
 return n/n.std()
paper=.85*nap(.65)+.72*nap(2.4)+.48*nap(6.6)
def tone(im,colour,weight):
 return blend(im,np.full_like(im,colour),np.float32(weight))

def portrait(v,a,cx,cy,angle):
 # Lokal referenspunkt mellan ringarna i lyssnarposen.
 y,x=np.mgrid[80:650,96:561].astype('f')
 co,si=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
 u=co*(x-cx)-si*(y-cy);w=si*(x-cx)+co*(y-cy)
 X=u+418;Y=w+487
 roi=v[80:650,96:561];alpha=a[80:650,96:561]
 def pool(x0,y0,rx,ry):return np.exp(-((X-x0)/rx)**2-((Y-y0)/ry)**2)
 # Mät den gamla färgens kant och återskapa snittet under örsnibben.
 cut=PchipInterpolator([-31,-24,-20,-14,-7,4,12,22,29],[9,1,0,.4,.2,-3,-7,-15,-24])(u)
 zone=(u>-26)&(u<29)&(w>-30)&(w<29)
 blue=roi[:,:,0]
 old=cv.dilate(np.uint8((blue>143)&(roi[:,:,2]>174)&zone),np.ones((7,7),'uint8'))
 replace=((old>0)|((u>-24)&(u<25)&(w>cut-5)&(w<cut+7)))&zone
 skin=roi[334:355,294:313].mean(axis=(0,1)) if cx>=410 else roi[(u>-10)&(u<5)&(w>-43)&(w<-31)].mean(axis=0)
 roi[replace]=np.uint8(skin)
 edge=clamp((cut-w+.65)/1.35)
 support=np.maximum((old>0).astype('f'),clamp((25-abs(u))/5))
 alpha[replace]=(alpha*(1-support)+edge*support)[replace]
 # Ansiktsfärg och ljus på samma koordinater som kind och hår.
 B,G,R=cv.split(roi.astype('f'))
 face=clamp((R-G-45)/31)*clamp((R-183)/38)*clamp((Y-245)/35)*clamp((582-Y)/24)
 gold=clamp((G-B-53)/35)*clamp((G-150)/29)
 tint=pool(297,450,43,23)+pool(218,449,26,18)*.78
 rim=smooth(gold,5)
 shadow=.15*rim+.14*pool(314,423,34,13)+.10*pool(223,424,27,13)+.07*pool(263,518,19,9)
 roi[:]=tone(roi,(91,65,161),face*(.078+shadow+.18*tint+.1*pool(423,443,37,44)))
 roi[:]=tone(roi,(167,195,255),face*(.057*pool(245,366,56,62)+.062*pool(253,491,24,16)))
 roi[:]=tone(roi,(106,124,186),gold*(.058*pool(398,333,85,87)+.09*pool(370,247,76,15)))
 tex=cv.remap(paper,np.float32(X-96),np.float32(Y-80),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
 roi[:]=np.uint8(np.clip(roi.astype('f')+.5+(tex*(face*1.65+gold*2.35))[:,:,None],0,255))
 # Två öppna silverringar. Baksidan försvinner bakom snibben.
 # En matt ljus kant upptill, svagt violett skugga mot rummets fönster.
 for mx,my,ang,rx,ry in [(11.25,-6,-.30,8.3,13.4),(-10,3,-.17,8.55,13)]:
  c,s=np.cos(ang),np.sin(ang)
  U=(u-mx)*c+(w-my)*s; V=-(u-mx)*s+(w-my)*c
  phase=np.arctan2(V/ry,U/rx)
  d=(np.hypot(U/rx,V/ry)-1)*np.hypot(rx*np.cos(phase),ry*np.sin(phase))
  k1,k2=-1.05,3.94
  cap=np.minimum(*[np.hypot(U-rx*np.cos(t),V-ry*np.sin(t)) for t in (k1,k2)])
  part=(phase-k1)%(2*np.pi)<k2-k1
  dist=np.where(part,np.minimum(np.abs(d),cap),cap)
  ring=clamp((3.27-dist)/1.25)
  ring*=np.where(U<0,clamp((w-cut+.9)/1.8),1)
  roi[:]=tone(roi,(58,28,84),.24*smooth(np.roll(ring,(2,1),(0,1)),2.3)*alpha)
  colour=tone(np.full_like(roi,(191,176,179)),(230,232,248),clamp(.65-.017*V-.018*U))
  colour=tone(colour,(245,243,255),.35*clamp(1-np.abs(d+.98)/1.05)*clamp((7-V)/12))
  alpha[:]+=ring*(1-alpha)
  weight=clamp(ring/np.maximum(.001,alpha))
  roi[:]=blend(roi,colour,weight)
  margin=(alpha<.05)&(dist<4.6)
  roi[margin]=colour[margin]

def install():
 for layer,anchor in [(b.f.rest,(418,491.5)),(b.f.held,(420.4,489)),(b.still(48),(419.8,489.2)),(b.still(62),(418,487.2))]:
  portrait(*layer,*anchor,0)

def ink(a):
 y,x=np.ogrid[:a.shape[0],:a.shape[1]]
 p=a[:,:,:3];alpha=a[:,:,3]
 # Släpp igenom huden mellan tryckta drag, också i halvblink.
 strong=cv.dilate(np.uint8(alpha>185),np.ones((3,3),'uint8'))
 support=clamp((alpha.astype('f')-82)/70)
 alpha[:]=np.uint8(alpha*np.maximum(support,strong))
 # Mättnad i de målade dragen. Bevara fräknarnas ursprungliga konturer.
 dark=clamp((175-p[:,:,1].astype('f'))/65)
 p[:]=tone(p,(45,14,39),.43*dark*(y<76))
 p[:]=tone(p,(55,38,132),.45*dark*(y>=76)*(y<135))
 p[:]=tone(p,(82,36,116),.29*dark*(y>=135))
 alpha[:]=np.uint8(np.minimum(255,alpha*(1+.25*dark*(y>74))))
 # Skuggan hör till teckningen och följer blinkningen.
 mark=alpha.astype('f')/255
 sh=np.roll(smooth(mark,1.95),(2,0),(0,1))*.21
 sh[:5]=0
 sh[-5:]*=np.linspace(1,0,5)[:,None]
 out=mark+sh*(1-mark)
 p[:]=tone(p,(72,43,107),clamp((out-mark)/np.maximum(.001,out)))
 alpha[:]=np.rint(out*255)
 return a

@lru_cache(None)
def shrug_frames():
 path=next((b.base.parents[1]/'fem/720p').glob('Person_shrugs_on_green_screen*'))
 movie=cv.VideoCapture(str(path))
 assert movie.get(5)==24
 frames=[]
 for k in range(84):
  ok,r=movie.read();assert ok
  frames.append(cv.resize(r,(648,1152),interpolation=cv.INTER_AREA))
 movie.release()
 return frames

# Knut, örsnibb och hals på den fyrasekunders tagningen.
ks=[0,16,20,24,28,32,36,40,48,54,56,60,64,68,72,83]
angle=PchipInterpolator(ks,[-1.4,-1.4,-.3,3.7,7.9,12.5,13.5,12.1,12.4,12.5,11.8,8.4,4.8,.8,-1.4,-1.4])
@lru_cache(2)
def shrug_body(k):
 v,a=b.keyed(shrug_frames()[k].copy())
 y,x=np.ogrid[:1152,:648]
 m=(v[:,:,0]>151)&(v[:,:,2]>184)&(y>428)&(y<535)&(x>380)
 ey,ex=np.where(m)
 cx,cy=ex.mean(),ey.mean()
 assert 410<cx<445 and 455<cy<505
 v=np.uint8(np.clip(v*(1.-.094*((x-345)/400)**2-.075*clamp((y-680)/420))[:,:,None]*[.982,.978,.986]+[3.,0.,3.],0,255))
 theta=float(angle(k))
 portrait(v,a,cx,cy,theta)
 mat=cv.getRotationMatrix2D((0,0),theta,1.)
 mat[:,2]=np.array([cx,cy])+mat[:,:2]@[-229,-128]
 return v,a,mat
def shrug(k,gaze,brow,mouth):
 v,a,mat=shrug_body(k)
 head=b.f.expression(1,gaze,brow,mouth)
 v=v.copy()
 face=cv.warpAffine(head,mat,(648,640),flags=cv.INTER_CUBIC)
 b.paste(v,face,0,0)
 # Sänk axeln i samma lutning som i den tidigare lyssnarposen.
 rot=cv.getRotationMatrix2D((315,948),4.4,1)
 rot[1,2]+=24
 return cv.warpAffine(v,rot,(648,1152),flags=cv.INTER_CUBIC),cv.warpAffine(a,rot,(648,1152))

# Förskjutning och vinkel från 24 b/s-tagningen Ingrid-lyssnar, i huvudets plan.
track=PchipInterpolator(np.arange(0,69,4),np.array([
 [0,0,0],[-.45,-.21,.13],[-.91,-.53,.57],[-1.44,-1.43,.89],[-.92,-3.07,.62],
 [.69,-5.49,-.36],[2.98,-8.04,-1.77],[5.21,-10.36,-3.27],[6.63,-12.11,-4.43],
 [6.82,-11.89,-4.67],[5.84,-10.5,-4.24],[4.23,-7.9,-3.24],[2.27,-4.38,-1.83],
 [.34,-1.49,-.47],[-1.19,.67,.65],[-2.45,1.99,1.26],[-2.4,2.4,1.47],[-2.5,2.26,1.43]]))
def move(tick):
 if 773<=tick<896:return ('shrug',int(np.clip(tick-779,15,79)))
 if 1376<=tick<1433:return ('lean',tick-1376+7,.72)
 if 2815<=tick<2894:return ('sit',int(tick-2810))
 if 2933<=tick<2999:return ('sit',83)
 return None
def shift(v,a,k,strength):
 dx,dy,tilt=track(k)*strength
 mat=cv.invertAffineTransform(cv.getRotationMatrix2D((223,466),tilt,1))
 y,x=np.mgrid[:950,:648].astype('f')
 cut=clamp((940-y)/392)
 cut=cut*cut*(3-2*cut)
 mx=x+cut*((mat[0,0]-1)*x+mat[0,1]*y+mat[0,2]-dx)
 my=y+cut*(mat[1,0]*x+(mat[1,1]-1)*y+mat[1,2]-dy)
 mx,my=mx.astype('f'),my.astype('f')
 v=v.copy();a=a.copy()
 v[:950]=cv.remap(v,mx,my,cv.INTER_CUBIC)
 a[:950]=cv.remap(a,mx,my,cv.INTER_LINEAR)
 return v,a

# Ny greenscreen 0c7db629. Höger och vänster manschett följs var för sig
# där jackans nederkant passerar bakom bordet. Fingrarna skärs ut ur samma ruta.
@lru_cache(None)
def sit_frames():
 from pathlib import Path
 cap=cv.VideoCapture(str(Path(__file__).resolve().parents[1]/'Flow/Ingrid-sittande.mp4'))
 assert cap.get(5)==24 and cap.get(7)==96
 frames=[]
 for k in range(96):
  ok,r=cap.read();assert ok
  frames.append(cv.resize(r,(648,1152),interpolation=cv.INTER_AREA))
 cap.release()
 return frames
tilt=PchipInterpolator(np.arange(0,85,4),np.array([0,0,0,0,.1,.21,.56,2.45,6.3,10.35,13.63,14.99,14.38,13.43,11.97,10.37,9.6,9.5,9.63,9.93,9.99,9.99])-1.4)
def desk_edge(v,a):
 y,x=np.ogrid[941:1152,:648]
 p=v[941:];B,G,R=cv.split(p.astype('f'))
 skin=np.uint8((R>193)&(R-B>61)&(G>101))
 skin=cv.morphologyEx(skin,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(7,7)))
 fingers=smooth(cv.dilate(skin,np.ones((3,3),'uint8')).astype('f'),.72)
 # Ljus fåll och mörkt uppvik. Hitta fållens nedre kant nära respektive handled.
 cuff=np.uint8((B>128)&(R>133)&(R-B>-9)&(R-B<54)&(G>115)&(y<1064))
 cuff=cv.morphologyEx(cuff,cv.MORPH_OPEN,np.ones((3,3),'uint8'))
 end=np.full(648,940.,'f')
 for x0,x1,side in [(45,270,0),(380,600,1)]:
  cc,labels,st,_=cv.connectedComponentsWithStats(cuff[:,x0:x1])
  m=labels==(np.argmax(st[1:,4])+1)
  yi,xi=np.where(m)
  nearest=np.max((np.arange(len(m))[:,None]+941)*m,axis=0)
  first,last=xi.min(),xi.max()
  mid=first+np.argmax(nearest[first:last+1])
  # Fyll från mitten av uppviket fram till huden vid handleden.
  if side==0:
   stop=min(last,mid+54)
   nearest[mid:stop+1]=np.maximum(nearest[mid:stop+1],nearest[mid]-np.arange(stop-mid+1)*.49)
   nearest[stop+1:]=np.minimum(nearest[stop+1:],np.linspace(nearest[stop],941,len(nearest[stop+1:]))+12)
   nearest[max(0,first-22):first]=np.linspace(941,nearest[first],min(22,first))
  else:
   stop=max(first,mid-57)
   nearest[stop:mid+1]=np.maximum(nearest[stop:mid+1],nearest[mid]-np.arange(mid-stop,-1,-1)*.47)
   nearest[:stop]=np.minimum(nearest[:stop],np.linspace(941,nearest[stop],stop)+12)
   nearest[last+1:last+23]=np.linspace(nearest[last],941,len(nearest[last+1:last+23]))
  side_mask=np.zeros_like(fingers)
  side_mask[:,x0:x1]=m
  fingers=np.maximum(fingers,smooth(cv.dilate(side_mask,np.ones((3,3),'uint8')),.7))
  end[x0:x1]=np.maximum(940,nearest+1)
 end=cv.GaussianBlur(end[None,:],(7,1),1.1)
 matte=np.maximum(fingers,clamp((end-y+1.25)/1.8))
 # Håll ihop uppvikets mörka insida och huden även när handleden lyfts.
 filled=cv.morphologyEx(matte,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(31,39)))
 taper=np.maximum(clamp((232-x)/14),clamp((x-394)/13))*clamp((1057-y)/14)
 matte+=(filled-matte)*taper
 a[941:]*=smooth(matte,.6)
@lru_cache(3)
def sit_body(k):
 v,a=b.keyed(sit_frames()[k].copy())
 y,x=np.ogrid[:1152,:648]
 desk_edge(v,a)
 m=(v[:,:,0]>151)&(v[:,:,2]>184)&(y>428)&(y<535)&(x>305)
 ey,ex=np.where(m)
 cx,cy=ex.mean(),ey.mean()
 assert 337<cx<430 and 464<cy<500
 v=np.uint8(np.clip(v*(1.-.094*((x-345)/400)**2-.075*clamp((y-680)/420))[:,:,None]*[.982,.978,.986]+[3.,0.,3.],0,255))
 theta=float(tilt(k))
 portrait(v,a,cx,cy,theta)
 mat=cv.getRotationMatrix2D((0,0),theta,1.)
 mat[:,2]=np.array([cx,cy])+mat[:,:2]@[-229,-128]
 return v,a,mat
def sitting(k,gaze,brow,mouth):
 v,a,mat=sit_body(k)
 head=b.f.expression(1,gaze,brow,mouth)
 v=v.copy()
 face=cv.warpAffine(head,mat,(648,640),flags=cv.INTER_CUBIC)
 b.paste(v,face,0,0)
 return v,a

@lru_cache(3)
def shadow(k):
 mat=np.zeros((366,1080),'f')
 mat[35:257,475:]=sit_body(k)[1][930:,:605]
 return clamp(smooth(mat,11)*.4+smooth(mat,3)*.37+smooth(mat,30)*.22)[35:]
