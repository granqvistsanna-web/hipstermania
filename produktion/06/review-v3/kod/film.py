from spel import *
from tider import *
from scipy.interpolate import PchipInterpolator
import time, csv
# A cut can lead its line or stay on the listener. Dialogue follows text.txt independently.
cuts=[
(0,'Gata'),(3.3,'Par'),(8.2,'Emma'),(11.2,'Nära'),(13.45,'Par'),(16,'Emma'),(19.5,'Fia'),(24,'Par'),(25.5,'Fia'),(28.2,'Emma'),(29.4,'Par'),(32.4,'Fia'),(34.1,'Nära'),(37.37,'Fia'),(41.6,'Par'),(43.1,'Emma'),(55.6,'E'),(58.5,'Ingrid'),(59.7,'Nära'),(63.8,'Pek'),(67.2,'I'),(68.1,'Emma'),(72.5,'Ingrid'),(74.8,'Par'),(77.8,'Hand'),(80.5,'Nära'),(82.5,'Ingrid'),(85.1,'Emma'),(90.1,'Nära'),(94.8,'E'),(98.7,'I'),(100.2,'Emma'),(102.8,'Par'),(106,'E'),(106.9,'Ingrid'),(108.7,'Nära'),(112.3,'I'),(113.5,'Emma'),(116.5,'Svar'),(119.6,'Ryck'),(121.52,'Par'),(123,'E'),(123.8,'Anton'),(126.4,'E'),(128,'Nära'),(129.5,'Fråga'),(131.6,'Sms'),(134.7,'Axel'),(137.16,'Du'),(139,'Intill'),(143.1,'Skratt'),(144.79,'Svart')]
starts=[new(round(t*24)) for t,_ in cuts]+[length]
shots=[name for _,name in cuts]
def shot(n):return bisect.bisect_right(starts,n)-1
def ease(t):
 u=max(0,min(1,t));return u*u*(3-2*u)
# Only move the painted head above the collar. Hair, earring and glasses share a transform.
poses=[[(3,2),(4.1,-2),(5,0),(5.5,4),(7.7,3),(8.64,4),(9.05,1),(9.92,4),(10.86,-2),(11,0),(11.58,-1),(12.48,-1),(13.1,4),(14,4),(14.6,-2),(15.76,-1),(16,4),(16.64,-2),(17.23,1),(18.7,0),(20.55,3),(23.86,1),(24.4,-3),(25.3,1),(28.13,0),(28.53,-3),(29.25,1),(31.3,3),(32.4,4),(33.15,-3),(34.29,-1),(35.22,0),(36.52,6),(37.73,6),(38.54,1),(41,2),(42.84,4),(43.48,5),(44.41,0),(45.19,-3),(46.55,0),(48,1),(49.55,-4),(50.84,-2),(52,5),(53.36,3),(53.65,5),(54.04,2),(55.97,4),(56.92,-2),(57.52,-4),(58.35,-1),(59.69,1),(60.1,3),(61.44,0),(62.2,-2),(63.84,0),(68,0),(68.75,-3),(69.87,1),(70.41,-2),(72,1),(74.88,0),(75.18,-4),(75.65,-1),(76.66,4),(77.7,1),(80.61,-2),(81.69,-4),(82.2,-1),(84.42,0),(85.31,5),(87,6),(88.3,4),(89.1,6),(91.16,4),(93.64,6),(94.85,6),(95.32,-1),(96.98,0),(98.45,0),(99.49,1),(100.41,4),(101.79,0),(103.33,-3),(104.84,-2),(105.82,1),(106.12,-4),(106.58,2),(107.3,0),(108.73,3),(109.68,1),(110.55,-3),(111.64,1),(113.3,0),(113.98,-5),(115.57,-4),(116.24,2),(117.51,5),(118.69,5),(119.25,-2),(119.6,-2),(120.11,-3),(121.44,-1),(122.72,0),(123.05,6),(124.79,6),(125.47,3),(126.34,2),(127.32,-3),(128.06,-2),(128.86,4),(129.49,5),(131.7,4),(132.55,3),(133.56,6),(134.69,7)],
 [(3,-2),(4.84,0),(5.55,-5),(6.38,-3),(7.2,-4),(11.1,-4),(11.79,2),(12.62,0),(16.43,-3),(17.32,1),(19.14,0),(19.91,-4),(21.72,-3),(23.63,-5),(25.4,-3),(26.42,-5),(27.7,-3),(29.32,-4),(29.86,2),(30.75,1),(31.82,-5),(33.4,-4),(36.76,-5),(37.3,-4),(37.77,3),(38.49,1),(39.45,-1),(40.53,-4),(41.38,1),(41.84,3),(42.56,0),(45.5,1),(47.74,-2),(49,1),(51.55,-4),(52.2,-3),(52.65,3),(53.32,1),(54.24,0),(54.74,4),(55.29,1),(57.8,0),(58.12,1),(58.82,4),(59.57,2),(60.78,-3),(62,0),(66,0),(67.2,2),(67.52,-2),(67.94,1),(72.18,2),(73.23,2),(73.58,-3),(73.95,2),(74.67,1),(76.85,-3),(78.12,2),(80.45,1),(81.74,0),(82.85,3),(83.98,2),(84.78,1),(89.55,-2),(92.58,1),(94.8,1),(96.65,3),(98.67,2),(99.1,4),(100.09,2),(103.96,0),(104.78,4),(105.68,3),(106.56,2),(107.16,-1),(107.94,4),(108.48,3),(110.85,2),(112.25,1),(112.82,4),(113.5,2),(115.96,1),(116.39,-5),(118.3,-4),(119.24,2),(121.52,1),(122.43,0),(123.54,-4),(126.58,-3),(127.54,2),(128.24,0),(128.68,-5),(129.5,-4),(130.5,-5),(131.19,1),(132.02,-4),(133.72,-5),(134.45,2)]]
