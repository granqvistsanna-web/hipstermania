from spel import *
import figurton
from tider import *
from scipy.interpolate import PchipInterpolator
import time, csv
# A cut can lead its line or stay on the listener. Dialogue follows text.txt independently.
cuts=[
(0,'Gata'),(3.292,'Par'),(7.25,'Emma'),(10,'Ingrid'),(12.15,'Nära'),(14.20,'Emma'),(17.45,'Par'),
(20.1,'Emma'),(24.55,'I'),(26.63,'E'),(27.92,'Nära'),(31.15,'Emma'),(35.9,'Ingrid'),(41.45,'Par'),
(43.32,'I'),(46.9,'Emma'),(49.25,'Ingrid'),(53.08,'Nära'),(56.7,'I'),(58.12,'Emma'),(62.49,'Ingrid'),
(65.14,'E'),(69.12,'Par'),(73.26,'Ingrid'),(75.54,'Emma'),(79.86,'Nära'),(82.13,'I'),(83.65,'Emma'),
(84.37,'Nära'),(86.86,'E'),(90.10,'I'),(92.07,'Emma'),(96.10,'Nära'),(98.20,'Ingrid'),(99.22,'Pek'),
(101.58,'I'),(103.54,'Par'),(105.05,'Hand'),(107.38,'Ingrid'),(108.93,'E'),(111.42,'Nära'),(114.88,'Emma'),
(117.13,'Nära'),(118.17,'Par'),(119.87,'Fem'),(120.92,'Par'),(121.88,'Emma'),(123.208,'Sms'),
(126.25,'E'),(127.17,'Nära'),(131.0,'Axel'),(134.83,'Intill'),(136.38,'Skratt'),(138.25,'Svart')]
# Klipp på Emmas tanke, håll kvar på Ingrid när hon lyssnar.
cuts=[(new(round(t*24))/24,name) for t,name in cuts if not 75.54<=t<82.13]
cuts=sorted(cuts+[(75.54,'Emma'),(79.50,'Nära'),(82.35,'E'),(84.75,'Ingrid'),
                  (86.21,'Emma'),(89.80,'Par'),(91.59,'E'),(94.46,'Nära')])
starts=[round(t*24) for t,_ in cuts]+[length]
shots=[name for _,name in cuts]
def shot(n):return bisect.bisect_right(starts,n)-1
def ease(t):
 u=max(0,min(1,t));return u*u*(3-2*u)
INGRID=np.array([-4.,-10.])
# I samtalsbilderna ligger huvud, hår, grepp och bågar stilla.
@lru_cache(maxsize=32)
def performer(j,hand,gaze,brow,mouth):
 v,a=[t.copy() for t in (emma if not j else held if hand else rest)]
 face=expression(j,gaze,brow,mouth)
 x,y=(312,387) if not j else (int((196 if hand else 194)+INGRID[0]),int(367+INGRID[1]))
 paste(v,face,x,y)
 return v,include(a,face,x,y)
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
 return cv.resize(v,(648,1152),interpolation=cv.INTER_AREA),cv.resize(a,(648,1152))
# Contact shadows from v2 with individually switchable telephone screens.
@lru_cache(None)
def interior(hand,solo,lit,il):
 b=desk(hand,solo)
 paste(b,asset_cache('kasse'),0,0)
 table=asset('table')
 b[1338:]=table[1338:,:,:3]
 paste(b,asset_cache('beer'),0,0)
 if lit not in ('held','buzz'):paste(b,asset_cache('cell0'+lit),0,0)
 if not hand and il!='buzz':paste(b,asset_cache('cell1'+il),0,0)
 return b
