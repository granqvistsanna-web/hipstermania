"""Den sista tvåbilden. Låt Flow styra gesterna och riggen behålla sitt uttryck."""
import sys
import cv2 as cv
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import RBFInterpolator
from functools import lru_cache
from timing import AXEL,FLOW_IN,FLOW_OUT,BLACK,code,p,sp,Path,frames,planes
import ringar

# Punkter i fem/720p, från axelsöm till veck på de båda ärmarna.
# Sidomåttet avser de mittersta 800 kolumnerna i landskapsbilden.
def joints():
 path=next((p.parents[1]/'fem/720p').glob('Brunettes_leaning*720p.mp4'))
 cap=cv.VideoCapture(str(path))
 assert cap.isOpened() and cap.get(5)==24 and cap.get(7)==96
 pts=np.float32([(125,405),(166,431),(140,466),(168,546),(105,554),(189,358),
      (220,401),(264,391),(289,411),(302,430),(284,467),(308,549),(301,589),
      (470,402),(507,400),(550,443),(498,477),(557,385),(651,388),(655,462),
      (686,434),(727,526),(623,376),(525,463)])
 readings=[]
 for n in range(72):
  ok,img=cap.read()
  assert ok
  grey=cv.cvtColor(img[:,240:1040],cv.COLOR_BGR2GRAY)
  if n>0:
   pts,ok,_=cv.calcOpticalFlowPyrLK(last,grey,pts,None,winSize=(35,35),maxLevel=2)
   assert ok.all()
  last=grey
  readings.append(pts.copy())
 cap.release()
 coords=gaussian_filter1d(np.array(readings),1.75,axis=0,mode='nearest')
 return coords-coords[FLOW_IN]

def ease(u):
 u=np.clip(u,0.,1.)
 return u*u*(3.-2.*u)
def span(t,a,b):return ease((t-a)/(b-a))
def clamp(t):return np.clip(t,0.,1.)
def byte(t):return np.uint8(np.clip(np.rint(t),0,255))
def mix(a,b,u):
 return cv.blendLinear(a,b,1-u,u)
def rot(center,deg,shift):
 m=cv.getRotationMatrix2D(tuple(center),-deg,1.)
 m[:,2]+=np.array(shift)
 return m
def at(H,xy):
 return np.matmul(xy,H[:,:2].T)+H[:,2]
@lru_cache(None)
def layers():
 dst=Path('axel/lager.npz')
 if not dst.exists():
  sp.run([sys.executable,'-B',code/'axellager.py',dst.parent.absolute()],check=True)
 with np.load(dst) as z:return dict(z)
@lru_cache(None)
def shirts():return joints()
def heads(k):
 # Hårfästen lästa i montage.lean. Bildstorleken i närbilden avviker
 # mellan de två originalriggarna. Ingrids tinning får möta Emmas hjässa.
 x,y,r,u,z,d=layers()['flow'][k]
 pressure=span(k,14,43)
 settle=span(k,45,61)
 H=rot((436.,470.),r+1.6*pressure,[(x-536)*1.48+10*pressure+13*settle,
                                      (y-266)*1.47+6*pressure+7*settle])
 J=rot((290.,397.),d*.82,[(u-786)*1.14,(z-252)*1.08])
 return H,J

@lru_cache(None)
def grid(width,height):
 y,x=np.mgrid[:height,:width].astype('f')
 return x,y

