"""Ingrids två guldörhängen. Samma färgsteg och korta reflexer som i 002.

Utsnitten anges i den textade B-filmens rutor. ringar.tsv innehåller
den första rutan för varje hållning eller en egen rad per rörlig ruta.
Centrum och båda axlarna mättes mot silverbågarna i 003 med OpenCV ECC.
Källorna är High-five-bred/Kod/ingrid.py och 05/helfilm-flow/tempo/kontur.js.
Efter repliken följer centrum och bågar huvudets vridning från axel.heads.
"""
from pathlib import Path
from timing import AXEL,BLACK
import numpy as np, cv2 as cv
from scipy.interpolate import PchipInterpolator
from functools import lru_cache
def clamp(x):return np.clip(x,0.,1.)
def ease(x):
 a=clamp(x);return a*a*(3-2*a)
def span(x,a,b):return ease((x-a)/(b-a))
def original(x,y,spec):
 # Samma ellipser och klippkurva bakom örsnibben som i porträttriggen.
 mx,my,ang,rx,ry=spec
 c,s=np.cos(ang),np.sin(ang)
 U=(x-mx)*c+(y-my)*s; V=-(x-mx)*s+(y-my)*c
 u=U/rx;v=V/ry
 phase=np.arctan2(v,u)
 d=(np.hypot(u,v)-1)*np.hypot(rx*np.cos(phase),ry*np.sin(phase))
 k1,k2=-1.05,3.94
 cap=np.minimum(*[np.hypot(U-rx*np.cos(t),V-ry*np.sin(t)) for t in (k1,k2)])
 part=(phase-k1)%(2*np.pi)<k2-k1
 dist=np.where(part,np.minimum(np.abs(d),cap),cap)
 clip=PchipInterpolator([-31,-24,-20,-14,-7,4,12,22,29],[9,1,0,.4,.2,-3,-7,-15,-24])(x)
 back=np.where(U<0,clamp((y-clip+.9)/1.8),1)
 return u,v,phase,d,dist,cap,back
specs=[(11.25,-6,-.30,8.3,13.4),(-10,3,-.17,8.55,13)]
g=4
T=128
frames_in_scene=[
 (58,167),(209,251),(251,274),(352,415),(514,564),
 (587,665),(773,896),(896,941),(941,1021),(1077,1159),
 (1159,1240),(1240,1271),(1394,1433),(1529,1546),(1622,1677),
 (1772,1840),(1898,1933),(2019,2054),(2139,2176),(2186,2246),
 (2323,2366),(2453,2509),(2509,2533),(2590,2637),(2637,2673),
 (2729,2765),(2817,2891),(2930,2955),(2955,3044),(3161,AXEL),(AXEL,BLACK),
]
visible=frozenset(i for a,b in frames_in_scene for i in range(a,b))

lines=np.loadtxt(Path(__file__).with_name('ringar.tsv'))
assert np.all(np.diff(lines[:,0])>0)
assert all(a in lines[:,0] for a,b in frames_in_scene)
def pose(n):
 if n not in visible:raise ValueError(n)
 return lines[np.searchsorted(lines[:,0],n,side='right')-1,1:]
def rgb(hexstring):return np.float32(list(bytes.fromhex(hexstring)))
def gradient(t):
 stops=np.stack([rgb(s) for s in ('ffe9b5','d39141','ffe5a0','ecb15c')])
 a=clamp(t)*3
 return np.stack([np.interp(a,np.arange(4),col) for col in stops.T],-1)
def mix(a,b,x):
 return a+(b-a)*x[...,None]
def add(dest,col,m):
 dest[:,:,:3]=mix(dest[:,:,:3],col,m)
 dest[:,:,3]+=m*(1-dest[:,:,3])
@lru_cache(None)
def artwork():
 y,x=np.mgrid[-T:T,-T:T].astype('f')/g
 layer=np.zeros((*x.shape,4),'f')
 for spec in specs:
  u,v,phase,d,dist,cap,back=original(x,y,spec)
  # Färgstegen och de två blänken från ringarT i 002.
  a=(phase+1.05)%(2*np.pi)-1.05
  c=gradient(((4.6*u+4)*5+(6+v*7)*13)/194)
  # Den varma lokalen i 003 lämnar de ljusaste delarna av guldet något mattare.
  c=c*[.954,.987,.964]+[.4,1.,2.]
  c-=np.exp(-((v+.48)/.32)**2)[...,None]*[6.,16.,12.]
  c=mix(c,rgb('f8eab1'),span(cap,3.45,1.7)*(u>0))
  spec1=span(a,-1.05,-.91)*span(a,-.37,-.51)
  spec2=span(a,1.62,1.81)*span(a,2.48,2.29)
  refl=span(abs(d+.54),1.32,.68)*np.maximum(spec1,spec2)
  c=mix(c,rgb('fdf5d0'),refl*.96)
  # Ett smalt, matt tryck vid guldkanten.
  c=mix(c,rgb('b87b39'),span(abs(d),1.45,2.48)*.24*(1-refl))
  edge=span(dist,4.56,3.14)*back
  add(layer,rgb('82432a'),edge*.57)
  add(layer,c,span(dist,3.06,2.10)*back)
 return layer
@lru_cache(40)
def sprite(values):
 cx,cy,*vals=values
 M=np.float64(vals).reshape(2,2)
 l,t=round(cx/2)*2-70, round(cy/2)*2-68
 # Rasterisera i dubbla mått. Hantera färgplanen med alfan före nedsampling.
 A=M*(2/g);b=np.float64([(cx-l)*2+.5,(cy-t)*2+.5])-A@[T,T]
 mat=np.column_stack([A,b])
 q=cv.warpAffine(artwork(),mat,(280,272),flags=cv.INTER_CUBIC)
 q=cv.GaussianBlur(q,(5,5),.73)
 q=cv.resize(q,(140,136),interpolation=cv.INTER_AREA)
 al=clamp(q[:,:,3])
 r,g0,b=cv.split(q[:,:,:3])
 y=.2126*r+.7152*g0+.0722*b
 layers=[16*al+219/255*y,128*al+112/255*(b-y)/.9278,128*al+112/255*(r-y)/.7874]
 planes=[]
 for j,color in enumerate(layers):
  def scale(src):return cv.resize(src,(70,68),interpolation=cv.INTER_AREA) if j else src
  planes.append((scale(al),scale(color)))
 return l,t,planes
def apply(n,pic):
 if n not in visible:return pic
 l,t,parts=sprite(tuple(pose(n)))
 for j,ch in enumerate([pic[:1920],pic[1920:2400].reshape(960,540),pic[2400:].reshape(960,540)]):
  k=2 if j else 1
  region=ch[t//k:(t+136)//k,l//k:(l+140)//k]
  alpha,draw=parts[j]
  region[:]=np.uint8(np.clip(np.rint(draw+(1-alpha)*region),0,255))
 return pic