# Text anchors and eye arcs are in the unscaled painted portrait coordinates.
INGRID=np.array([-4.,-10.])
def interp(points):
 x,y=zip(*points);return PchipInterpolator(x,y)(np.clip(np.arange(3480)/24,min(x),max(x)))
angles=np.array(list(map(interp,poses)))
def acting(n,j):
 t=n/24
 r=angles[j,n]
 if 121.55<=t<122.82+.5*j:r+=np.sin((t-121.55)*18+j)*2
 return (*act(n,j),round(r*3)/3)
def tilt(v,a,j,deg):
 if not deg:return v,a
 px,py=[(339,594),(317,584)][j]
 mat=cv.getRotationMatrix2D((px,py),-deg,1)
 last=605 if not j else 566
 k=last+35
 for f in (v,a):
  u=cv.warpAffine(f[:k],mat,(648,k),flags=cv.INTER_CUBIC)
  f[:last]=u[:last]
  f[last:k]=blend(f[last:k],u[last:k],np.repeat(np.linspace(1.,0.,35,dtype='f')[:,None],648,axis=1))
 return v,clamp(a)
@lru_cache(maxsize=32)
def performer(j,hand,gaze,brow,mouth,deg):
 v,a=[t.copy() for t in (emma if not j else held if hand else rest)]
 face=expression(j,gaze,brow,mouth)
 x,y=(312,387) if not j else (int((196 if hand else 194)+INGRID[0]),int(367+INGRID[1]))
 paste(v,face,x,y);a=include(a,face,x,y)
 if j and hand:
  # Hold the prop still even when she nods.
  k=v[535:635,175:422].copy();ka=a[535:635,175:422].copy()
  v,a=tilt(v,a,j,deg*.62)
  top=asset_cache('held')[:96]
  paste(v,top,175,539);a=include(a,top,175,539)
  v[602:635,175:422]=k[67:];a[602:635,175:422]=ka[67:]
  return v,a
 return tilt(v,a,j,deg)
@lru_cache(None)
def asset_cache(k):return asset(k)
@lru_cache(None)
def flow(i):
 return list(m.video(i))
