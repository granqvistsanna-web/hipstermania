"""B5 omtag. Obrutna tagningar från Google Flow med originalrigg och separat rekvisita."""
from byggregi import *
import spel004 as sp4
from matny import measure

# En sammanhängande cigarett i perspektiv. Greppunkt, synlig projektion mot
# kameran och fingerbredd är mätta direkt i den nya tagningen, före skalning.
points=[
 (265,391,-65,11,7),(219,405,-65,10,7),(223,412,-64,10,7),(235,418,-64,10,7),
 (244,421,-63,10,7),(257,421,-62,10,7),(272,422,-61,11,8),(288,422,-60,12,8),
 (308,421,-58,13,8),(329,420,-54,14,8),(349,417,-47,16,8),(368,413,-38,17,8),
 (386,411,-26,18,8),(406,407,-11,18,8),(429,405,7,17,8),(451,401,25,13,9),
 (471,399,40,7,10),(490,396,54,1,11),(508,395,61,-5,12),(524,395,66,-10,12),
 (534,396,69,-13,11),(539,397,70,-14,10)]
def cig(p,m,i):
 x,y,u,w,depth=points[i]
 q=m[0,0];cx,cy=m@np.float32([x,y,1])
 l=np.hypot(u,w)
 x1,y1=map(round,(cx+u*q,cy+w*q))
 x0=max(0,int(min(cx,x1))-70);x2=min(W,int(max(cx,x1))+70)
 y0=max(0,int(min(cy,y1))-55);y2=min(H,int(max(cy,y1))+55)
 patch=p[y0:y2,x0:x2]
 xx=(X[:,x0:x2]-cx)/q;yy=(Y[y0:y2]-cy)/q
 t=(xx*u+yy*w)/l;d=(xx*w-yy*u)/l
 paper=np.float32([215,225,236])+(4.5-2*d-1.1*d*d)[:,:,None]
 paper[t>l-4]=np.float32([118,124,138])
 paper[t<0]=(180,207,234)
 # Filtret syns vid läppen och täcks därefter av pekfingret. Ingen färdig
 # springa i cylindern. Framkanten följer fingertoppen medan handleden vrids.
 lip=(27 if i==0 else 0)
 mask=ease((4.25-abs(d))/1.2)*ease((l+2-t)/1.8)*ease((t+lip+1)/1.4)
 front=depth*min(1,l/48)
 cover=ease((front-t+.32*d)/1.8)*ease((t+9-.25*d)/1.6)
 mask*=1-cover
 patch[:]=byte(patch*(1-mask[:,:,None])+paper*mask[:,:,None])
 ember(p,x1,y1)
 return x1,y1
@lru_cache(1)
def startc():
 rest,front,m,bags,_=setupc()
 return rest,front,m,bags,{j:a[:800] for j,a in read('C2') if 13<=j<=34}
def key(a):
 blue,g,r=cv.split(a.astype('f'))
 alpha=sat((165-(g-np.maximum(r,blue)))/139)
 # Behåll olivgrönt i jackan, ta bara bort lysande spill vid konturen.
 g=np.minimum(g,np.maximum(r+22,blue*1.04+6))
 spill=(alpha<.995)&(r>105)&(blue<150)
 g[spill]=np.minimum(g[spill],r[spill]*.74)
 return byte(cv.merge([blue,g,r,255*alpha]))
