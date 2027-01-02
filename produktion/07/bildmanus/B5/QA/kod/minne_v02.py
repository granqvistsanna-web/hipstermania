"""Prov till återblick på seminariet, rekvisita i fast kamera.
Själva adaptern glider med konstant friktion. Vinkeln på varje kabelbit
fjädrar tillbaka till vilokurvan med samma längd och förskjuten fas.
"""
from film import *
from math import cos,sin,pi,exp,atan2
from omtag import translate,join
source=QA/'prov/Ide-seminarium-v01'
SEAT,STOP=705,760
def tex(name):
 q=cv.imread(str(source/name),-1)
 assert q is not None
 return q
@lru_cache(1)
def props():
 base=cv.resize(cv.imread(str(QA/'prov/Ide-seminarium-v02/bord.png'),-1)[:,:,:3],(W,H),interpolation=cv.INTER_AREA)
 # Samma kvällsvärme i skuggorna som i 004. Lugnare detaljplan bakom bordets mitt.
 defocus=np.float32(np.maximum(ease((762-Y)/600),.48*ease((Y-1502)/330)))
 wt=np.broadcast_to(defocus,(H,W)).copy()
 base=cv.blendLinear(base,cv.GaussianBlur(base,(0,0),2.65),1-wt,wt)
 charge,tip=(cv.cvtColor(tex(k),cv.COLOR_RGBA2mRGBA) for k in ('laddare.png','kontakt.png'))
 rng=np.random.default_rng(7464)
 grain=rng.standard_normal((H,W),dtype='f')
 height=cv.GaussianBlur(grain,(0,0),1.37)
 mid=cv.GaussianBlur(grain,(0,0),4.6)
 grain=grain*3.1+height*12+mid*26
 mottle=cv.resize(rng.standard_normal((82,48),dtype='f'),(W,H),interpolation=cv.INTER_CUBIC)
 grain+=mottle*1.35
 return base,charge,tip,grain
def rot(t):
 return np.float32([[cos(t),-sin(t)],[sin(t),cos(t)]])
def brick(f):
 # Rätlinjig ansats från höger, 15,8 rutor till stillastående.
 t=float(sat((f-725)/15.8))
 s=1-(1-t)**2
 angle=(-19+33*(1-(1-t)**2.4))*pi/180
 return np.float32([1397-904*s,847+208*s]),angle
def flex(f,p,angle):
 joint=p+rot(angle)@np.float32([149,89])
 n=29;step=345./n
 # Arc-längd per segment. Dämpad återgång efter vänsterrörelsen
 # går ut mot metallkontakten, där massan är som störst.
 v=np.linspace(0,1,n)
 phi=(14+54*np.sin(v*2*pi-.38)-23*v)*pi/180
 accel=np.maximum(f-730.1-v*5.8,0.)
 response=1.-np.exp(-.288*accel)*(np.cos(.358*accel)+.806*np.sin(.358*accel))
 phi=angle+(phi+14*pi/180-angle)*response+np.sin(2.4*pi*v)*.094*(1-response)
 chain=np.cumsum(np.column_stack([np.cos(phi),np.sin(phi)])*step,axis=0)
 return np.vstack([joint,chain+joint]),phi[-1]
def matrix(p,angle,center):
 m=np.column_stack([rot(angle)*.5,p]).astype('f')
 return join(m,translate(-center[0]*2,-center[1]*2))
