"""B5 + fyra Flow-källor. Bygg från befintlig bildmanusrenderare utan att skriva i B5-originalet."""
import os,sys,subprocess as sp,json,shutil
from pathlib import Path
from functools import lru_cache
import cv2 as cv,numpy as np
root=Path(__file__).resolve().parents[1]
os.environ.update(VERSION='B2',KUR='1',SPEL='1',VADER='1',PLATS='2',CHARACTER_LOOK='polished')
for name in ['EXTERIOR','ANKOMST']:os.environ.pop(name,None)
sys.path.insert(0,str(root.parents[1]/'kod'))
import vader as v,bygg as b
from spel004 import faces
from bygg import byte,sat,over
assert b.style.polish and b.style.neck_style['tracking']=='auto' and v.f+60==3476
dst=root/'montage'
dst.mkdir(exist_ok=True)
W,H=1080,1920
cv.setNumThreads(3)
def ease(x):
 z=sat(x);return z*z*(3-2*z)
def read(letter):
 cap=cv.VideoCapture(str(root/'tagningar'/(letter+'.mp4')))
 assert cap.get(cv.CAP_PROP_FPS)==24 and cap.get(cv.CAP_PROP_FRAME_COUNT)==96
 for j in range(96):
  ok,frame=cap.read();assert ok
  yield j,frame
 cap.release()
def smooth(arr,r=2):
 a=np.array(arr,dtype='f')
 return cv.GaussianBlur(a[:,None],(1,r*2+1),r*.57).reshape(a.shape)
# Rörelsemätning i 720p. Hår, blick och grepp är fasta i klipplagren.
def measure():
 pin=[];stance=[];muzzle=[]
 for j,a in read('A'):
  y,x=np.nonzero(a[300:550,560:715,1]<91)
  muzzle.append([x.mean(),y.mean()])
 for j,a in read('B'):
  if not j:ref=a[434:515,425:510].copy()
  m=cv.matchTemplate(a[400:540,390:540],ref,cv.TM_CCOEFF_NORMED)
  _,_,_,(u,w)=cv.minMaxLoc(m)
  val=m[w-1:w+2,u]
  pin.append(w-34+.5*(val[0]-val[2])/(val[0]+val[2]-2*val[1]+1e-8))
 for j,a in read('D'):
  bb,g,r=cv.split(a.astype('int16'));mask=g<np.maximum(bb,r)+60
  stance.append([np.where(mask[918:928])[1].max(),np.where(mask[1034:1046])[1].max(),
                 np.where(mask[765:828])[1].min()])
 return smooth(muzzle,1),smooth(pin),smooth(stance)
nose,pin,hip=measure()
# Tre olika enstaka handlingar per figur. Bild 05/06 har samma kamera.
# Kod, bilder, in, ut, första och sista valda källruta, drivrutin.
beats=[
 ('B1',(1,),156,198,51,92,'Andas ut under Ingrids fråga'),
 ('D1',(5,6),975,1035,9,38,'Vilar på ena höften under Powerpointen'),
 ('D2',(8,),1691,1736,15,51,'Flyttar stödet en aning mot Emma'),
 ('B2',(8,),2020,2062,36,77,'Släpper axeln under remmen i regnpausen'),
 ('B3',(10,),2349,2380,9,39,'Drar in lite luft under förklaringen'),
 ('D3',(12,),2752,2790,49,86,'Slappnar av i axeln på ficksidan')]
def drivers(code,a,z):
 if code[0]=='B':raw=pin
 elif code=='D1':raw=hip[:,1]
 elif code=='D2':raw=hip[:,0]
 else:raw=hip[:,2]
 # Mät utbredning i stället för att ändra uppspelningshastighet.
 values=raw[a:z+1]-raw[a]
 trace=smooth(values/values[-1],2)
 return np.maximum.accumulate(sat((trace-trace[0])/(trace.max()-trace[0])))
moves={q:drivers(q,a,z) for q,_,_,_,a,z,_ in beats}
def matrix(n,x,y,z):
 cx,top,w=b.cameras[n-1];s=1080/w
 return np.float32([[s*z/2,0,540+s*(x-cx)],[0,s*z/2,s*(y-top)]])
def warp(mat,img):return cv.warpAffine(img,mat,(W,H),flags=cv.INTER_CUBIC)
Y,X=np.ogrid[:H,:W]
vign=np.float32(.998-.075*((X-539)/540)**2-.055*((Y-883)/971)**2-.27*sat((Y-1380)/541)**1.4)
grain=np.random.default_rng(42).standard_normal((H,W),dtype='f')*4.9
grain+=cv.GaussianBlur(grain,(0,0),2)*3
@lru_cache(1)
def background(n):
 os.chdir(b.here)
 try:return warp(matrix(n,-45,0,1),b.bg(0))[:,:,:3].copy()
 finally:os.chdir(b.here.parent)