@lru_cache(2)
def ctake(i):
 rest,fore,m,bags,raw=startc()
 p=background(3).copy()
 if i<22:
  src=key(raw[i+13]);y,x=np.ogrid[:800,:720]
  strap=bags[int(i>=8)][:800].copy()
  # Följ ärmens kontur mot den bakre remmen. Inga förflyttningar av armen.
  wrist=[306,323,337,349,362,371,382,392,405,418,433,445,454,465,475,485,495,502,509,515,519,520][i]
  c=wrist+(y-585)*max(-.03,.47-.032*i)
  dist=np.abs(x-c)
  left=[252,265,280,300,314,326,337,347,360,374,385,397,404,415,423,433,439,445,452,457,460,461][i]
  left=left+sat((y-610)/80)*max(-7,48-i*4)
  show=(x<left)|(x>left+94+sat((y-620)/85)*24)|(y<555)
  skin=(src[:,:,2]>142)&(src[:,:,2].astype('f')>src[:,:,0]+40.)&(y>366)&(y<555)
  src[:,:,1][skin]=np.minimum(src[:,:,1][skin],byte(src[:,:,2][skin]*.715))
  show&=~((src[:,:,2]>129)&(src[:,:,1]<src[:,:,2].astype('f')*.85))
  show&=(x<510)|(i<9)
  strap[:,:,3]=byte(strap[:,:,3]*cv.GaussianBlur(show.astype('f'),(3,3),.75))
  over(src,strap)
  src=cv.GaussianBlur(src,(5,5),.69)
  w=np.float32(ease(((Y-m[1,2])/m[0,0]-351)/18)*ease(((X-m[0,2])/m[0,0]-153)/28))
  layer=cv.blendLinear(rest,warp(m,src),1-w,w)
 else:layer=rest
 over(p,layer);over(p,fore)
 al=255-cv.multiply(255-layer[:,:,3],255-fore[:,:,3],scale=1/255)
 p=byte(p*vign[:,:,None]+(grain*((255-al)/255.))[:,:,None])
 tip=cig(p,m,i) if i<22 else m@np.float32([610,384,1])
 return p,255-cv.dilate(al,np.ones((3,3),'uint8')),tip
def hand(k,t=None):
 pic,mask,tip=ctake(min(21,k-496))
 clip,zoom,smoke=v.control(3)
 clip[900:]=mask[900:]
 smoke[:]=[(*map(float,tip),1080/395*b.SIZE,1)]
 p=pic.copy();playface(p,3,k,False)
 return v.weather(p,3,k,t)

# Håll kvar hår och ansiktsrigg på samma huvud. Håret och handen hämtas ur
# den polerade förlagan med enbart den spårade rotationen och positionen.
def join(*ms):
 m=np.eye(3)
 for t in ms:m=m@np.vstack((t,[0,0,1]))
 return m[:2].astype('f')
def translate(x,y):return np.float32([[1,0,x],[0,1,y]])
def fixneck(im):
 # Två trappsteg under pagen. Återför den egna halshuden och antialiasa mot håret.
 patch=im[800:1100,850:1260]
 y,x=np.ogrid[:300,:410]
 for l,edge,dy in [(True,45.4-(y-104)*.31,20),(False,230-(y-99)*.20,-19)]:
  a=ease(((x-edge) if l else (edge-x))/1.55)
  a*=ease((y-(100 if l else 91))/3)*ease(((120 if l else 116)-y)/4)
  a*=ease(((59-x) if l else (x-211))/6)
  a=np.float32(a)
  patch[:]=cv.blendLinear(np.roll(patch,-dy,axis=1),patch,a,1-a)
 return im
@lru_cache(2)
def orig(e):
 im,x,y,z=actor(1 if e else 5);im=im.copy()
 if e:fixneck(im)
 # Lätt konturskärpa i hår och lugg, utan nytt korn.
 area=im[:850 if e else 702]
 col=area[:,:,:3].copy()
 sharpen=cv.addWeighted(col,1.26,cv.GaussianBlur(col,(0,0),1.45),-.26,0)
 w=np.float32((col[:,:,2]<118 if e else col[:,:,1]>168)&(area[:,:,3]>230))
 w=cv.GaussianBlur(w,(7,7),1.3)
 area[:,:,:3]=cv.blendLinear(sharpen,col,w,1-w)
 return im,x,y,z
@lru_cache(32)
def face(n,e,name):
 a,l,t=sp4.sprite(n,e,name);a=a.copy()
 # Lätt lokal skärpa för pupill, ögonlock och båge. Behåll riggens alfa.
 col=a[:,:,:3].copy()
 out=cv.addWeighted(col,1.21,cv.GaussianBlur(col,(0,0),.94),-.21,0)
 w=np.float32((a[:,:,3]>220)&(np.arange(len(a))[:,None]<len(a)*.64))
 a[:,:,:3]=cv.blendLinear(out,col,w,1-w)
 return a,l,t