def place_face(v,a,n,j,x,y,r,s):
 f=expression(j,*act(n,j))
 h,w=f.shape[:2]
 mat=cv.getRotationMatrix2D((w/2,h/2),-r,s);mat[:,2]+=[171-w/2,171-h/2]
 if j:mat[:,2]+=mat[:,:2]@INGRID
 sprite=cv.warpAffine(f,mat,(342,342),flags=cv.INTER_CUBIC)
 x0=round(x-171);y0=round(y-171)
 paste(v,sprite,x0,y0)
 aa=np.zeros_like(a);aa[y0:y0+342,x0:x0+342]=sprite[:,:,3].astype('f')/255
 return np.maximum(a,aa)
def match_paper(v):
 # Suppress the bright speckles from video upscaling locally. Leave the room alone.
 ref=cv.medianBlur(v,5)
 v=cv.addWeighted(v,.25,ref,.75,0)
 y=np.arange(v.shape[0])[:,None]
 hair=clamp((103-v[:,:,2].astype('f'))/28)*clamp((689-y)/48)
 ink=cv.transform(v,np.float32([[1,0,0,7],[0,1,0,1],[0,0,1,7]]))
 return blend(v,ink,hair)
def gesture(i,k,n):
 v,a=keyed(flow(i)[k].copy())
 if i==5:
  x,y,r,u,z,d=m.lean[k]
  a=place_face(v,a,n,0,x,y,r,.65)
  a=place_face(v,a,n,1,u+3,z,d,.64)
  return v,a
 if i in (1,3):
  v=match_paper(v)
  # Choke the contaminated outer edge while keeping fingers opaque.
  a=cv.addWeighted(a,.4,cv.erode(a,np.ones((3,3),'uint8')),.6,0)
  edge=clamp((.98-a)/.45)
  warm=v.copy()
  warm[:,:,1]=cv.min(v[:,:,1],np.uint8(v[:,:,2].astype('f')*.68))
  v=blend(v,warm,edge)
 if i==1:
  x,y,r=m.point[k];a=place_face(v,a,n,0,x,y,r,1.10)
 elif i==3:a=place_face(v,a,n,0,477,521,0,1.1)
 elif i==2:
  y,r=m.shrug[k];a=place_face(v,a,n,1,307,500+y,r,1.09)
 elif i==4:
  t=m.turn[k];a=place_face(v,a,n,1,302+87*t,500+39*t,0,1.09)
 return cv.resize(v,(648,1152),interpolation=cv.INTER_AREA),cv.resize(a,(648,1152))
# Contact shadows from v2 with individually switchable telephone screens.
@lru_cache(None)
def interior(hand,solo,lit,il):
 b=desk(hand,solo)
 table=asset('table')
 b[1338:]=table[1338:,:,:3]
 paste(b,asset_cache('beer'),0,0)
 paste(b,asset_cache('cell0'+lit),0,0)
 if not hand:paste(b,asset_cache('cell1'+il),0,0)
 return b