@lru_cache(3)
def actor(key):
 # Samma paper/lighting och originalrigg som i B5. actor applicerar automatisk
 # halsskugga efter glasögon, före eventuell beskärning. Behåll bara ett lager.
 os.chdir(b.here)
 try:return b.actor(key if key!=1 else 1,key==1)
 finally:os.chdir(b.here.parent)
@lru_cache(1)
def idlebase(n):
 # Separata djupplan. Emmas hand, page och påse ligger framför Ingrids ärm.
 img=background(n).copy()
 plates=[]
 for e in [False,True]:
  if n==10 and not e:plates.append(None);continue
  if e or n!=12:
   layer,x,y,z=actor(1 if e else 5)
  else:
   os.chdir(b.here)
   try:layer,x,y,z=b.actor(n,False)
   finally:os.chdir(b.here.parent)
  m=matrix(n,x,y,z)
  plates.append((warp(m,layer),m))
 return img,plates
def motion(code,x,y,s):
 # x och y i förlagans enheter. Begränsa vid käke, grepp, märken och nedre stöd.
 if code[0]=='B':
  shoulder=ease((y-450)/66)*ease((1110-y)/378)
  fixed=ease((x-277)/86)*ease((849-x)/108)
  l=1-ease((x-338)/300)
  if code=='B1':return 0,shoulder*fixed*(5.6+2.6*(1-l))*s
  if code=='B2':return -3.1*shoulder*l*fixed*s, (6.2*shoulder+1.6*ease((y-748)/176)*ease((1340-y)/180))*l*fixed*s
  return -.7*fixed*shoulder*s,-3.3*fixed*shoulder*(.35+.65*(1-l))*s
 if code=='D1':
  wt=ease((y-400)/288)*ease((986-y)/219)
  return wt*(1-ease((x-313)/54)*ease((610-y)/105))*5.65*s,wt*(x-241)*(-.009)*s
 if code=='D2':
  wt=ease((y-390)/147)*ease((941-y)/288)*(1-ease((x-290)/75))
  return -5.3*wt*s,wt*(.8+1.9*ease((284-x)/145))*s
 wt=ease((y-315)/103)*ease((707-y)/216)*(1-ease((x-116)/120))
 return wt*1.6*s,wt*4.0*s
@lru_cache(2)
def motionmap(n,code):
 img,plates=idlebase(n)
 layer,m=plates[int(code.startswith('B'))]
 s=m[0,0]*2
 x=(X.astype('f')-m[0,2])/s;y=(Y.astype('f')-m[1,2])/s
 dx,dy=motion(code,x,y,s)
 dx=dx+np.zeros_like(dy)
 use=(np.abs(dx)+np.abs(dy)>.001)&(cv.dilate(layer[:,:,3],np.ones((29,29),'uint8'))>0)
 i,j,w,h=cv.boundingRect(use.astype('uint8'))
 box=np.s_[j:j+h,i:i+w]
 grid=np.dstack(np.meshgrid(np.arange(i,i+w,dtype='f'),np.arange(j,j+h,dtype='f')))
 delta=np.dstack((dx[box],dy[box])).astype('f')
 return box,grid,delta
def idle(n,code,amount):
 base,plates=idlebase(n)
 box,grid,delta=motionmap(n,code)
 img=base[box].copy();alpha=np.zeros(img.shape[:2],'f')
 for idx,pair in enumerate(plates):
  if pair is None:continue
  layer,m=pair
  part=cv.remap(layer,grid-delta*amount,None,cv.INTER_CUBIC) if idx==int(code.startswith('B')) else layer[box]
  over(img,part);alpha+=(1-alpha)*part[:,:,3]*(1/255)
 rgb=byte(img*vign[box][:,:,None]+(grain[box]*(1-alpha))[:,:,None])
 return box,rgb,byte(255*alpha)