def playface(pic,n,k,e,tr=None):
 state=sp4.positions[str(k)][0 if e else 1]
 if state is None:return
 sprite,x,y=face(n,e,state[0])
 if tr is None:over(pic,sprite,x,y);return
 m=join(tr,translate(x,y))
 h,w=sprite.shape[:2]
 corners=np.float32([[0,0,1],[w,0,1],[w,h,1],[0,h,1]])@m.T
 u,v0=np.floor(corners.min(0)).astype(int)-2
 ex,ey=np.ceil(corners.max(0)).astype(int)+2
 m[:,2]-=(u,v0)
 layer=cv.warpAffine(cv.cvtColor(sprite,cv.COLOR_RGBA2mRGBA),m,(int(ex-u),int(ey-v0)),flags=cv.INTER_CUBIC)
 over(pic,cv.cvtColor(layer,cv.COLOR_mRGBA2RGBA),int(u),int(v0))
@lru_cache(2)
def fixed(n):
 pic=v.still(n).copy()
 # Detsamma i stillbilder. Ändra bara Emmas hår- och halsparti.
 if n not in (0,3,7,9,13,14):
  im,x,y,z=orig(True);m=matrix(n,x,y,z)
  region=np.zeros(im.shape[:2],dtype='f')
  region[:845,305:1600]=1
  region[833:924,865:1110]=1
  w=warp(m,cv.GaussianBlur(region,(11,11),2))
  layer=warp(m,im)
  w=sat(w)*ease((layer[:,:,3].astype('f')-193)/55)
  pic=cv.blendLinear(byte(layer[:,:,:3]*vign[:,:,None]),pic,w,1-w)
 return pic
@lru_cache(2)
def reference(n,e):
 layer,x,y,z=orig(e)
 mat=matrix(n,x,y,z)
 s=1280/(3344 if e else 2048)
 raw=np.float32([[s,0,0 if e else 40],[0,s,0]])
 cam=join(mat,cv.invertAffineTransform(raw))
 return layer,mat,raw,cam
@lru_cache(3)
def tracks(code):
 from sparny import transforms
 p=root/'kontroll'/(code+'aff.npy')
 if not p.exists():np.save(p,transforms(code))
 a=np.load(p)
 # Ta bort subpixelbrus från spårning i den stilla delen av lutningen.
 if code=='B2':
  a[37:56,0]=np.median(a[39:54,0],axis=0)
  a[:,0]=cv.GaussianBlur(a[:,0].reshape(96,-1),(1,5),.95).reshape(96,2,3)
 q=root/'kontroll'/(code+'track.npy')
 if not q.exists():np.save(q,measure(code))
 return a,cv.GaussianBlur(np.load(q).reshape(96,-1),(1,5),.92).reshape(96,4,3)
@lru_cache(2)
def bag(e):
 return cv.resize(cv.imread(str(root/'lager'/('B-pase.png' if e else 'D-pase.png')),-1),(720,1280),interpolation=cv.INTER_AREA)
class Source:
 def __init__(self):self.src=None
 def get(self,c,j):
  if self.src!=c or j<self.j:
   self.frames=read(c);self.j=-1;self.src=c
  while self.j<j:self.j,self.a=next(self.frames)
  return self.a
sources=[Source(),Source()]
@lru_cache(2)
def flat(n,e):
 layer,m,raw,cam=reference(n,e)
 return warp(m,layer),None
