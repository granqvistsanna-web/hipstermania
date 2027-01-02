"""Regi 6. Två små nedslag i den belysta gatstenen. Det enda som rör sig
i bilden utöver B5:s väder och hunden är själva vattnet. Rita aldrig på figurerna.
"""
from gata_v15a import *
import math
XLEFT,YTOP=345,1150
PWIDTH,PHEIGHT=512,385
YY,XX=np.ogrid[YTOP:YTOP+PHEIGHT,XLEFT:XLEFT+PWIDTH]
YY=YY.astype('f')
XX=XX.astype('f')
@lru_cache(1)
def stonebed():
 dry=place()[YTOP:YTOP+PHEIGHT,XLEFT:XLEFT+PWIDTH]
 lum=cv.cvtColor(dry,cv.COLOR_BGR2GRAY).astype('f')
 rng=np.random.default_rng(63223)
 q=cv.resize(rng.standard_normal((86,88),dtype='f'),(PWIDTH,PHEIGHT),interpolation=cv.INTER_CUBIC)
 # Ljus från kuren och fönstren. Små skarvar i stenplattorna bryter upp vattenfilmen.
 rough=.52+.26*ease((lum-60)/80)+q*.115
 edge=1757.-.439*XX
 floor=rough*ease((edge-YY)/7)*ease((YY-1394)/11)
 alpha=cv.imread(str(v.space/'gatapar.png'),-1)[YTOP:YTOP+PHEIGHT,XLEFT:XLEFT+PWIDTH,3]
 cover=cv.dilate(np.uint8(alpha>0),np.ones((9,9),'uint8'))
 cover[(YY>=1316)&(YY<=1389)&(XX>=665)&(XX<=726)]=1
 return floor,1.-cover.astype('f'),q
def rainline(spot,f,x,y,z,fade,first):
 # Jämnt snett vinddrag och tyngdacceleration, 112 bildpunkter/m.
 g=9.81*112./(24**2)
 top=(1165 if first else 1145)
 duration=np.sqrt(2*(y-top)/g)
 a=f+duration
 if not -.2<=a<duration:return
 a=max(float(a),0.)
 vx=1.28 if first else .94
 xx=x+.5*vx*(duration-a)*(1+a/duration)
 height=top+.5*g*a*a
 vy=g*a
 glow=fade if first else fade*ease((height-1419)/16)
 if glow<=0:return
 # Integrerad exponering. Över taket och under stenen är alfan noll.
 width=1.30*z
 long=max(2.6,.24*vy)
 val=(XX-xx)+(YY-height)*vx/max(7,vy)
 local=gaussian(val/width)*gaussian((YY-height)/long)
 spot+=local*glow
def hit(p,k,x,y,t,z,mag,seed,first=False):
 a=float(k-t)
 if not -19<=a<=27:return
 floor,protect,q=stonebed()
 wet=np.zeros((PHEIGHT,PWIDTH),'f')
 if a<0:rainline(wet,a,x,y,z,.85,first)
 else:
  dx=(XX-x)
  # Bildvinkeln mot vattenytan vid kanten av perrongen är flack.
  dy=(YY-y+.023*dx-.64*q)/.212
  rr=np.sqrt((dx*dx+dy*dy))+.001
  # Två dispersiva kapillärvågor. Ljuset kommer bakifrån och skuggorna ligger
  # på var sin sida om vattenkammen. Håll riktningen och låt topparna dö ut.
  field=np.zeros_like(wet)
  for late,velocity,strength in ((0,3.8,1.),(3.2,2.77,.57)):
   age=a-late
   if age<0:continue
   radius=z*(6+velocity*age/(1+.0125*age))
   phase=(rr-radius)/(3.92+.135*age)
   strength*=np.exp(-.068*age)*(1.-ease((a-20)/7))
   crest=gaussian(phase+.48)
   back=gaussian(phase-1.10)
   tilt=-dy/rr
   light=(.95*crest-.84*back)*tilt
   field+=strength*(light*1.41+.36*crest)*(.44+.61*abs(tilt))
  wet+=floor*field
  # De små sekundärdropparna skjuts ur nedslaget och återvänder till underlaget.
  rand=np.random.default_rng(seed)
  if a<=8:
   for _ in range(7):
    vx=rand.uniform(-2.8,2.8)*z
    vz=rand.uniform(1.7,6.8)*z
    flight=vz*a-.954*a*a
    if flight<0:continue
    light=gaussian((dx-vx*a)/1.47)*gaussian((YY-y+flight)/2.07)
    wet+=light*(.74+.18*rand.random())
  wet+=gaussian(dx/7)*gaussian((YY-y)/3.3)*np.exp(-a*.87)
 wet*=protect*mag
 # Skugga i vågens läsida. Ingen ändring av färg eller korn i någon figur.
 tile=p[YTOP:YTOP+PHEIGHT,XLEFT:XLEFT+PWIDTH].astype('f')
 amt=wet[:,:,None]
 tile=tile*(1.+.42*np.minimum(0.,amt))+(255-tile)*np.minimum(.94,np.maximum(0.,amt))*np.float32([.53,.81,.98])
 p[YTOP:YTOP+PHEIGHT,XLEFT:XLEFT+PWIDTH]=byte(tile)
def scene(n,k,t):
 assert n==0 and t is None
 p=street(k)
 hit(p,k,739,1410,15,.9,.9,630,True)
 hit(p,k,510,1457,33,1.14,1.19,6388)
 return weather(p,k,t)
if __name__=='__main__':render('prov/v17/00.mp4',0,60,scene,14)