# Flytta bara originalhundens huvud med den spårade nosen. B5-kopplet slutar vid halsbandet.
def dog(pic,k):
 j=9+k if k<21 else k-21+52
 # Avklingning inom det lilla lyftet. Håll sedan den lyssnande posen.
 d=nose[j]-nose[9]
 weight=np.clip((d@[ -12,-15])/369.,0,1)
 if weight<.002:return
 # Lokal pivot i B5/resenar.js. Nedskalad nos rör sig knappt en pixel.
 patch=pic[1316:1359,692:730].copy()
 y,x=np.mgrid[0:43,0:38].astype('f')
 a=np.arctan2(-d[1],230.)*ease((34-y)/9)*ease((y-5)/8)*ease((x-1)/5)*ease((37-x)/5)
 a=np.clip(a,0,.071)
 u=x-14;v0=y-37
 pic[1316:1359,692:730]=cv.remap(patch,14+u*np.cos(a)-v0*np.sin(a),37+v0*np.cos(a)+u*np.sin(a),cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT)

# Håll första ändläget även när den andra figuren börjar röra sig i samma bild.
@lru_cache(5)
def patch(n,code,amount):
 box,col,alpha=idle(n,code,amount)
 _,_,delta=motionmap(n,code)
 w=ease(np.abs(delta).sum(axis=2)*amount*2)
 return box,col,255-cv.dilate(alpha,np.ones((3,3),'uint8')),w
def animate(n,k,t):
 pic=v.still(n).copy()
 for c,ns,a,z,*_ in beats:
  if n not in ns or k<a:continue
  amount=float(moves[c][min(k-a,len(moves[c])-1)])
  if amount==0:continue
  box,col,mask,w=patch(n,c,amount)
  pic[box]=cv.blendLinear(col,pic[box],w,1-w)
  np.copyto(v.control(n)[0][box],mask,where=w>.001)
 faces(pic,n,k)
 return v.weather(pic,n,k,t)

# Grepp mellan pek- och långfinger i 720-källan. Vinkeln anges mot glöden.
grips=[
 (265,390,169),(253,411,167),(237,435,165),(221,450,162),(208,475,158),
 (205,503,152),(198,546,143),(198,575,133),(207,605,122),(219,627,113),(233,644,104),
 (280,595,94),(287,563,84),(291,532,73),(300,495,61),(317,469,46),
 (344,442,33),(372,426,21),(406,408,10),(449,398,1),(476,393,-6),(498,390,-11)]
js=list(range(13,24))+list(range(32,43))
@lru_cache(1)
def setupc():
 layer,x,y,z=actor(5);m=matrix(3,x,y,z)
 rest=warp(m,layer)
 mf=m.copy();mf[:,:2]*=2/1.25;mf[0,2]-=40*mf[0,0]
 os.chdir(b.here)
 try:fore=b.actor(3,True)[0]
 finally:os.chdir(b.here.parent)
 fore[:,:,:3]=byte(.65*fore[:,:,:3])
 front=warp(matrix(3,-335,513,1),cv.GaussianBlur(fore,(0,0),6))
 bags=[cv.resize(cv.imread(str(root/'lager'/(c+'-pase.png')),-1),(720,1280),interpolation=cv.INTER_AREA) for c in 'CD']
 return rest,front,mf,bags,{j:a for j,a in read('C') if j in js}
def ember(pic,x,y):
 x,y=round(x),round(y)
 y0,y1=max(y-60,0),min(y+61,H);x0,x1=max(x-60,0),min(x+61,W)
 if y1<=y0 or x1<=x0:return
 rr=(X[:,x0:x1]-x)**2+(Y[y0:y1]-y)**2
 p=pic[y0:y1,x0:x1]
 p[:]=byte(p+np.exp(-rr[:,:,None]/1000)*np.float32([6,33,66])+np.exp(-rr[:,:,None]/93)*np.float32([44,106,210]))
 cv.circle(pic,(x,y),5,(162,233,255),-1,cv.LINE_AA)
def correction(i):
 return {8:(3,-2),9:(9,-6),10:(16,-14),11:(-15,13),12:(-6,9),13:(-2,4)}.get(i,(0,0))
def cigarette(pic,m,i):
 x,y,degrees=grips[i];dx,dy=correction(i);p=m@np.array([x+dx,y+dy,1])
 phi=np.deg2rad(degrees)
 axis=m[0,0]*np.array([np.cos(phi),np.sin(phi)])
 def pt(t):return tuple(np.rint(p+t*axis).astype(int))
 # Låt den främre fingertoppen täcka mitten av filtret.
 for a,d in [(-20,-8),(6,66)]:
  cv.line(pic,pt(a),pt(d),(174,184,199),16,cv.LINE_AA)
  cv.line(pic,pt(a),pt(d),(224,233,244),12,cv.LINE_AA)
 cv.line(pic,pt(-19),pt(-10),(177,207,235),12,cv.LINE_AA)
 cv.line(pic,pt(62),pt(66),(109,117,131),14,cv.LINE_AA)
 return pt(67)
