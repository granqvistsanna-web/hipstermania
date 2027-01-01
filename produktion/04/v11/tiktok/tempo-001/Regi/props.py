"""Rekvisita. Lokala ledpunkter i ursprungsrutan. Teckna i utgående upplösning."""
from functools import lru_cache
import numpy as np, cv2 as cv
from math import sin,cos,radians

@lru_cache(maxsize=3)
def sprite(name):
 v=cv.imread('ica-tryck.png' if name=='card' else name+'.png',-1)
 h,w=v.shape[:2]
 if name=='slots':
  # Glasyr, matt papper och ett lodrätt reflexband runt cylindern.
  x=np.arange(w,dtype=np.float32)/w
  light=.92+.14*np.exp(-((x-.27)/.10)**2)+.09*np.exp(-((x-.88)/.045)**2)-.18*(x-.5)**2
  p=v[:,:,:3]*light[None,:,None]
  p+=np.random.default_rng(42).normal(0,4.0,(h,w,1))
  v[:,:,:3]=p.clip(0,255)
 elif name=='card':
  v=cv.resize(v,(1600,1014),interpolation=cv.INTER_AREA)
  v[:,:,:3]=np.clip(v[:,:,:3]+np.random.default_rng(7).normal(0,6,(1014,1600,1)),0,255)
 else:
  v=v[:,:,:3];m=np.zeros((h,w),'uint8')
  cv.fillConvexPoly(m,np.int32([[20,45],[w-20,45],[w-20,h-19],[27,h-19]]),255)
  cv.ellipse(m,(w//2,h-21),(w//2-24,20),0,0,360,255,-1)
  cv.rectangle(m,(2,17),(w-3,60),255,-1)
  for y in (18,60):cv.ellipse(m,(w//2,y),(w//2-2,18),0,0,360,255,-1)
  v=np.dstack((v,m))
 v[:,:,:3]=cv.convertScaleAbs(v[:,:,:3],alpha=.91,beta=1)
 return v

def stamp(dst,kind,x,y,w,h,ang=0,front=None):
 art=sprite(kind)
 if kind=='card':
  art=cv.resize(art,(round(w*1.35),round(h*1.35)),interpolation=cv.INTER_AREA)
 u,v=art.shape[1],art.shape[0]
 if kind=='slots':
  # Referenspunkten är lockets centrum, bredd är burkens diameter.
  sx,sy=w/760,h/1600;px,py=440,220
  if w<300:
   # Filtrera trycket före minskning, så att bokstävernas tunna streck finns kvar.
   factor=max(.095,w*1.35/760)
   art=cv.resize(art,None,fx=factor,fy=factor,interpolation=cv.INTER_AREA)
   u,v=art.shape[1],art.shape[0]
   sx/=factor;sy/=factor;px*=factor;py*=factor
 else:sx,sy=w/u,h/v;px,py=u/2,v/2
 a=radians(ang);c,s=cos(a),sin(a)
 M=np.float32([[sx*c,-sy*s,x-px*sx*c+py*sy*s],[sx*s,sy*c,y-px*sx*s-py*sy*c]])
 corners=cv.transform(np.float32([[[0,0],[u,0],[0,v],[u,v]]]),M)[0]
 l,t=np.maximum(0,np.floor(corners.min(0)).astype(int)-3)
 r,b=np.minimum(dst.shape[1::-1],np.ceil(corners.max(0)).astype(int)+3)
 if r<=l or b<=t:return
 M[:,2]-=[l,t]
 img=cv.warpAffine(art,M,(r-l,b-t),flags=cv.INTER_CUBIC)
 alpha=img[:,:,3].astype('float32')/255
 if front is not None:alpha*=1-front[t:b,l:r]
 if kind=='card' and front is not None:
  shadow=cv.GaussianBlur(front[t:b,l:r],(15,15),3.3)
  img[:,:,:3]=img[:,:,:3]*(1-.36*shadow[:,:,None])
 d=dst[t:b,l:r,:3]
 d[:]=np.clip(d+(img[:,:,:3].astype('float32')-d)*alpha[:,:,None],0,255)
 if dst.shape[2]==4:
  dst[t:b,l:r,3]=np.maximum(dst[t:b,l:r,3],img[:,:,3])

def skin(z):
 b,g,r=cv.split(z[:,:,:3].astype('int16'))
 m=((r>138)&(g>65)&(r>g+47)&(g>b-8)&(r-g<163)&(g>r*.395)).astype('uint8')
 # Återskapa tunna veck i fingrarna.
 return cv.GaussianBlur(cv.morphologyEx(m,cv.MORPH_CLOSE,np.ones((7,7),np.uint8)).astype('float32'),(3,3),.65)

card_tracks={}
revision10=False
def prepare(k,t,z,alpha,c):
 if k not in ('T25','T26','T27','T29','T32','T33','T36'):return
 if k=='T25':
  if t<23:return
  keys=np.array([[22,78,402,-78],[24,77,398,-74],[26,75,391,-66],[28,73,381,-56],[30,73,368,-49],[32,73,356,-45],[34,74,343,-36],[36,76,331,-27],[38,80,319,-18],[40,83,309,-11],[42,85,304,-9],[44,85,304,-9],[46,86,300,-6],[48,89,291,0],[50,93,282,0],[52,98,271,11],[54,105,260,16],[56,113,250,23],[58,123,240,28],[60,133,230,35],[62,146,221,41],[64,158,213,51],[66,172,206,56],[68,186,199,59],[70,202,196,68],[72,217,191,69],[74,233,190,72],[76,249,189,83],[78,267,191,87],[80,281,192,90]])
  x,y,a=[np.interp(t,keys[:,0],v) for v in keys.T[1:]]
  x-=6*cos(radians(a));y-=6*sin(radians(a))
  w,h=26,48;a-=90;kind='balm'
 elif k=='T27':
  x=np.interp(t,[0,34,40,44,46,48,50,52,54,56,58,60,62,64,95],[278,278,281,281,284,291,299,310,321,331,340,346,351,352,352])
  y=np.interp(t,[0,42,53,60,95],[165,165,161,163,163])
  w,h=249,154;a=np.interp(t,[0,44,60],[-5.7,-5.7,-4.2]);kind='card'
 else:
  b,g,r=cv.split(z.astype('int16'))
  mask=((r>101)&(r>g*1.78)&(g<107)&(b<108)).astype('uint8')
  contours,_=cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
  (x,y),(w,h),a=cv.minAreaRect(max(contours,key=cv.contourArea))
  if h>w:w,h,a=h,w,a-90
  a=(a+90)%180-90
  x,y=x/2,y/2;w,h=w/2+2,h/2+2
  kind='card'
  if k=='T36':w,h=41,26
  if k=='T26':
   w,h=58,39
   # Det röda trycket försvinner bakom tummen. Håll fast vid det färdiga greppet.
   if revision10 and t>=41:x,y,a=311.3,265.2,-1.35
  if k in ('T32','T33','T29'):w,h=80.5,50
 orig=np.dstack([c,(1-alpha)*255]).astype('uint8')
 b0,g0,r0=cv.split(z.astype('int16'))
 m=((r0>178)&(g0>104)&(b0>72)&(g0>b0-8)&(r0-g0>32)&(r0-g0<124)).astype('uint8')
 m=cv.morphologyEx(m,cv.MORPH_OPEN,np.ones((4,4),'uint8'))
 contours=cv.findContours(m,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)[0]
 mask=np.zeros(m.shape,np.float32)
 for contour in contours:
  if cv.contourArea(contour)>(4800 if k=='T27' else 500):cv.drawContours(mask,[contour],-1,1,-1)
 if k=='T27':
  # Mellan tumspetsarna finns aldrig hud. Ignorera den ursprungliga textens konturer.
  mask[:,int(2*x-128):int(2*x+90)]=0
 if k in ('T32','T33','T29'):
  mask=cv.morphologyEx(mask,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(11,11)))
 mask=cv.GaussianBlur(mask,(5,5),.9)
 if k=='T25':
  # Klipp in fingrarna över den nedre delen av förpackningen.
  if t<=28:h=48*(t-20)/8
  if t<=29:mask[800:]=1
 if k in ('T26','T27','T29','T32','T33','T36'):
  card_tracks[k,t]=(x,y,w,h,a,cv.convertScaleAbs(mask,alpha=255))
  if len(card_tracks)>6:del card_tracks[next(iter(card_tracks))]
 if k=='T25' and t>=80:
  mask[:399,534:567]=0
 stamp(orig,kind,x*2,y*2,2*w,2*h,a,mask)
 c[:]=orig[:,:,:3];alpha[:]=1-orig[:,:,3].astype('float32')/255

def grip(mask):
 # Slut små hål längs fingervecken och runda trappsteg före uppskalning.
 closed=cv.morphologyEx(mask,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(7,7)))
 soft=cv.GaussianBlur(closed,(0,0),1.85)
 return np.clip((soft-.32)*2.85,0,1)

def handoff(z,t,scale,dx,dy):
 # Följ överkanten under hela överlämningen. Bygg fingerskiktet från samma tagning.
 b,g,r=cv.split(z.astype('int16'))
 mx=np.nonzero((g[140:160]<39)&(r[140:160]<38))[1]
 x=np.median(mx)/2-16.5
 mask=grip(skin(z))
 # Inga delar av Flow-burkens etikett ska ligga kvar i bakgrunden.
 yy,xx=np.indices(g.shape)
 inside=(xx>(x-53)*2)&(xx<(x+53)*2)&(yy>109)&(yy<633)
 return x,mask,inside

def cans(im,j,placed):
 if j!=placed.get('j'):return
 sc,dx,dy=placed['screen'];sc*=1.5;dx*=1.5;dy*=1.5
 tag=placed['key'],placed['t']
 if tag in card_tracks:
  x,y,w,h,a,front=card_tracks[tag]
  m=cv.warpAffine(front,np.float32([[sc/2,0,dx],[0,sc/2,dy]]),(1080,1920))
  m=cv.GaussianBlur(m,(5,5),1.0).astype('float32')/255
  m[:,round(placed['edge']*1.5):]=1
  stamp(im,'card',dx+sc*x,dy+sc*y,sc*w,sc*h,a,m)
 if placed['key']=='T25' and 3473<=j<3501:
  # Nytt avtryck efter den digitala inåkningen för läsbar etikett.
  zoom=2.50
  dx=zoom*dx+1080*(1-zoom)*.81;dy=zoom*dy+1920*(1-zoom)*.634;sc*=zoom
  x,y=dx+281*sc,dy+186*sc
  roi=placed['mask'].copy();roi[:392,535:568]=0
  m=skin(im)
  m[:int(y+sc*3)]=0
  m[:,int(x-4*sc):int(x+4*sc)]=0
  stamp(im,'balm',x,y,26.4*sc,48.5*sc,0,m)
 elif placed['key']=='T28':
  x,mask=placed['hand']
  m=cv.warpAffine(mask,np.float32([[sc/2,0,dx],[0,sc/2,dy]]),(1080,1920))
  stamp(im,'slots',dx+sc*x,dy+sc*75,96*sc,203*sc,0,m)
 elif placed['key']=='T34':
  mask=grip(placed['mask'])
  mask[:425]=0
  m=cv.warpAffine(mask,np.float32([[sc/2,0,dx],[0,sc/2,dy]]),(1080,1920))
  shift=np.interp(placed['t'],[0,16,24,32,40,72,80,88,95],[0,0,2,7,10,10,7,2,0])
  for x,y,a in [(151.5+shift,174.2,.6),(214.7+shift*.85,174.2,-.5)]:
   stamp(im,'slots',dx+x*sc,dy+y*sc,35.1*sc,72.0*sc,a,m)