vmap=np.repeat(vign.astype('f')[:,:,None],3,axis=2)
noise=cv.merge([grain+2,grain,grain+1])
def finish(b,rect=None,level=1,mask=None):
 if rect:
  x,y,w=rect
  roi=np.s_[y:y+w*16//9,x:x+w]
 else:roi=np.s_[:,:]
 light=noise[roi]
 if mask is not None:
  # Samma utsnitt för motiv och täckning. Behåll färgbalansen även på huden.
  paper=grain[roi]*(1-mask[roi])
  light=cv.merge([paper+2,paper,paper+1])
 img=cv.addWeighted(cv.multiply(b[roi],vmap[roi],dtype=cv.CV_32F),level,light,1.,0,dtype=cv.CV_8U)
 if rect and rect[2]!=1080:return cv.resize(img,(1080,1920),interpolation=cv.INTER_CUBIC)
 return img
# Hand and head are from one painted pose. Only eyes, brow and mouth move.
def resting(t):
 return t<99.2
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
@lru_cache(None)
def reading():
 # The original cheek, glasses, resting arm, shoulder and hair stay locked.
 # Cross the sweater along its knit, replacing only the lifted forearm.
 v,a=[q.copy() for q in on_palm()]
 q,m=cel(code.parent/'bilder/Emma-mobil.png')
 y,x=np.ogrid[:1152,:648]
 gain=1.-.094*(((x-345)/400)**2)-.075*clamp((y-680)/420)
 cloth=clamp((185-q[:,:,2].astype('f'))/38)*clamp((y-612)/52)
 q=np.uint8(np.clip(q*gain[:,:,None]*[.982,.978,.986]+[3.,0.,3.],0,255))
 q=blend(q,cv.transform(q,np.float32([[.97,0,0,0],[0,.94,0,0],[0,0,.92,0]])),cloth)
 cut=clamp((x-401+34*clamp((y-858)/66))/19)*clamp((y-638)/19)
 limit=np.interp(np.arange(648),[0,421,425,431,441,459,474,486,498,514,525,545,647],[941,941,971,988,1001,1011,1016,1019,1018,1011,995,941,941])
 m*=smooth((y<limit).astype('f'),.7)
 v=blend(v,q,cut);a=blend(a,m,cut)
 # Rear case is visible in the gaps. The original paper fingers occlude it.
 p=asset_cache('emma-held');x0=385;y0=600
 area=v[y0:y0+240,x0:x0+150]
 tips=cv.inRange(area,(60,90,191),(181,205,255))
 tips[:53]=0;tips[:,:43]=0
 fg=smooth(tips.astype('f')/255,.55)
 alpha=p[:,:,3].astype('f')/255
 area[:]=blend(area,np.full_like(area,[32,10,26]),smooth(np.roll(alpha,(8,5),(0,1)),4)*.37*(1-fg))
 shade=smooth(np.roll(fg,(5,2),(0,1)),3)*.42
 area[:]=blend(area,np.uint8(p[:,:,:3]*(1-shade[:,:,None])),alpha*(1-fg))
 return v,include(a,p,x0,y0)
@lru_cache(maxsize=46)
def relaxed(g,brow,mouth,holding=False):
 v,a=[q.copy() for q in (reading() if holding else on_palm())]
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
 a=(reading() if lit=="held" else on_palm())[1]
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
@lru_cache(None)
def passer():
 # Mustaschens högervända profil. Lokala koordinater i modellbladets tredje vy.
 p=cv.imread(str(sheets/'biroller/sheets/04-Mustaschen.png'))[:454,760:1004]
 col=np.median(p[:12].reshape(-1,3),0)
 a=clamp((np.linalg.norm(p.astype('f')-col,axis=2)-32)/38)
 p=cv.addWeighted(p,.42,cv.medianBlur(p,3),.58,0)
 # Frilägg den främre ärmen längs sömmen. Fortsätt tyget under den.
 mask=np.zeros_like(a)
 cv.fillPoly(mask,[np.int32([(70,211),(78,202),(89,197),(101,197),(112,201),
  (122,211),(130,229),(132,253),(117,375),(128,424),(109,451),(78,444),
  (80,387),(68,373),(60,325),(60,271),(63,239)])],1)
 sleeve=smooth(mask,.85)*a
 coat=p.copy()
 coat[198:386,61:130]=cv.resize(p[238:349,77:111],(69,188))
 coat[367:373,61:130]=p[367:373,132:133]
 coat[386:,78:128]=p[390:391,134:135]
 # Låt ytterärmen passera framför jackan och den bortre bakom.
 return coat,a,p,sleeve
def passing(b,t):
 if not 3.86<=t<6.96:return
 coat,a,p,sleeve=passer()
 u=t-3.86
 phase=2*np.pi*u/1.10
 # En hel armsväng per två steg. Nacken tar upp en del av stegets höjd.
 swing=16*np.cos(phase)
 rise=9*np.cos(2*phase-.65)+1.4*np.sin(4*phase)
 body=np.zeros((454,340,3),'uint8')
 matte=np.zeros(body.shape[:2],'f')
 def arm(angle,back):
  mat=cv.getRotationMatrix2D((94,229),angle,1)
  mat[0,2]+=48+(34 if back else 0)
  alpha=cv.warpAffine(sleeve,mat,(340,454))
  layer=cv.warpAffine(p,mat,(340,454))
  if back:layer=cv.convertScaleAbs(layer,alpha=.72)
  paste(body,layer,0,0,alpha)
  np.maximum(matte,alpha,out=matte)
 arm(3-swing,True)
 paste(body,coat,48,0,a)
 np.maximum(matte[:,48:292],a,out=matte[:,48:292])
 arm(3+swing,False)
 # Ljus från pendlarna, samma skärpedjup som bänken. Bakom ryggstödet.
 x=round(-255+525*u+3*np.sin(phase))
 y=round(227+rise)
 warm=np.exp(-((x-424)/410)**2)
 grade=np.float32([[.64,0,0,13],[0,.61+.10*warm,0,6],[0,0,.60+.18*warm,16]])
 body=cv.transform(body,grade)
 body[matte==0]=0
 mtx=cv.getRotationMatrix2D((165,169),-1.6+.95*np.sin(phase),1.92)
 mtx[:,2]+=[155,156]
 # Filtrera färg och täckning tillsammans så att papperskanten förblir mörk.
 layer=smooth(cv.warpAffine(np.dstack((body,matte*255)),mtx,(640,870)),3.1)
 roi=b[:911]
 left=max(0,x-320);right=min(1080,x+320)
 if right<=left:return
 fg=layer[:911-y,left-x+320:right-x+320]
 bg=roi[y:,left:right]
 bg[:]=np.uint8(np.clip(fg[:,:,:3]+bg*(1-fg[:,:,3:]/255),0,255))
# Each stream has its own phase, drift and rise speed. Work in glass coordinates.
def fizz(b,t,toast=False):
 specs=[(78,2060,2.4,164),(988,2084,2.52,137)] if toast else [(126,1566,1.07,164),(937,1586,1.12,137)]
 for j,(cx,cy,s,h) in enumerate(specs):
  x0=max(0,int(cx-40*s)); x1=min(1080,int(cx+40*s))
  y0=int(cy-h*s);y1=min(1920,int(cy-19*s))
  mask=np.zeros((y1-y0,x1-x0),'uint8')
  for i in range(19):
   u=(i*.618+j*.29+t*(.214+.031*((i*11+j)%8)))%1
   x=cx+s*((-26,-11,11,26)[i%4]+3*np.sin(i*18+u*5)+1.8*np.sin(3*t+i))
   y=cy-s*(22+(h-40)*(.81*u+.19*u*u))
   r=(.89+.31*(i%4))*(.86+.25*u)*s
   val=int(min(1,u*7,(1-u)*7)*(95+19*(i%5)))
   cv.circle(mask,(round(16*(x-x0)),round(16*(y-y0))),round(16*r),val,-1,cv.LINE_AA,4)
  part=b[y0:y1,x0:x1]
  part[:]=blend(part,np.full_like(part,[177,237,255]),mask.astype('f')/255)
@lru_cache(None)
def phone(show):
 return finish(asset_cache('phone-first' if show=='first' else 'phone-text' if show else 'phone-clean')[:,:,:3])
reactions={'Sms':'Sms'}
def sms(n):return shots[shot(n)]=='Sms'
def message_phase(n):
 # Låt det första sms:et stå ensamt i 33 rutor innan nästa notis tonar in.
 return min(3,max(0,n-starts[shot(n)]-32))
def message_screen(n):
 phase=message_phase(n)
 if phase==0:return phone('first')
 if phase==3:return phone(True)
 return cv.addWeighted(phone('first'),1-phase/3,phone(True),phase/3,0)
def letter(b,n):return message_screen(n) if sms(n) else b
rects={'Par':None,'Nära':(83,188,918),'Fia':(486,248,594),'Ingrid':(486,248,594),'I':(513,248,558),'Emma':(0,313,603),'E':(62,382,522),'Pek':(0,259,603),'Hand':(0,281,567)}
@lru_cache(None)
def five_layers():
 p=read(code.parent/'bilder/Hander.png')
 # Two painted forearms in separate local coordinates. Only the sleeves
 # reach the edge of frame. Defocus the practical lights behind the hands.
 room=asset_cache('room')[:,:,:3]
 back=cv.resize(cv.GaussianBlur(room[:1424,140:941],(0,0),12),(1080,1920))
 return back,cv.resize(p[:,:768],(1140,1520),interpolation=cv.INTER_CUBIC),cv.resize(p[:,768:],(1140,1520),interpolation=cv.INTER_CUBIC)
# Avstånd från mötespunkten, höjd och vinkel vid handleden. Ljudet ligger på ruta 10.
slap=PchipInterpolator([-1,0,3,6,8,9,10,11,13,16,20,24],
 [[280,525,-12],[270,485,-11],[202,258,-7],[97,65,-3],[50,14,-1],[25,4,0],
  [-3,0,0],[-1,7,0],[32,33,-1],[105,123,-4],[220,367,-9],[288,605,-14]])(np.arange(-1,25))
def five(age,polish):
 mask=np.zeros_like(grain) if polish else None
 room,l,r=five_layers()
 b=room.copy()
 for j,part in enumerate([l,r]):
  # Ingrid kommer upp en ruta senare, de möts samtidigt och släpper direkt.
  delay=int(j and age<9)
  dist,drop,angle=slap[age+1-delay]
  if j and age>=12:drop+=(age-11)*4
  sign=1 if j else -1
  mat=cv.getRotationMatrix2D((178 if j else 961,878),-sign*angle,1)
  mat[:,2]+=[540+sign*(dist-36)-(0 if j else 1140),298+drop+79*j]
  hand=cv.warpAffine(part,mat,(1080,1920),flags=cv.INTER_CUBIC)
  if not j:left=hand
  elif 9<=age<=12:
   # En smal kontaktskugga skiljer handflatorna vid stöten.
   strip=np.s_[440:1260,420:650]
   contact=smooth(hand[strip][:,:,3].astype('f')/255,9)*left[strip][:,:,3]/255
   b[strip]=blend(b[strip],np.full_like(b[strip],[55,28,92]),contact*.48)
  if polish:
   hand[:,:,:3]=figurton.polished(hand[:,:,:3])
   figurton.cover(mask,hand[:,:,3].astype('f')/255,0,0)
  paste(b,hand,0,0)
 if polish:mask*=1-asset_cache('toast')[:,:,3].astype('f')/255
 paste(b,asset_cache('toast'),0,0)
 fizz(b,119.875+age/24,True)
 return finish(b,mask=mask)

def vibrate(b,t):
 # Två pulser i ljud.py per telefon. Flytta även kontaktskuggan.
 for j,at in enumerate([121.32,117.28]):
  u=t-at
  if not 0<=u<.62:continue
  frame=round(u*24)
  dx=[0,-3,3,-2,2,-1,0,0,2,-2,2,-1,1,0,0,0][frame]
  on=asset_cache(f'cell{j}lit')
  off=asset_cache(f'cell{j}dark')
  x,y,w,h=cv.boundingRect(on[:,:,3])
  area=np.s_[y:y+h,x:x+w]
  layer=cv.addWeighted(off[area],1-ease(u/.12),on[area],ease(u/.12),0)
  paste(b,layer,x+dx,y+round(dx*.4))
laugh=PchipInterpolator([0,2,4,8,11,15,18,21,24,28,31,34,40,44],
                        [0,-5,-16,2,-1,-12,1,0,-8,1,0,-4,0,0])(np.arange(45))
@lru_cache(maxsize=24)
def painted(fn,*args):
 v,a=fn(*args)
 v=figurton.polished(v)
 if fn is performer and not args[0]:figurton.neck(v,a)
 return v,a

def render(n,polish=figurton.polish):
 idx=shot(n);age=n-starts[idx]
 typ=shots[idx];name=reactions.get(typ,typ)
 t=source(n)/24
 if name=='Svart':return np.zeros((1920,1080,3),'uint8')
 if name=='Gata':return street(n)
 if name=='Fem':return five(age,polish)
 if name=='Sms':return phone(False)
 if name in ['Axel','Du','Intill','Skratt']:
  k=min(95,age+4) if name=='Axel' else 95
  v,a=gesture(5,k,n)
  if polish:v=figurton.neck(figurton.polished(v),a)
  b=asset_cache('room')[:,:,:3].copy()
  # Stay on the shoulder. Crop above both wrists on the landscape take.
  z=2.49 if name=='Axel' else 2.68 if name in ['Du','Intill'] else 2.94
  # Gemensam kontakt. Ingrids axel rycker först, Emmas skratt följer efter.
  jump=round(laugh[age]) if name=='Skratt' else 0
  mat=np.float32([[z,0,540-(650 if name=='Axel' else 685)*z],[0,z,round(1920-z*579)+jump]])
  # Crop at the sleeves, above the tabletop.
  v=cv.warpAffine(v,mat,(1080,1920),flags=cv.INTER_CUBIC)
  a=cv.warpAffine(a,mat,(1080,1920))
  paste(b,v,0,0,a)
  return finish(b,mask=a if polish else None)
 solo=1 if name in ['Emma','E','Pek','Hand'] else 2 if name in ['I','Ingrid','Fia'] else 0
 hand=49.25<=t<83.65
 holding=round(12.15*24)<=n<round(35.9*24)
 lit='held' if holding else 'buzz' if 0<=t-121.32<.62 else 'lit' if t>=121.32 else 'dark'
 if lit=='lit' and n>=starts[shots.index('Sms')] and (temp/'cell0bothlit.png').exists():lit='bothlit'
 il='buzz' if 0<=t-117.28<.62 else 'lit' if t>=117.28 else 'dark'
 use_palm=resting(t) and solo!=2
 b=(new_desk if use_palm else interior)(hand,solo,lit,il).copy()
 if 'buzz' in (lit,il):vibrate(b,t)
 if not solo:
  passing(b,t);fizz(b,n/24 if begin<=n<resume+extra else t)
 mask=np.zeros_like(grain) if polish else None
 for j in [0,1]:
  if solo==2-j:continue
  if name=='Pek':
   k=min(32,6+age)
   v,a=gesture(1,k,n)
  elif name=='Hand':
   k=min(71,age+8)
   v,a=gesture(3,k,n)
  else:
   fn,args=(relaxed,(*act(n,0),holding)) if not j and use_palm else (performer,(j,hand,*act(n,j)))
   v,a=painted(fn,*args) if polish else fn(*args)
  x=475 if j else -35
  if polish:
   if name in ('Pek','Hand'):v=figurton.neck(figurton.polished(v),a)
   figurton.cover(mask,a,x,244)
  paste(b,v,x,244,a)
 rect=rects[name]
 if name in ['Pek','Hand']:rect={'Pek':(35,179,576),'Hand':(32,295,513)}[name]
 b=finish(b,rect,mask=mask)

 return b
def sub(b,n):
 i=cue(n)
 if len(rows[i])>3:
  name=shots[shot(n)]
  paste(b,asset_cache('text/sub'+str(i)),0,1490 if name in ['Du','Intill','Skratt'] else 1410 if name in ['Par','Nära','Gata'] else 1347)
 return letter(b,n)
if __name__=='__main__':
 if 'samples' in sys.argv:
  tt=[float(x) for x in sys.argv[3:]]
  for t in tt:
   n=round(t*24);a=sub(render(n),n)
   cv.imwrite(str(temp/('film%.2f.jpg'%t)),a,[1,96])
  while len(tt)%4:tt.append(tt[-1])
  thumbs=[cv.resize(read(temp/('film%.2f.jpg'%t)),(270,480),interpolation=cv.INTER_AREA) for t in tt]
  cv.imwrite(str(temp/'edit.jpg'),np.vstack([np.hstack(thumbs[i:i+4]) for i in range(0,len(tt),4)]),[1,94])