vmap=np.repeat(vign.astype('f')[:,:,None],3,axis=2)
noise=cv.merge([grain+2,grain,grain+1])
def finish(b,rect=None,level=1):
 if rect:
  x,y,w=rect
  roi=np.s_[y:y+w*16//9,x:x+w]
 else:roi=np.s_[:,:]
 img=cv.addWeighted(cv.multiply(b[roi],vmap[roi],dtype=cv.CV_32F),level,noise[roi],1.,0,dtype=cv.CV_8U)
 if rect and rect[2]!=1080:return cv.resize(img,(1080,1920),interpolation=cv.INTER_CUBIC)
 return img
# Hand and head are from one painted pose. Only eyes, brow and mouth move.
def resting(t):
 return intervals(t,[(3.29,11.18),(24,28.19),(43.08,58.5),(68.08,74.77),(85.08,94.79),(123,128)])
@lru_cache(None)
def on_palm():
 v,a=cel(code.parent/'bilder/Emma-vila.png')
 y,x=np.ogrid[:1152,:648]
 # Table mattes follow the curve of the painted sleeve, cuff and separate fingers.
 edge=np.interp(np.arange(648),[0,177,190,205,222,239,254,267,280,292,305,318,331,347,380,396,406,416,436,452,463,481,494,519,535,550,647],
 [941,941,950,962,973,981,986,987,986,980,970,953,941,941,941,948,989,1002,1010,1014,1014,999,988,975,965,941,941])
 fingers=cv.morphologyEx(skin(v),cv.MORPH_CLOSE,np.ones((4,4),'uint8'))
 mask=np.maximum((y<edge[None,:]).astype('f'),(x>426)*(y>942)*cv.dilate(fingers,np.ones((3,3),'uint8')).astype('f')/255)
 a*=smooth(mask,.84)
 # Preserve printed colour and match the attenuation on the table pose.
 mul=1.-.094*(((x-345)/400)**2)-.075*clamp((y-680)/420)
 cloth=clamp((185-v[:,:,2].astype('f'))/38)*clamp((y-612)/52)
 v=np.uint8(np.clip(v*mul[:,:,None]*[.982,.978,.986]+[3.,0.,3.],0,255))
 v=blend(v,cv.transform(v,np.float32([[.97,0,0,0],[0,.94,0,0],[0,0,.92,0]])),cloth)
 hair=clamp((135-v[:,:,2].astype('f'))/47)*clamp((644-y)/24)
 v=blend(v,cv.transform(v,np.float32([[.95,0,0,0],[0,.99,0,0],[0,0,.925,0]])),hair)
 return v,a
@lru_cache(maxsize=30)
def relaxed(g,brow,mouth):
 v,a=[q.copy() for q in on_palm()]
 face=expression(0,g,brow,mouth)
 mat=cv.getRotationMatrix2D((117,83),3.,1.)
 mat[:,2]+=[14,13]
 pic=cv.warpAffine(face,mat,(264,192),flags=cv.INTER_CUBIC)
 paste(v,pic,295,411)
 return v,include(a,pic,295,411)
@lru_cache(None)
def new_desk(hand,solo,lit,il):
 b=interior(hand,2,lit,il).copy()
 if solo==1:
  # No off-camera arm shadow beside Emma in the singles.
  b[1185:1338]=asset_cache('table')[1185:1338,:,:3]
 a=on_palm()[1]
 mask=np.zeros((366,1080),'f');mask[5:257,:613]=a[900:,35:];mask[:35]=0
 sh=clamp(smooth(mask,11)*.4+smooth(mask,3)*.37+smooth(mask,30)*.22)
 sh[:35]=0
 roi=b[1150:1516]
 roi[:]=blend(roi,np.full_like(roi,[31,12,34]),sh)
 return b
@lru_cache(None)
def dusk():
 b=cv.imread(str(code.parent/'bilder/Publik-intro.png'))
 y,x=np.ogrid[:1920,:1080]
 reflection=np.exp(-((x-113)/254)**2-((y-948)/486)**2)+.55*np.exp(-((x-249)/225)**2-((y-1659)/393)**2)
 glow=cv.merge([(reflection*k).astype('f') for k in (3,17,29)])
 return b,glow
def street(n):
 b,g=dusk()
 return cv.addWeighted(b,1,g,.08*np.sin(n*.124)+ease((n-57)/19),0,dtype=cv.CV_8U)
# All messages read on the listener, with the speaker's gaze still visible.
reactions={'Svar':'Par','Anton':'Emma','Fråga':'Ingrid','Sms':'Nära'}
def sms(n):
 name=shots[shot(n)]
 age=n-starts[shot(n)]
 if name=='Svar':return 'fia'
 if name=='Anton':return 'tack' if age<17 else 'anton'
 if name=='Fråga':return 'skickat'
 if name=='Sms' and age>=8:return 'rio'
def letter(b,n):
 key=sms(n)
 if shots[shot(n)] in reactions:b[:]=cv.multiply(b,shade,dtype=cv.CV_8U)
 if not key:return b
 age=n-starts[shot(n)]-(8 if key=='rio' else 0)
 gain=ease((age+1)/4)
 rgba=asset_cache('sms-'+key)
 y=1236+round(10*(1-gain))
 paste(b,rgba,0,y,rgba[:,:,3].astype('f')*(gain/255))
 return b
shade=np.float32(np.interp(np.arange(1920),[0,1010,1230,1440,1690,1919],[1,1,.48,.28,.31,.60]))
shade=np.repeat(np.broadcast_to(shade[:,None],(1920,1080))[:,:,None],3,axis=2)
rects={'Par':None,'Nära':(83,188,918),'Fia':(486,248,594),'Ingrid':(486,248,594),'I':(513,248,558),'Emma':(0,313,603),'E':(62,382,522),'Pek':(0,259,603),'Hand':(0,281,567),'Ryck':(480,226,594)}
def render(n):
 idx=shot(n);age=n-starts[idx]
 typ=shots[idx];name=reactions.get(typ,typ)
 n=source(n);t=n/24
 if name=='Svart':return np.zeros((1920,1080,3),'uint8')
 if name=='Gata':return street(n)
 if name in ['Axel','Du','Intill','Skratt']:
  k=min(95,age+4) if name=='Axel' else min(95,63+age if name=='Du' else 95)
  v,a=gesture(5,k,n)
  b=asset_cache('room')[:,:,:3].copy()
  # Stay on the shoulder. Crop above both wrists on the landscape take.
  z=2.49 if name=='Axel' else 2.68 if name in ['Du','Intill'] else 2.94
  # Two catches of breath and a softer release, keeping both silhouettes in contact.
  jump=round(np.interp(age,[0,2,4,7,10,12,15,19,23,26,30,36,41],[0,-4,-19,1,3,-10,-16,1,0,-8,-1,1,0])) if name=='Skratt' else 0
  mat=np.float32([[z,0,540-(650 if name=='Axel' else 685)*z],[0,z,round(1920-z*579)+jump]])
  # Crop at the sleeves, above the tabletop.
  v=cv.warpAffine(v,mat,(1080,1920),flags=cv.INTER_CUBIC)
  a=cv.warpAffine(a,mat,(1080,1920))
  paste(b,v,0,0,a)
  return finish(b)
 solo=1 if name in ['Emma','E','Pek','Hand'] else 2 if name in ['I','Ingrid','Fia','Ryck'] else 0
 hand=19.5<=t<40.9
 lit='lit' if 3.3<=t<19.5 or t>=122.79 else 'dark'
 il='lit' if t>=116.18 else 'dark'
 use_palm=resting(t) and solo!=2
 b=(new_desk if use_palm else interior)(hand,solo,lit,il).copy()
 for j in [0,1]:
  if solo==2-j:continue
  if name=='Pek':
   k=min(32,max(0,5+n-round(65.16*24)))
   v,a=gesture(1,k,n)
  elif name=='Hand':
   k=min(71,age+8)
   v,a=gesture(3,k,n)
  elif name=='Ryck':
   k=age+7
   v,a=gesture(2,k,n)
  elif j and name=='Nära' and 128<=t<129.5:
   k=min(24,age+4)
   v,a=gesture(4,k,n)
   f,fa=rest
   mask=np.broadcast_to(clamp((np.arange(1152)[:,None]-695)/54),(1152,648)).copy()
   v=blend(v,f,mask);a=blend(a,fa,mask)
  elif not j and use_palm:v,a=relaxed(*act(n,0))
  else:v,a=performer(j,hand,*acting(n,j))
  paste(b,v,475 if j else -35,244,a)
 rect=rects[name]
 if name in ['Pek','Hand','Ryck']:rect={'Pek':(63,204,549),'Hand':(32,295,513),'Ryck':(482,245,522)}[name]
 b=finish(b,rect)

 return b
def sub(b,n):
 i=cue(source(n))
 if len(rows[i])>3:
  name=shots[shot(n)]
  paste(b,asset_cache('text/sub'+str(i)),0,1490 if name in ['Du','Intill','Skratt'] else 1410 if name in ['Par','Nära','Gata'] else 1347)
 return letter(b,n)
if __name__=='__main__':
 if 'samples' in sys.argv:
  tt=[float(x) for x in sys.argv[3:]]
  for t in tt:
   n=new(round(t*24));a=sub(render(n),n)
   cv.imwrite(str(temp/('film%.2f.jpg'%t)),a,[1,96])
  while len(tt)%4:tt.append(tt[-1])
  thumbs=[cv.resize(read(temp/('film%.2f.jpg'%t)),(270,480),interpolation=cv.INTER_AREA) for t in tt]
  cv.imwrite(str(temp/'edit.jpg'),np.vstack([np.hstack(thumbs[i:i+4]) for i in range(0,len(tt),4)]),[1,94])
