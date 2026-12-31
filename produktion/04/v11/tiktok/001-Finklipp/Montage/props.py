"""Rekvisita. Lokala ledpunkter i ursprungsrutan. Teckna i utgående upplösning."""
from functools import lru_cache
import vaska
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
  # Avlägsna den vita kanten på referensbilden längs tubens nederkant.
  outside=(cv.inRange(v,(121,127,117),(255,255,255)))>0
  yy,xx=np.indices(m.shape)
  m[outside & (yy>80) & ((xx<38)|(xx>w-38)|(yy>h-32))]=0
  m=cv.morphologyEx(m,cv.MORPH_CLOSE,np.ones((3,3),'uint8'))
  m[80:]=cv.erode(m[80:],np.ones((4,4),'uint8'))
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

from kortgrepp import measured
card_tracks={}
def prepare(k,t,z,alpha,c):
 if k not in ('T25','T26','T27','T29','T32','T33','T36'):return
 if k=='T25':
  if t<23:return
  x,y,a=vaska.rig(t)
  w,h=26.38,48.88;kind='balm'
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
  if k=='T36':
   # Den andra stora röda ytan är tröjan. Den får aldrig bli ett andra kort.
   x,y,w,h,a=216.2,208.3,39.4,24.8,-17.8
  if k=='T26':w,h=58,39
  if k in ('T32','T33','T29'):
   w,h=80.5,50
   x,y,a=measured[k,t]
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
  if len(card_tracks)>40:del card_tracks[next(iter(card_tracks))]
 if k=='T25' and t>=36:mask[:]=0
 stamp(orig,kind,x*2,y*2,2*w,2*h,a,mask)

 c[:]=orig[:,:,:3];alpha[:]=1-orig[:,:,3].astype('float32')/255

def handoff(z,t,scale,dx,dy):
 # Följ överkanten under hela överlämningen. Bygg fingerskiktet från samma tagning.
 b,g,r=cv.split(z.astype('int16'))
 mx=np.nonzero((g[140:160]<39)&(r[140:160]<38))[1]
 x=np.median(mx)/2-16.5
 mask=skin(z)
 # Inga delar av Flow-burkens etikett ska ligga kvar i bakgrunden.
 yy,xx=np.indices(g.shape)
 inside=(xx>(x-53)*2)&(xx<(x+53)*2)&(yy>109)&(yy<633)
 return x,mask,inside

def cans(im,j,placed,view=(1,.5,.5)):
 if j!=placed.get('j'):return
 sc,dx,dy=placed['screen'];sc*=1.5;dx*=1.5;dy*=1.5
 tag=placed['key'],placed['t']
 if tag[0] in ('T09','T39','T45'):
  import burkar
  zoom,u,v=view
  if tag[0]=='T45':
   for which,k,t,a,b,c,z in placed['skal']:
    burkar.draw(im,k,t,a*1.5*zoom,b*1.5*zoom+(1-zoom)*u*1080,c*1.5*zoom+(1-zoom)*v*1920,z,stamp,which)
  else:burkar.draw(im,*tag,sc*zoom,dx*zoom+(1-zoom)*u*1080,dy*zoom+(1-zoom)*v*1920,placed['cel'],stamp)
 if tag in card_tracks:
  zoom,u,v=view
  sc*=zoom;dx=dx*zoom+(1-zoom)*u*1080;dy=dy*zoom+(1-zoom)*v*1920
  x,y,w,h,a,front=card_tracks[tag]
  m=cv.warpAffine(front,np.float32([[sc/2,0,dx],[0,sc/2,dy]]),(1080,1920))
  m=cv.GaussianBlur(m,(5,5),1.0).astype('float32')/255
  ex=min(1080,max(0,round(placed['edge']*1.5*zoom+(1-zoom)*u*1080)))
  m[:,ex:]=1
  stamp(im,'card',dx+sc*x,dy+sc*y,sc*w,sc*h,a,m)
  if placed['key'] in ('T29','T32','T33') and 3737<=j<4117:
   # Tät kontaktskugga på kortet, strax före den målade dörrlisten.
   u=radians(a);px=dx+sc*x;py=dy+sc*y
   top=max(0,round(py-57*sc));bot=min(1920,round(py+57*sc))
   l=max(0,ex-round(6.6*sc))
   if bot>top and ex>l:
    yy,xx=np.mgrid[top:bot,l:ex].astype('float32')
    X=xx-px;Y=yy-py
    dist=np.maximum(np.abs(X*cos(u)+Y*sin(u))-.5*w*sc,np.abs(Y*cos(u)-X*sin(u))-.5*h*sc)
    mark=np.clip(.5-dist/2,0,1)*np.exp(-(ex-xx)/max(1,1.8*sc))
    part=im[top:bot,l:ex]
    part[:]=part*(1-np.float32([.34,.53,.52])*mark[:,:,None])

 if placed['key']=='T24':
  vaska.beer(im,sc,dx,dy,stamp)
 elif placed['key']=='T25':
  zoom,u,v=view
  if 3473>j or j>=3501:vaska.jacketbeer(im,placed['t'],sc,dx,dy,stamp)
  vaska.lip(im,placed['t'],sc*zoom,dx*zoom+(1-zoom)*u*1080,dy*zoom+(1-zoom)*v*1920,stamp)
 elif placed['key']=='T28':
  x,mask=placed['hand']
  m=cv.warpAffine(mask,np.float32([[sc/2,0,dx],[0,sc/2,dy]]),(1080,1920))
  stamp(im,'slots',dx+sc*x,dy+sc*75,96*sc,203*sc,0,m)
 elif placed['key']=='T34':
  mask=placed['mask'].copy()
  mask[:425]=0
  m=cv.warpAffine(mask,np.float32([[sc/2,0,dx],[0,sc/2,dy]]),(1080,1920))
  shift=np.interp(placed['t'],[0,16,24,32,40,72,80,88,95],[0,0,2,7,10,10,7,2,0])
  for x,y,a in [(151.5+shift,177.8,.6),(214.7+shift*.85,177.8,-.5)]:
   stamp(im,'slots',dx+x*sc,dy+y*sc,35.1*sc,68.3*sc,a,m)