def take(n,c,j):
 e=c.startswith('B')
 layer,mat,raw,cam=reference(n,e)
 a,loc=tracks(c);hm,gm=a[j];track=loc[j]
 src=key(sources[e].get(c,j))
 # Väskan följer axelsömmen, bakom den höjda ärmen.
 dx,dy=track[3 if e else 2,:2]
 if e:dx*=.83;dy=track[1,1]*.42+dy*.58
 else:dx=dx*.6+track[1,0]*.4;dy=track[1,1]*.58+dy*.42
 z=bag(e)
 sh=cv.warpAffine(z,translate(dx,dy),(720,1280),flags=cv.INTER_LINEAR)
 if not e:
  y,x=np.ogrid[:1280,:720]
  mask=(src[:,:,0].astype('f')>src[:,:,2]+14.)&(x>439+dx)&(y>555+dy)&(y<792+dy)
  sh[:,:,3][mask]=0
 over(src,sh)
 # Samma magenta/blå färgspill får inte ligga kvar i grönkantens halvton.
 rim=src[:,:,3]<240
 src[:,:,3][rim]=byte(src[:,:,3][rim]*.66)
 plate=warp(cam,cv.GaussianBlur(src,(5,5),.66))
 # Masker i huvudets och handens egna koordinater. Inga ändrade källrutor.
 head=join(cam,hm,raw);grip=join(cam,gm,raw)
 for ishead,M,T in [(True,head,hm),(False,grip,gm)]:
  if c=='B3' and ishead:continue
  inv=cv.invertAffineTransform(join(cam,T))
  x=inv[0,0]*X.astype('f')+inv[0,1]*Y.astype('f')+inv[0,2]
  y=inv[1,0]*X.astype('f')+inv[1,1]*Y.astype('f')+inv[1,2]
  if ishead:
   if e:
    # Låt den rörliga kragen täcka huden vid halsens bas. Frilägg hela pagen.
    w=ease(((368-27*ease((x-281)/70)*ease((485-x)/60))-y)/14)*ease((x-129)/20+ease((331-y)/11))*(1-ease((y-331)/13)*ease((185-x)/25))
   else:w=ease((428-y)/21)*ease((501-x)/48+ease((360-y)/45))
   # Den nedre nacken hör till rörliga jackan. Inga nya dubbla skuggor.
  elif e:w=ease((455-y)/28)*ease((209-x)/18)*ease((y-280)/34)
  else:w=ease((x-451)/32)*ease((y-318)/28)*ease((547-y)/34)
  plate=cv.blendLinear(warp(M,layer),plate,w,1-w)
 tr=join(cam,hm,cv.invertAffineTransform(cam))
 handtr=join(cam,gm,cv.invertAffineTransform(cam))
 return plate,(tr,handtr)
# En kroppsrörelse per tagning utan omtag inne i gesten.
plan={1:[('B',100,0,95)],2:[('B2',202,35,95)],5:[('D',948,0,95)],6:[('D',948,0,95)],8:[('D2',1670,0,95)],9:[('D3',2068,0,95)],10:[('B3',2275,0,95)]}
@lru_cache(2)
def smokepts(n):return tuple(v.control(n)[2])
@lru_cache(2)
def staged(n,c,j):
 pic=background(n).copy()
 alpha=np.zeros((H,W),'uint8');poses={}
 for e in [False,True]:
  if (n==9 and e) or (n==10 and not e):poses[e]=None;continue
  if e==(c[0]=='B'):a,tr=take(n,c,j)
  else:a,tr=flat(n,e)
  poses[e]=tr
  over(pic,a);alpha=255-cv.multiply(255-alpha,255-a[:,:,3],scale=1/255)
 p=byte(pic*vign[:,:,None]+(grain*((255-alpha)/255.))[:,:,None])
 points=[]
 for x,y,z,side in smokepts(n):
  tr=poses[not side]
  if tr is not None:x,y=tr[1]@np.float32([x,y,1])
  points.append((float(x),float(y),z,side))
  ember(p,x,y)
 return p,255-cv.dilate(alpha,np.ones((3,3),'uint8')),poses,points
def scene(n,k,t=None):
 if n==3:return hand(k,t)
 if n==0 or n==13:return frame(n,k,t)
 for code,start,lo,hi in plan.get(n,[]):
  if lo<=hi:
   pic,rain,poses,points=staged(n,code,max(lo,min(k-start+lo,hi)))
   p=pic.copy()
   for e in (False,True):playface(p,n,k,e,None if poses[e] is None else poses[e][0])
   mask,_,tips=v.control(n)
   save=mask.copy();old=tips[:]
   mask[480:]=rain[480:];tips[:]=points
   v.weather(p,n,k,t)
   mask[:]=save;tips[:]=old
   return p
 pic=fixed(n).copy()
 for e in (False,True):playface(pic,n,k,e)
 return v.weather(pic,n,k,t)
def film():
 tmp=dst/'.omtag.mp4';proc=writer(tmp);count=0;last=None
 for a,end,n,role,caption in [[-60,0,0,'','']]+v.track:
  assert count==a+60
  t=v.captions(a) if caption else None
  if n!=last:print(n,count,flush=True)
  last=n
  for k in range(a+60,end+60):
   pic=scene(n,k,t);proc.stdin.write(memoryview(pic));count+=1
 proc.stdin.close()
 assert proc.wait()==0 and count==3476
 tmp.replace(dst/'Kostymbyxorna-B5-Flow.mp4')
if __name__=='__main__':film()