def item(page,image,mat,dx,dy,shade,amount,grain,rough):
 # Räkna i föremålets omedelbara närhet. Ett mjukt kast och ett kort kontaktmörker.
 h,w=image.shape[:2]
 corners=np.float32([[0,0,1],[w,0,1],[w,h,1],[0,h,1]])@mat.T
 a,b0=np.floor(corners.min(0)).astype(int)
 u,v0=np.ceil(corners.max(0)).astype(int)
 a,b0=max(int(a)-71,0),max(int(b0)-55,0)
 u,v0=min(W,int(u)+78),min(H,int(v0)+85)
 if a>=u or b0>=v0:return
 page=page[b0:v0,a:u]
 M=join(translate(-a,-b0),mat)
 lay=cv.warpAffine(image,M,(u-a,v0-b0),flags=cv.INTER_CUBIC)
 mask=lay[:,:,3].astype('f')/255.
 for r,scale,k in [(shade,1.,amount),(shade*.35,.27,amount*.79)]:
  sh=cv.warpAffine(mask,translate(dx*scale,dy*scale),(u-a,v0-b0),flags=cv.INTER_LINEAR)
  opacity=cv.GaussianBlur(sh,(0,0),r)*k
  page[:]=byte(page.astype('f')+(np.float32([30,13,39])-page)*opacity[:,:,None])
 pert=grain[b0:v0,a:u]*rough
 page[:]=byte((1.-mask[:,:,None])*page+lay[:,:,:3]+(pert*mask)[:,:,None])
def tail(page,points):
 x0=max(0,int(np.min(points[:,0]))-60)
 y0=max(0,int(np.min(points[:,1]))-60)
 x1=min(W,int(np.max(points[:,0]))+65)
 y1=min(H,int(np.max(points[:,1]))+65)
 if x0>=x1 or y0>=y1:return
 p=page[y0:y1,x0:x1];q=points-np.float32([x0,y0])
 def path(off):return np.int32(np.rint((q+off)*16))
 sh=np.zeros(p.shape[:2],'uint8')
 cv.polylines(sh,[path((6,12))],False,255,19,cv.LINE_AA,4)
 dark=cv.GaussianBlur(sh.astype('f')/255,(0,0),7.4)*.43
 p[:]=byte(p.astype('f')+(np.float32([36,14,44])-p)*dark[:,:,None])
 for off,wide,col in [((1,2),16,(121,142,163)),((0,0),15,(181,202,220)),((0,-1),12,(202,220,238)),((-1,-3),6,(222,236,248))]:
  cv.polylines(p,[path(off)],False,col,wide,cv.LINE_AA,4)
def assemble(f):
 base,adapt,plug,g=props()
 p=base.copy()
 if f<724.5:return p
 center,ang=brick(f);chain,endangle=flex(f,center,ang)
 tail(p,chain)
 item(p,plug,matrix(chain[-1],endangle,(42,72)),6,11,6.1,.42,g,.08)
 item(p,adapt,matrix(center,ang,(350,255)),22,33,17,.53,g,.06)
 return p
@lru_cache(4)
def still(k):
 base,c,t,g=props()
 if k<=725:photo=base
 elif k<=750:
  # Kort slutarvinkel. Sampla i så täta delsteg att stiften har
  # ett sammanhängande streck också när paketet kommer in genom kanten.
  n=max(3,round(16-1.42*(k-726)))
  if n%2==0:n+=1
  # Räcker att integrera området som innehåller rörlig rekvisita.
  stack=np.zeros((930,1080,3),'f')
  for phase in np.linspace(-.149,.149,n):
   stack+=assemble(k+phase)[617:1547]
  photo=base.copy()
  photo[617:1547]=byte(stack/n)
 else:photo=assemble(k)
 # Mjukt djup i bortre delen. Tryckets fläckar och fibrer ligger stilla.
 q=cv.GaussianBlur(photo,(0,0),.86)
 h=cv.cvtColor(q,cv.COLOR_BGR2GRAY).astype('f')/255
 noise=g*(.72+.21*np.sin(h*pi))*(1-.38*ease((h-.69)/.22))+.74
 return byte(q.astype('f')+noise[:,:,None])
def shot(k,t):
 pic=still(min(757,max(725,k))).copy()
 if t is not None:pic[:440]=cv.blendLinear(t[0],pic[:440],t[1],t[2])
 return pic
def sketches(tag):
 for k in (709,724,729,732,735,740,744,749,756):
  n,t=cue(k)
  assert n==4
  p=shot(k,t)
  cv.imwrite(str(out('kontroll/'+tag+'-%04d.png'%k)),p)
  center,ang=brick(k);chain,endangle=flex(k,center,ang)
  print(k,center.round(1),chain[-1].round(1),round(endangle*180/pi,1),flush=True)
if __name__=='__main__':sketches('minne02')