def inverse(nodes,w,h):
 # Invers ledkarta för Emmas stickning. Tunna plåtsplines på ett
 # grovt nät, med en gemensam provtagning av tryck och täckning.
 a=np.asarray(nodes,dtype=np.float64)
 step=12
 x,y=grid(w//step,h//step)
 q=np.column_stack([x.ravel(),y.ravel()])*step+(step-1)/2.
 values=RBFInterpolator(a[:,:2]+a[:,2:],-a[:,2:],smoothing=115.)(q)
 uv=cv.resize(values.reshape(*x.shape,2).astype('f'),(w,h),interpolation=cv.INTER_CUBIC)
 return uv[:,:,0],uv[:,:,1]

def sample(col,alpha,x,y):
 m=cv.convertMaps(np.float32(x),np.float32(y),cv.CV_16SC2)
 out=cv.remap(col,*m,cv.INTER_CUBIC)
 a=cv.remap(alpha,*m,cv.INTER_LINEAR)
 return out,a

def emma_body(z,H,k):
 motion=shirts()[k]*span(k,7,14)
 # Nackens övre fäste följer huvudet. Krage och axlar följer
 # tröjans ribbor. Låt armbågarna ta upp förflyttningen före muddarna.
 nodes=[]
 for a,b,j,scale in [(178,675,0,1.42),(246,713,1,1.37),(204,777,2,1.12),
       (238,880,3,.40),(143,893,4,.32),(276,607,5,1.43),(321,676,6,1.44),
       (387,655,7,1.38),(419,679,8,1.37),(441,706,9,1.30),(421,756,10,1.13),
       (450,885,11,.48),(445,934,12,.1)]:
  nodes.append([a,b,*(scale*motion[j])])
 for x,y in [(309,590),(350,580),(389,589)]:
  nodes.append([x,y,*(at(H,[x,y])-[x,y])])
 for x in [80,152,213,278,339,400,474,546]:
  nodes.extend([[x,942,0,0],[x,983,0,0]])
 w,h=792,1152
 x,y=grid(w,h)
 du,dv=inverse(nodes,w,h)
 a=span(y,946,844)
 u=x+du*a;v=y+dv*a
 color,alpha=z['er'],z['ea']
 # Fästpunkten går strax in under håret. Den smala målade skuggan
 # följer med halsens överkant. Ingen extra skugga läggs ovanpå den.
 sy,sx=np.ogrid[:1152,:648]
 left=307.-.58*(sy-591)
 right=386.-.49*(sy-591)
 neck=span(sx-left,-.85,.85)*span(right-sx,-.85,.85)*span(sy,564,573)*span(sy,628,611)
 lower=span(sy-np.interp(sx,[0,254,293,319,350,380,421,648],[599,595,593,590,593,610,611,610]),-.5,1.)
 body=np.maximum(lower*alpha,neck)
 col=color.copy()
 for r in range(564,589):
  t0,t1=int(left[r,0])-3,int(right[r,0])+4
  col[r,t0:t1]=color[590,np.clip(np.arange(t0,t1),310,384)]
 return sample(col,body.astype('f'),u,v)

def emma_head(z,H,k):
 rgb=z['er'].copy()
 if k>=17:
  rgb[406:516,315:550]=z['ened' if k<19 else 'evila']
 # Glasögon, käke och ögon följer samma stela fäste. Bara topparna
 # på den bakre hårkanten dröjer efter pannan i slutet av rörelsen.
 sy,sx=np.ogrid[:1152,:648]
 line=np.interp(sx,[0,272,301,309,340,350,386,388,391,648],
                    [595,594,592,589,588,581,586,588,610,611])
 alpha=z['ea']*span(sy-line,1.,-.6)
 w,h=792,1152
 x,y=grid(w,h)
 a,b=cv.invertAffineTransform(H)
 u=x*a[0]+y*a[1]+a[2]
 v=x*b[0]+y*b[1]+b[2]
 drag=span(k,9,23)*span(k,43,29)-.32*span(k,37,44)*span(k,57,46)
 ends=span(v,412,591)*span(u,310,215)
 u+=ends*(8.4*drag)
 v-=ends*(3.3*drag)
 # Fortsätt underhåret bakom halsen. Det skymda partiet syns
 # när tröjans bakkant viker av från käkbenet.
 under=span(u,330,342)*span(u,409,403)*span(v,556,565)*span(v,608,606.3)
 back=sample(z['er'],np.ones_like(z['ea']),np.clip(397.+.39*(u-387.),395.,424.),np.clip(v,593.,605.))
 return sample(rgb,alpha.astype('f'),u,v), (back[0],under.astype('f'))

# Den övre delen av Ingrids jacka ligger på ett och samma axelplan.
# Följ västen och båda ärmarna i tagningen, utan punkter vid håret.
@lru_cache(None)
def shoulder_path():
 marks=shirts()[:,[14,15,16,19,20],0]
 carry=gaussian_filter1d(-np.median(marks,axis=1),2.,mode='nearest')
 return np.maximum.accumulate(np.clip((carry-carry[32])/(carry[63]-carry[32]),0,1))

def jacket_matrix(k):
 lean=shoulder_path()[k]
 load=span(k,32,43)
 release=span(k,43,59)
 return rot((324.,900.),-1.11*lean-.19*load+.11*release,[0.,.9*load-.55*release])

def smoothline(x,keys):
 xp,fp=zip(*keys)
 return np.interp(x,xp,fp).astype('f')

def jaw(x):
 return smoothline(x,[(0,568),(258,568),(261,569.7),(265,572.2),(269,574.4),(273,576.1),(277,577.3),(282,577.85),(286,578.1),(291,577.35),(299,575.7),
   (311,571.6),(323,566.),(335,558.8),(347,550.6),(358,541.4),(373,526.)])

def shadowline(x):
 return smoothline(x,[(269,584.),(286,592.5),(295,596.7),(307,598.5),(319,596.5),
               (331,592.5),(343,585.6),(351,579.6),(362,569.8),(378,554.)])

def neckline(x):
 return smoothline(x,[(280,629.),(290,636.1),(300,641.7),(313,646.),(326,647.5),
                (337,646.4),(348,643.),(358,639.),(367,633.),(373,627.)])

def lock(y):
 left=smoothline(y,[(510,364.6),(521,363.2),(532,361.0),(545,359.05),(555,357.5),
  (568,355.8),(578,354.9),(590,353.8),(601,353.7),(615,354.1),(633,354.25),
  (650,354.4),(659,354.2),(664,354.5)])
 right=smoothline(y,[(510,378.),(522,376.),(532,373.8),(545,371.35),(555,369.4),
  (564,367.4),(578,365.1),(590,363.75),(602,363.5),(615,362.5),(630,360.9),
  (638,359.9),(648,358.3),(656,356.8),(661,355.45),(664,354.5)])
 return left,right

@lru_cache(None)
def back_plate():
 # Fortsätt kragen bakom den ljusa slingan från samma teckning.
 # Provpunkterna ligger på samma avstånd från t-shirtens söm.
 z=layers()
 rgb,alpha=z['ir'].copy(),z['ia'].copy()
 x,y=grid(648,1152)
 a=smoothline(x,[(0,604),(227,604),(245,597),(273,576.5),(286,565),
             (361,565),(367,569.5),(388,583),(409,596),(460,598)])
 alpha*=span(y-a,-.5,.4)
 edge=smoothline(y,[(568,366.1),(580,364.1),(592,363.7),(599,365.),
                    (625,372.5),(647,378.)])
 strip=span(x,350,353)*span(x,367,364)*span(y,668,664)*span(y,557,562)
 ref=x-19.
 ty=y+neckline(ref)-neckline(x)
 behind=cv.remap(z['ir'],ref,ty,cv.INTER_CUBIC)
 # Håll en ren mörkblå insida där slaget skymts av hårspetsen.
 coat=cv.remap(z['ir'],np.maximum(x,edge+4.),y,cv.INTER_CUBIC)
 inner=span(edge-x,-1,1)
 backing=mix(coat,behind,inner)
 rgb=mix(rgb,backing,strip)
 return rgb,alpha

def wardrobe(z,k,U,V):
 x,y=grid(648,1152)
 A,B=cv.invertAffineTransform(jacket_matrix(k)).astype('f')
 # Samma vridning på axelsömmar, slag och halsringning. Den lilla
 # förskjutningen avtar på väg ned till armbågarna. Muddarna är låsta.
 t=span(y,888.,731.)
 u=x+((A[0]-1)*x+A[1]*y+A[2])*t
 v=y+(B[0]*x+(B[1]-1)*y+B[2])*t
 rgb,alpha=sample(*back_plate(),u,v)
 # Bara halsens hud får bära hakans skugga. Låt dess överkant gå
 # in bakom käken när Ingrid lägger huvudet på sned.
 roi=np.s_[490:664,231:391]
 a,b=u[roi],v[roi]
 h,g=U[roi],V[roi]
 cx=np.clip(h,290.,347.)
 cy=np.clip(g-shadowline(h)+shadowline(cx),jaw(cx)+2.,624.)
 neck=cv.remap(z['ir'],cx,cy,cv.INTER_CUBIC)
 l=285.5-.085*(b-577)
 r=smoothline(b,[(565,366.5),(580,364.1),(592,363.8),(600,365.6),(626,372.5)])
 # Den övre halskonturen når in under slingan. Kragens bredd är fast.
 inner=np.minimum(r,a+362.-h)
 r=inner+(r-inner)*span(b,542.,572.)
 skin=span(a-l,-1,.7)*span(r-a,-.8,.85)*span(b,518,526)*span(b,607,602)
 rgb[roi]=mix(rgb[roi],neck,skin)
 alpha[roi]=np.maximum(alpha[roi],skin)
 return rgb,alpha

def ingrid(z,J,k):
 rgb=z['ir'].copy()
 if k>=22:rgb[295:551,186:383]=z['eyes'][min(56,k)-22]
 x,y=grid(648,1152)
 a,b=cv.invertAffineTransform(J).astype('f')
 u=x*a[0]+y*a[1]+a[2]
 v=x*b[0]+y*b[1]+b[2]
 # Vänstra slingan får glida upp över Emmas lugg.
 contact=span(k,29,53)
 strand=span(u,196,177)*span(v,409,546)*span(u,115,137)*span(v,584,542)
 v+=17.*contact*strand
 u+=3.*contact*strand
 top,mask=sample(rgb,z['ia'],u,v)
 carry=span(k,32,37)
 if carry==0:return top,mask,span(v,607,594).astype('f')
 coat,alpha=wardrobe(z,k,u,v)
 # När huvud och axel börjar röra sig var för sig syns den nya
 # halskonturen gradvis. Spara originalet före retuschen av hakan.
 region=np.s_[494:695,235:418]
 if carry<1:old=top[region].copy()
 # Huvud och käke på eget lager, med plats för Ingrids två hårtoppar.
 limit=jaw(u)
 limit+=span(u,267,245)*35+span(u,288,297)*1.3
 limit=np.maximum(limit,531.)
 head=mask*span(v-limit,1.,-1.)
 # Dold del av hakan. Hämta hud precis innanför kanten för att
 # hålla kragens lila passpoal borta från underkäken.
 zone=np.s_[532:600,222:321]
 i,j=u[zone],v[zone]
 strip=span(i,262,272)*span(i,293,286)*span(j-jaw(i),-3,-1)
 fill=cv.remap(rgb,i,np.minimum(j,jaw(i)-2.4),cv.INTER_CUBIC)
 top[zone]=mix(top[zone],fill,strip)
 cover=head+alpha*(1-head)
 color=mix(coat,top,head/np.maximum(cover,1.e-6))
 # Tyngden i den fria slingan tar ner den framför kragen.
 rect=np.s_[494:685,306:409]
 Y=v[rect]
 X=u[rect]+np.float32(J[0,1])*.64*np.maximum(Y-526.,0.)*span(Y,526.,606.)
 left,right=lock(Y)
 use=span(Y,523.,531.)*span(Y,664.3,662.7)
 edge=span(X-left,-1.15,1.15)*span(right-X,-1.1,1.1)*use
 mid=(left+right)*.5
 xx=np.clip(X,np.minimum(left+2.,mid),np.maximum(right-2.,mid))
 ink=cv.remap(rgb,xx,Y,cv.INTER_CUBIC)
 # Bevara det gula tryckets färg ut i den tunnaste spetsen.
 thin=span(Y,651.,660.)
 tip=cv.remap(rgb,np.full_like(Y,356.),np.clip(Y-10,623.,650.),cv.INTER_CUBIC)
 ink=mix(ink,tip,thin)
 cover[rect]+=edge*(1.-cover[rect])
 color[rect]=mix(color[rect],ink,edge/np.maximum(cover[rect],1.e-6))
 head[rect]+=edge*(1.-head[rect])
 # Bara håret och ansiktet ligger framför Emma. Jackan tar emot hennes huvud.
 if carry<1:
  a,b=x[region],y[region]
  fade=np.float32(1.-carry)*span(a,235,258)*span(a,418,387)*span(b,494,519)*span(b,695,665)
  weight=mask[region]*fade
  cover[region]=cover[region]*(1.-fade)+weight
  color[region]=mix(color[region],old,weight/np.maximum(cover[region],1.e-6))
 return color,cover,np.minimum(head,cover)/np.maximum(cover,1.e-6)

def image(k,debug=False):
 z=layers()
 H,J=heads(k)
 e,ea=emma_body(z,H,k)
 (h,ha),(under,ua)=emma_head(z,H,k)
 i,ia,front=ingrid(z,J,k)
 room=z['room'].copy()
 for j,(left,t,u) in enumerate([(82,1408,1549),(893,1453,1568)]):
  room[t:u,left:left+88]=z['pint'+str(j)][k-FLOW_IN]
 matte=np.zeros((1920,1080),'f')
 def put(rgb,alpha,x):
  off=max(0,-x);r=min(rgb.shape[1],1080-x)
  sub=np.s_[244:1396,x+off:x+r]
  a=alpha[:,off:r].copy()
  room[sub]=mix(room[sub],rgb[:,off:r],a)
  matte[sub]+=a*(1.-matte[sub])
 # Delad skugga först när hår och axel möts.
 part=np.zeros_like(ia)
 part[:,:ha.shape[1]-510]=ha[:,510:]
 shadow=cv.GaussianBlur(np.roll(part,(4,2),axis=(0,1)),(0,0),6)
 near=span(k,31,42)
 i=byte(i*(1.-.145*near*shadow[:,:,None]*(1-front[:,:,None])))
 put(under,ua,-35)
 put(e,ea,-35)
 fore=front*ia
 put(i,ia*(1-front)/np.maximum(1.-fore,1e-7),475)
 put(h,ha,-35)
 # Behåll Ingrids båda lösa hårslingor över Emmas hår.
 put(i,fore,475)
 yx=np.s_[42:1674,83:1001]
 paper=z['grain'][yx]*(1-matte[yx])
 rgb=cv.addWeighted(cv.multiply(room[yx],np.repeat(z['fall'][yx][:,:,None],3,axis=2),dtype=cv.CV_32F),1.,
                 cv.merge([paper+2,paper,paper+1]),1.,0,dtype=cv.CV_8U)
 if debug:return rgb
 return cv.resize(rgb,(1080,1920),interpolation=cv.INTER_CUBIC)

def video_levels(picture):
 # BT.709 med begränsat omfång. Genomsnittsbilda kromat innan avrundning
 # på samma nivå som den tidigare tvåbildens komprimerade platta.
 M=np.float32([[.0722,.7152,.2126,0],[.5,-.385428,-.114572,0],[-.045847,-.454153,.5,0]])
 M*=np.float32([[219/255],[224/255],[224/255]])
 M[:,3]=[16,128,128]
 y,u,v=cv.split(cv.transform(picture.astype('f'),M))
 def sub(q):
  return cv.resize(q,(540,960),interpolation=cv.INTER_AREA).reshape(480,1080)
 return np.uint8(np.vstack([y,sub(u),sub(v)]))

def continue_shot():
 # Bevara nedre bordet direkt ur den föregående färdigställda bilden,
 # inklusive båda skärmarna. Bara vätskan i glasen tecknas vidare.
 anchor,=frames('sista.mp4',69,70)
 for k in range(FLOW_IN,FLOW_OUT):
  pic=video_levels(image(k))
  for j,(out,still) in enumerate(zip(planes(pic),planes(anchor))):
   s=2 if j else 1
   out[:355//s]=still[:355//s]
   out[1350//s:1560//s]=still[1350//s:1560//s]
   out[1560//s:1818//s,132//s:934//s]=still[1560//s:1818//s,132//s:934//s]
   out[1818//s:]=still[1818//s:]
  yield pic