def keyed(i):
 rest,_,m,bags,raw=setupc()
 j=js[i]
 blue,g,r=cv.split(raw[j][:780].astype('f'))
 a=sat((161-(g-np.maximum(r,blue)))/135)
 finger=(r>148)&(r>blue+42)&(g>r*.705)&(blue<150)&(np.arange(780)[:,None]>390)&(np.arange(720)[None,:]<290)
 g=np.minimum(g,np.maximum(r*.81,blue*1.04)+5)
 g[finger]=np.minimum(g[finger],r[finger]*.666)
 blue[finger]=np.maximum(blue[finger],r[finger]*.43)
 src=byte(cv.merge([blue,g,r,255*a]))
 y,x=np.ogrid[:780,:720]
 strap=bags[int(j>=17)][:780].copy()
 edge=[760,760,760,730,689,652,621,609,602,603,603,554,547,532,522,509,503,517,540,760,760,760][i]
 show=(y<edge-.48*(x-411))|((j>=37)&(x<418+(j-37)*30+.34*(y-500)))
 show&=(x<510)|(j<17)
 show&=~(((r>120)&(r>g+19))|((r>140)&(blue>107)&(g>106)&(y>535)&(x<510)&(j<39)))
 strap[:,:,3]=byte(strap[:,:,3]*cv.GaussianBlur(show.astype('f'),(3,3),.55))
 over(src,strap)
 # Minska klivet där den låga pausen klipps bort. Följ även greppet.
 dx,dy=correction(i)
 if dx or dy:
  wt=ease((y-438)/98)*ease((770-y)/86)*ease((550-x)/175)*ease((x-100)/88)
  src=cv.remap(src,np.float32(x-dx*wt),np.float32(y-dy*wt),cv.INTER_CUBIC)
 src=cv.GaussianBlur(src,(5,5),.67)
 # Samma hår, örhängen och huvud som i B5 genom hela rörelsen.
 q=m[0,0];xx=(X.astype('f')-m[0,2])/q;yy=(Y.astype('f')-m[1,2])/q
 start=357+56*ease((416-xx)/65)*ease((j-14)/3)*ease((39-j)/4)
 w=np.float32(ease((yy-start)/13)*ease((xx-160)/38))
 return cv.blendLinear(rest,warp(m,src),1-w,w)
@lru_cache(2)
def drag(i):
 rest,front,m,_,_=setupc()
 pic=background(3).copy()
 layer=rest if i>=22 else keyed(i)
 over(pic,layer);over(pic,front)
 al=255-cv.multiply(255-layer[:,:,3],255-front[:,:,3],scale=1/255)
 pic=byte(pic*vign[:,:,None]+(grain*((255-al)/255.))[:,:,None])
 tip=cigarette(pic,m,i) if i<22 else m@np.float32([610,384,1])
 ember(pic,*tip)
 return pic,255-cv.dilate(al,np.ones((3,3),'uint8')),tip
def takec(k,t=None):
 pic,mask,tip=drag(min(22,k-496))
 clip,zoom,points=v.control(3)
 clip[900:]=mask[900:]
 points[:]=[(*map(float,tip),1080/395*b.SIZE,1)]
 p=pic.copy();faces(p,3,k)
 return v.weather(p,3,k,t)
def frame(n,k,t):
 if n==0 and k<60:
  pic=v.still(0).copy();dog(pic,k)
  return v.weather(pic,0,k,t)
 if n==3:return takec(k,t)
 if any(n in ns and k>=a for _,ns,a,*_ in beats):return animate(n,k,t)
 return v.draw(n or -1,k,t)
def writer(path):
 return sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -g 48 -movflags +faststart'.split()+[str(path)],stdin=sp.PIPE)
def build():
 target=dst/'Kostymbyxorna-B5-Flow.mp4'
 tmp=dst/'.prov.mp4'
 proc=writer(tmp);count=0;last=None
 for a,end,n,role,caption in [[-60,0,0,'','']]+v.track:
  assert count==a+60
  t=v.captions(a) if caption else None
  if n!=last:print(n,count,flush=True)
  last=n
  for k in range(a+60,end+60):
   pic=frame(n,k,t);proc.stdin.write(memoryview(pic));count+=1
 proc.stdin.close()
 assert proc.wait()==0 and count==3476
 tmp.replace(target)
 shutil.copyfile(root.parent/'Kostymbyxorna-B5.srt',target.with_suffix('.srt'))
if __name__=='__main__':build()
