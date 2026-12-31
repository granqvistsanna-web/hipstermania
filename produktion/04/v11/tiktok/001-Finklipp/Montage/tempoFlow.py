from cache import asset
import props
placed={}
records=None
from paper import finish_hair,finehair,neutralise,hairlight
from light import paintlight,room
from sheet import *
import film as f
import math,subprocess as sp, functools,bisect,os
from track import frame
from hair import cel,centre,motion,tracks
import spel,reflex,ansats
from typotempo import dest
cv.setNumThreads(2)
W,H=720,1280
skinData=json.load(open('full/skin.json'))
xy=json.load(open('full/xy.json'));caps={r[1]:r[2] for r in json.load(open('full/cap.json')) if r[0]=='cap'}
f.poses.update(poses)
for key,row in f.poses.items():
 row[9:13]=[v or 0 for v in row[9:13]]
ids=sorted(set(map(int,open('full/ids').read().split())))
f.lips={round(i,4):(w,m) for i,(w,m) in f.lips.items()}
FB=[cv.imread('full/fb%d.png'%q) for q in (0,20)]
def ramp(x,*pts):return np.interp(x,pts[::2],pts[1::2])
@functools.lru_cache(maxsize=12)
def plate(i):
 a=cv.imread(asset('frames/t%d.jpg'%i));assert a is not None,i
 return a
for i in list(cams):
 start=cams[i][0]
 if start in (3526,3580):
  u=np.clip((i-3580)/34,0,1);dw=479*.054*u*u*(3-2*u)
  cams[i]=[start,271-.1*dw,479-dw,506-.4*dw*16/9]
 if start==4804:
  u=np.clip((i-4804)/16,0,1);dw=408*.031*u*u*(3-2*u)
  cams[i]=[start,329+.04*dw,408-dw,526-.42*dw*16/9]
def getbg(i):
 p=bisect.bisect_left(ids,i);u=ids[p]
 if u==i:return plate(u).copy()
 l=ids[p-1];d=(i-l)/(u-l)
 if i in cams and cams[i]!=cams[l]:
  _,x,w,b=cams[i];_,x0,w0,b0=cams[l];s=w0/w
  return cv.warpAffine(plate(l),np.float32([[s,0,W*(.5*(1-s)+(x0-x)/w)],[0,s,H*(1-s)+W*(b0-b)/w]]),(W,H),borderMode=cv.BORDER_REPLICATE)
 return cv.addWeighted(plate(l),1-d,plate(u),d,0)
@functools.lru_cache(maxsize=24)
def matte(k,t):
 if k.startswith('pub/'):
  from source720 import raw
  k=k[4:]
  z=raw(k,t)
 else:z=cel(k,t)
 b,g,r=cv.split(z)
 # Rensa gröna kanter även längs Emmas mörka hår, utan att färga om burkar och kläder.
 excess=cv.subtract(g,cv.max(b,r))
 a=np.clip((excess.astype('float32')-12)/151,0,1)
 # Slots är också grön. Nyckla enbart skärmen och dess antialiasade kant.
 outer=cv.dilate(((g>173)&(excess>94)).astype('uint8'),np.ones((9,9),np.uint8))
 a*=np.clip((g.astype('float32')-52)/117,0,1)*outer
 top=finehair(k,b,g,r,a)
 edge=cv.dilate(a,None)
 a=cv.GaussianBlur(cv.addWeighted(a,.68,edge,.32,0),(3,3),.56)
 detail=cv.addWeighted(z,1.26,cv.GaussianBlur(z,(5,5),1.2),-.26,0)
 c=detail.astype('float32')
 halo=cv.dilate(edge,None)>.015
 c[:,:,1]=np.where(halo,np.minimum(c[:,:,1],.46*c[:,:,0]+.54*c[:,:,2]),c[:,:,1])
 neutralise(c,top)
 c=paintlight(c,a,k);finish_hair(c,k,z,t)
 hairlight(c,z,k,t)
 if k in ('T39','T45','T09'):
  # Minska en gulgrön kant på händer vid rörelseoskärpa.
  part=c[240:660,390:940]
  b0,g0,r0=cv.split(part)
  m=np.clip((r0-78)/41,0,1)*np.clip((r0-g0-8.)/16.,0,1)*np.clip((g0-b0-20.)/22.,0,1)
  part[:,:,1]-=m*(g0-b0-13)*.54
  part[:,:,0]+=m*(g0-b0-13)*.46
 c=np.clip(c,0,255)
 props.prepare(k,t,z,a,c)
 if k=='T28':
  x,mask,inside=props.handoff(z,t,0,0,0)
  a[inside]=1-mask[inside]
 c*=1-a[:,:,None]
 return cv.convertScaleAbs(np.dstack((c,a*255)))
def blend(bg,k,t,z,dx,dy,j=None,role=None):
 img=matte(k,t)
 if k in ('T35','T36'):img=ansats.rotate(img,j,k)
 if k=='T45':
  # Halvorna skiljs bara i det gröna mellanrummet. Ingen förkortning av armarna.
  if role=='I':
   img=cv.copyMakeBorder(img[:,649:],0,38,0,0,cv.BORDER_REPLICATE);dx+=649*z*.5
  else:img=img[:,:649]
 if role=='EI' and k in ('T09','T39'):
  img=cv.copyMakeBorder(img,0,36,0,0,cv.BORDER_REPLICATE)
 if k=='T39' and t==95 and z>3:img=img[:,:622]
 z=z*.5
 x0=max(0,int(dx)-4);x1=min(W,int(dx+z*img.shape[1])+5)
 y0=max(0,int(dy)-4);y1=min(H,int(dy+z*img.shape[0])+5)
 if x0>=x1 or y0>=y1:return
 roi=bg[y0:y1,x0:x1]
 lay=cv.warpAffine(img,np.float32([[z,0,dx-x0],[0,z,dy-y0]]),(x1-x0,y1-y0),borderValue=(0,0,0,255))
 b,g,r,a=cv.split(lay)
 cv.multiply(roi,cv.merge([a]*3),roi,scale=1/255)
 cv.add(roi,cv.merge([b,g,r]),roi)
def phone(bg,j):
 t=round(ramp(j,1627,0,1639,48,1651,95))
 scale=3.63;dx=360-304*scale;dy=632-166*scale
 blend(bg,'T04',t,scale,dx,dy)
 z=frame('T04',t)
 pts=np.float32([[219,63],[358,44],[391,266],[255,286]])*scale+[dx,dy]
 fb=FB[int(j>=1639)]
 M=cv.getPerspectiveTransform(np.float32([[0,0],[799,0],[799,1329],[0,1329]]),pts.astype('float32'))
 img=cv.warpPerspective(fb,M,(W,H))
 mask=cv.inRange(z,(193,209,215),(255,255,255));mask=cv.warpAffine(mask,np.float32([[scale,0,dx],[0,scale,dy]]),(W,H))
 mask=cv.bitwise_and(mask,cv.inRange(img,(1,1,1),(255,255,255)))
 alpha=cv.GaussianBlur(mask,(5,5),.85);a=cv.merge([alpha]*3)
 cv.add(cv.multiply(bg,255-a,scale=1/255),cv.multiply(img,a,scale=1/255),bg)
def male(bg,r,i,x,y,z,angle,j):
 c=math.cos(math.radians(angle))*z;s=math.sin(math.radians(angle))*z
 def p(a,b):return round(x+a*c-b*s),round(y+a*s+b*c)
 ink=(33,20,45);brown=(43,30,79);paper=(196,231,255)
 def line(pts,w=2,col=ink):cv.polylines(bg,[np.int32([p(*pt) for pt in pts])],False,col,max(1,round(z*w)),cv.LINE_AA)
 def oval(a,b,w,h,col=ink,d=-1):cv.ellipse(bg,p(a,b),(max(1,round(w*z)),max(1,round(h*z))),angle,0,360,col,d if d<0 else max(1,round(d*z)),cv.LINE_AA)
 gaze,down,blink,brow=.65,0,0,0
 if r=='V':
  gaze,down,_,_,brow=extra.get((i,'guard'),[0,0,-.26,.1,0,0,0])[2:]
  if 4470<=j<4550:
   eye=ramp(j,4470,0,4483,1,4525,1,4546,0)
   gaze=.32*gaze-.62*eye;down=1.55*eye
  blink=max(0,1-min(abs(j-m) for m in [4219,4456,4548,4676,4852,4935,5090,5169])/2)
  h,w=extra.get((i,'mouth'),[0,0,'V',0,6])[3:5]
  line([(-32,-13-brow),(31,-13-brow)],6)
  line([(-31,0),(29,0)],3)
  for a in [-15,15]:
   if blink<.82:oval(a+gaze*6,2+down,2.4,3.8*(1-blink))
  line([(-2,9),(6,16),(-1,23)],2.2,brown)
  mx,my=0,36
 else:
  if r=='G':
   if (i,'listener') in extra:gaze,blink=extra[i,'listener'][4:6]

   who,m=f.lips[i];h,w=(m or [0,6])[:2] if who=='K' else (0,6)
  else:
   h,w=(caps.get(i) or [0,6])[:2];blink=max(0,1-abs(j-3574)/2)
  if r=='G':
   import kille
   kille.draw(bg,j,x,y,z,angle,h,w,gaze,blink)
   return
  for a in [-18,18]:
   if r=='G':oval(a,0,17,17,ink,3)
   line([(a-10,-9),(a+7,-12)],2.6,brown)
   line([(a-10,1),(a+10,1)],2.3)
   if blink<.75:oval(a+gaze*5,3,2.3,3.8*(1-blink))
  if r=='G':line([(-35,-2),(-49,-7)],2.8)
  line([(4,8),(14,20),(6,21)],2.2,brown);mx,my=7,34
 if h<.7:line([(mx-6,my),(mx+6,my)],2.6)
 else:
  oval(mx,my,w,h)
  if h>2.5:oval(mx,my-h*.55,w*.65,.8,paper)
def ingrid(bg,j,x,y,z,ang,rev):
 # 002-ansiktets origo är mitt mellan ögonen.
 m=cv.imread(asset('tempo/ansikten/%d.png'%j),cv.IMREAD_UNCHANGED)
 sign=-1 if rev else 1
 if rev:m=cv.flip(m,1)
 # premultiplicera före rotation för att skydda ögonlockens kontur
 b,g,r,a=cv.split(m);m=cv.merge([cv.multiply(q,a,scale=1/255)for q in (b,g,r)]+[a])
 scale=z*.862/3
 x0=max(0,round(x-scale*245));y0=max(0,round(y-scale*161))
 x1=min(W,round(x+scale*245));y1=min(H,round(y+scale*337))
 if x1<=x0 or y1<=y0:return
 M=cv.getRotationMatrix2D((150,87),-ang,scale)
 M[0,2]+=x-x0-150;M[1,2]+=y-y0-87
 a=cv.warpAffine(m,M,(x1-x0,y1-y0))
 b,g,r,t=cv.split(a);roi=bg[y0:y1,x0:x1]
 cv.multiply(roi,cv.merge([255-t]*3),roi,scale=1/255)
 cv.add(roi,cv.merge([b,g,r]),roi)
def pop(img,j):
 # Två korta utbrott från varsin öppning.
 first=j<451
 x,y=(392,834) if first else (661,844)
 k=j-(445 if first else 458)
 if k<0 or k>7:return img
 pts=[]
 for n in range(10):
  angle=math.radians(-156+12.6*n+(0 if first else 18))
  dx,dy=math.cos(angle),math.sin(angle)
  dist=(28+k*(16+(n*7)%17))*(1.4 if n in [1,4,8] else 1)
  t=round(x+dist*dx);b=round(y+dist*dy+1.6*k*k)
  if n in (1,4,8) and k<5:
   cv.line(img,(t,b),(round(t+dx*65),round(b+dy*65)),(199,244,255),9-2*k,cv.LINE_AA)
  else:cv.circle(img,(t,b),max(1,8-k),(208,242,255),-1,cv.LINE_AA)
 return img
seated=json.load(open('seated-flow.json'))
@functools.lru_cache(maxsize=2)
def seat_video(k):
 return cv.VideoCapture(asset('flow-001/Sejdeln/Sejdeln-'+k+'.mp4'))

@functools.lru_cache(maxsize=1)
def still_pub():
 cap=cv.VideoCapture(asset('flow-001/Sejdeln/Sejdeln-A.mp4'))
 ok,z=cap.read();cap.release();assert ok
 return z

def sejdeln(j):
 i=round(C[j][0],4)
 if j<5426:key,t='A',j-5324 if j<5346 else 22+j-5362
 else:key,t='A',77
 cap=seat_video(key)
 if round(cap.get(cv.CAP_PROP_POS_FRAMES))!=t:cap.set(cv.CAP_PROP_POS_FRAMES,t)
 ok,bg=cap.read()
 assert ok and bg.shape[:2]==(1280,720)
 right=still_pub()
 bg[408:506,458:]=right[408:506,458:]
 bg[506:,389:]=right[506:,389:]

 if j>=5362:
  native=cv.resize(cv.imread(asset('slut0/j%d.jpg'%j)),(W,H),interpolation=cv.INTER_AREA)
  s=.914
  v=cv.warpAffine(native,np.float32([[s,0,(1-s)*360],[0,s,(1-s)*513]]),(W,H))
  y,x=np.mgrid[200:506,187:530]
  mask=np.clip(np.minimum(np.minimum(x-187,529-x),np.minimum(y-200,505-y))/5,0,1)*min(1,(j-5361)/5)
  part=bg[200:506,187:530]
  b,g,r=cv.split(part.astype('int16'))
  mask[(y>408)&(g>b+49)&(r>145)]=0
  part[:]=part+(v[200:506,187:530].astype('float32')-part)*mask[:,:,None]
 # Ingrid sitter stilla från första till sista bild. Emmas tagning och riggens blickar lever.
 xe,ye,ae,_,xi,yi,ai,_=seated[key][t]
 xi,yi,ai,_=seated['A'][0][4:]
 f.draw(bg,'E',i,xe+3,ye+2,1.032,ae,1,j)
 ingrid(bg,j,xi-3,yi+3,1.14,ai+1.3,False)
 return bg

def sweep(j):
 # Hela bakgrunden kommer från en enda ren bild. Kaklet ligger bakom kön.
 # Följ skådespelarna med ett djupavstånd till väggen, inom det befintliga utsnittet.
 u=spel.ease(dest(j),dest(3153),dest(3216))
 x,w,b=345-96*u,389-77*u,493-80*u
 z=1.102+.163*u
 # Skylten sitter kvar ovanför texten. Inga speglade kanter eller hopfogade tapeter.
 mat=np.float32([[z,0,-68+66.4*u],[0,z,-8.-1.4*u]])
 return cv.warpAffine(plate(3137),mat,(W,H),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE),x,w,b,W/w

def gatan(n):
 # I källan byter fasaden storlek mitt i repliken. Hela promenaden använder nu
 # vidbildens kamerabana. Ta bara med dörrbladet och ljuset från den korta starten.
 bg=plate(5204+n).copy()
 if n<14:
  ljust=plate(5168+n).astype('float32')
  stangt=plate(5183).astype('float32')
  # Fäst gångjärn och tröskel i vidbildens koordinater.
  yy,xx=np.mgrid[:1280,:720].astype('float32')
  edge=np.minimum(np.minimum(xx,719-xx),np.minimum(1279-yy,yy-210))
  alpha=np.clip(edge/122,0,1)*np.clip((14-n)/3,0,1)
  diff=(ljust-stangt)*alpha[:,:,None]
  M=np.float32([[.8381,0,85.87-.293*n],[0,.8381,-40.2-.072*n]])
  delta=cv.warpAffine(diff,M,(W,H),flags=cv.INTER_CUBIC)
  bg=np.clip(bg+delta,0,255).astype('uint8')
 return bg

def single(j):
 # En enda publiceringsklocka. Ingenting interpoleras mellan videorutor.
 if j>=5517:return np.zeros((1920,1080,3),'uint8')
 if j>=5324:return sejdeln(j)
 if j<60 or 434<=j<476:
  raw=cv.imread(asset('tempo/orig/%d.jpg'%j))
  return pop(raw,j) if j>=434 else raw
 if (3327<=j<3367 or 2359<=j<2373 or 2558<=j<2576 or j==2514):
  raw=cv.imread(asset('tempo/img/j%d.jpg'%j));assert raw is not None,j
  return raw
 i=round(C[j][0],4)
 if j>=5180:bg=gatan(dest(j)-dest(5180))
 elif j<1017:
  t=i if os.path.isfile(asset('frames/t%d.jpg'%i)) else cams[i][0]
  bg=plate(t).copy()
 else:bg=getbg(i)
 if j<5180:_,cx,ww,by=cams[i];s=W/ww
 def view(which):
  nonlocal bg,cx,ww,by,s
  _,cx,ww,by=cams[which];s=W/ww;bg=plate(which).copy() if which<1053 else getbg(which)
 # Motbilder inuti meningar.
 reaction=589<=j<626 or 867<=j<891 or 1296<=j<1325 or 2201<=j<2236
 reverse=1174<=j<1223 or 1987<=j<2027 or 2689<=j<2734
 if 60<=j<101:view(3538)
 if 121<=j<146:view(163)
 if 2427<=j<2558:view(2439)
 if 2734<=j<3160:
  if 2858<=j<2891:view(2870)
  elif 2776<=j<2828 or 2976<=j<3031:view(2788)
  elif 2891<=j<2916 or 3031<=j<3090:
   view(2746)
   bg=cv.resize(bg[226:1026,96:546],(W,H),interpolation=cv.INTER_CUBIC)
   cx-=39/s;by-=254/s;s*=1.6;ww=W/s
  else:view(2746)
 if reaction:view(662)
 if reverse:view(1053)
 if 1174<=j<1296:view(1053)
 if 737<=j<807 or 1874<=j<1938 or 2260<=j<2324:view(3538)
 if 825<=j<867:view(682)
 if 1539<=j<1627:view(1584)
 if 3407<=j<3538:view(3395)
 if 3811<=j<3874:bg=getbg(round(C[3811][0]))
 if 3761<=j<3784 or 3940<=j<3977 or 4031<=j<4054:
  # Samma dörrblad under varje tryck. Låt det fjädra knappt en millimeter i sidled.
  origin=4018 if j>=4031 else 3749
  force=sum(spel.gate(j,n-2,n,n,n+4) for n in (3766,3949,3966,4034,4044))
  bg=cv.warpAffine(plate(origin),np.float32([[1,0,1.92*force],[0,1,0]]),(W,H),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
 if 2373<=j<2417:
  # Sammanhållen halvbild av Emma. Plats för både axel och väska.
  cx,ww,by=223,281,411;s=W/ww
  bg=plate(2385).copy() if 2385 in ids else getbg(2385)
 if 4775<=j<4845:view(4804)
 if 3090<=j<3260:bg,cx,ww,by,s=sweep(j)
 if 2183<=j<2260:view(662)
 if 1741<=j<1815:view(1753)
 if 4117<=j<4191 and not 4131<=j<4149:bg=plate(4105).copy()
 bg=room(bg,j)
 ansats.backdrop(bg,j)
 reflex.roomdust(bg,j)
 if 3737<=j<4117 and 'T29' in shots[j] or ('T32' in shots[j] or 'T33' in shots[j]):
  seam=round(W/2+(562-cx)*s)
  y1=0;y2=H
  cv.line(bg,(seam,y1),(seam,y2),(42,17,26),max(2,round(3*s)),cv.LINE_AA)
  cv.line(bg,(seam+round(1.7*s),y1),(seam+round(1.7*s),y2),(95,107,96),max(1,round(.7*s)),cv.LINE_AA)
 def add(k,t,r='',world=None,screen=None):
  nonlocal bg
  t=int(np.clip(round(t),0,95))
  if screen:z,dx,dy=screen
  else:
   if world is None:
    pair=ww>310 or 3125<=j<3260
    world=(.684,175,119,256 if pair else 216,157) if r=='E' else (.767,166,143,403 if pair else 441,132)
   sc,px,py,wx,wy=world
   z=s*sc;dx=W/2+s*(wx-cx)-px*z;dy=H+s*(wy-by)-py*z
  bx,by1=spel.breath(k,j)
  dx+=z*bx;dy+=z*by1
  if records is not None:
   if k=='T09' or k=='T39' and t<50:
    from overlamna import placement
    for role in r:
     body,u,xo,yo=placement(k,t,role)
     records.append((body,u,role,round(float(z),4),round(float(dx+xo*z*.5),3),round(float(dy+yo*z*.5),3)))
   else:records.append((k,t,r,round(float(z),4),round(float(dx),3),round(float(dy),3)))
  # När kortet vinklas in bakom dörrkarmen ska hörnet försvinna in i springan.
  edge=round(W/2+(562-cx)*s)+1 if k in ('T29','T32','T33') and 3737<=j<4117 else W
  edge=min(W,max(0,edge))
  if edge<W:jamb=bg[:,edge:].copy()
  blend(bg,k,t,z,dx,dy,j,r)
  if edge<W:bg[:,edge:]=jamb
  if k in ('T28','T34','T26','T27','T29','T32','T33','T09','T39','T45') or k in ('T24','T25'):
   placed.update(j=j,key=k,t=t,screen=(z,dx,dy),edge=edge)
   if k=='T28':placed['hand']=props.handoff(cel(k,t),t,z,dx,dy)[:2]
   elif k=='T34':placed['mask']=props.skin(cel(k,t))
   elif k=='T45':
    if r=='I':placed['skal']=[]
    placed['skal'].append((int(r=='I'),k,t,z,dx,dy,cel(k,t)))
   elif k in ('T09','T39'):placed['cel']=cel(k,t)
  for role in r:
   if k in ('T05','T06','T07','T09','T45'):
    x,y,ang=f.track(frame(k,t),role,k,t)
    m=.56 if len(r)>1 or k=='T45' else 1
   else:x,y,ang,m=xy[k+(':'+role if k=='T39' else '')][t]
   if k in tracks and k!='T05':
    x,y,ang=tracks[k][t]
    if k=='T43':ang-=2.2
    if k=='T31':x-=spel.key(t,42,0,74,6,95,10)
   if k in ('T32','T33'):x,y,ang,m=xy['T29'][t]
   if k=='T08':x,y,ang,m=xy[k][0]
   if motion(k,t):x,y,ang,m=centre(k,t,x,y,ang,m)
   if k in ('T35','T36'):x,y,ang=ansats.position(j,k,x,y,ang)
   if k=='T09' or k=='T39' and t<50:
    from overlamna import placement
    body,u,xo,yo=placement(k,t,role)
    if body=='T39':x,y,ang,m=xy['T39:E'][u]
    else:x,y,ang=f.track(frame(body,u),role,body,u);m=.56
    x+=xo*.5;y+=yo*.5
   X=x*z+dx;Y=y*z+dy;Z=z*m
   if not (-100*Z<X<W+100*Z and -80*Z<Y<H+80*Z):continue
   if role in 'GKV':
    male(bg,role,i,X,Y,Z,ang,j);continue
   if (i,role) not in f.poses:
    f.poses[i,role]=[0]*9+[(-.9 if 3560<=j<3682 else .8) if role=='E' else -.82,.18,0,.4,0]
   side=-1 if role=='E' and x<170 else 1
   rev=role=='I' and k in ('T17','T18','T19','T22','T29','T32','T33','T36')
   mask=k in ['T13','T00'] and 12<t<78
   if mask:
    old=bg.copy()
   if role=='I':
    if k=='T43':
     Z*=.97
    if 1793<=j<1815:ang+=ramp(j,1793,0,1802,4,1806,-5,1814,0)
    ingrid(bg,j,X+(-1 if rev else 1)*Z,Y-3.1*Z,Z,ang+(-1.3 if rev else 1.3),rev)
   else:
    f.draw(bg,role,i,X,Y,Z,ang,side,j)
   if mask:
    v=frame(k,t);b,g,red=cv.split(v.astype('int16'))
    yy,xx=np.indices(g.shape)
    oc=(g>red-12)&(g>b-20)&(g<216)&(yy>120)&(xx>95)
    oc=cv.morphologyEx(oc.astype('uint8'),cv.MORPH_CLOSE,np.ones((9,9),np.uint8))
    cnts,_=cv.findContours(oc,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    for cnt in cnts:
     if cv.contourArea(cnt)>750:cv.drawContours(oc,[cnt],-1,1,-1)
    clip=cv.warpAffine(oc,np.float32([[z,0,dx],[0,z,dy]]),(W,H),flags=cv.INTER_NEAREST)
    cv.copyTo(old,clip,bg)
 # Kö bakom Emma. Samma väntande person får sin egen reaktion först vid nicken.
 def queue():
  if not (101<=j<2734 or 3407<=j<3538):return
  if ww>425:return
  if 1627<=j<1658 or 2427<=j<2558 or 2615<=j<2689 or 3367<=j<3407:return
  left=cx-ww*.5
  if left>212:return
  # Behåll lite luft mellan hakor och låt axlar överlappa i djupet.
  tx=168 if ww>310 else 111
  if 2373<=j<2417:tx=92
  base=bg.copy()

  add('T21',0,'G',(.54,182,124,tx,101))
  band=min(W,round((tx+83-left)*s))
  if band>0:
   part=bg[:,:band]
   far=cv.GaussianBlur(part,(9,9),2.1)
   cv.addWeighted(far,.71,base[:,:band],.29,-3,part)
 queue()
 def a(u,v):return ramp(j,u,0,min(u+95,v-1),95)
 def E(k='tal',world=None):
  key,time=spel.emma_take(j)
  add(key,time,'E',world)
 def I(k='tal',world=None):
  key,time=spel.ingrid_take(j)
  add(key,time,'I',world)
 def knocks(k,t,wx=450):
  # Ge dörrens kant samma position som knogarna vid anslaget.
  pos=610 if k in ('T17','T18') else 586
  x=round(W/2+(pos-cx)*s)
  if k in ['T17','T18','T19']:
   if 0<x<W:
    region=bg[:,x:]
    cv.addWeighted(region,.68,np.full_like(region,(76,70,21)),.32,0,region)
    cv.line(bg,(x,0),(x,H),(57,41,20),4,cv.LINE_AA)
    cv.line(bg,(x+4,0),(x+4,H),(90,85,42),2,cv.LINE_AA)
  add(k,t,'I',(.79,125,170,wx,135))
  if k in ['T17','T18','T19']:
   q=j-max([u for u in [2440,2621,2629,2870,2880] if u<=j]+[-100])
   if 0<=q<3:
    v=frame(k,round(t));b,g,r=cv.split(v.astype('int16'))
    yy,xx=np.where((r>180)&(g>90)&(b>70)&(r>g+30)&(np.indices(g.shape)[0]<350))
    y=round(H+(135+.79*(np.median(yy[xx>xx.max()-16])-170)-by)*s)
    for dx,dy in [(-.75,-1),(.29,-1),(.78,-.44)]:
     def impact(r):return round(x+(27+q*7+r)*dx),round(y+(35+q*7+r)*dy)
     cv.line(bg,impact(0),impact((17 if k=='T17' else 28)-q*5),(179,224,255),4-q,cv.LINE_AA)
 def two(t=0,x=270,y=157):add('T34',t,'E',(.963,177,86,x,y))
 def card(k,t,wx=397):add(k,t,'I',(.82,125,170,wx-6,151))
 if reaction:I('lyssna')
 elif reverse:E('lyssna')
 elif j<381:
  if j<146:add('T05',16+dest(j)-dest(70),'E',(.68,175,119,252 if j<101 else 216,157))
  if 193<=j<241:add('T06',ramp(j,193,9,200,21,216,51,226,65,240,89),'E')
  if 292<=j<345:add('T07',ramp(j,292,4,311,31,323,45,344,69),'E')
  if j<101 or 146<=j<193 or 227<=j<292 or j>=345:
   t=0 if j<345 else ramp(j,345,22,352,43,360,51,375,88)
   add('T08',t,'I',(.75,166,143,398 if j<101 else 415 if 227<=j<241 else 441,132))
 elif j<520:
  if j<434:add('T09',j-383,'EI',(1.2,320,89,336,155))
  else:
   # Samma ögonavstånd som i bilden med båda burkarna i väskan. Emma initierar skålen.
   # Senare utsträckta armar behövs aldrig när de står på rätt avstånd.
   e=round(ramp(j,480,11,504,35,505,35,510,29,519,15))
   g=round(ramp(j,480,5,504,29,505,29,519,15))
   add('T45',g,'I',(1.2,366.6,92,336,155))
   add('T45',e,'E',(1.2,290.5,73.5,336,155))
 elif j<589:
  # En fråga utan återspolning. Låt handen vila i den sista öppna posen.
  add('T12',min(54,6+j-520),'E')
 elif j<646:I('lyssna')
 elif j<737:E()
 elif j<807:E();I('lyssna')
 elif j<867:E()
 elif j<928:E();I('lyssna')
 elif j<1017:I()
 elif j<1325:
  if 'AE' in shots[j]:E()
  if 'AI' in shots[j]:I()
 elif j<1627:
  if 'AE' in shots[j] or 1539<=j<1548:E('tal' if j<1386 else 'lyssna')
  if j<1409:add('T00',j-1327+6,'I')
  elif j<1436:add('T01',j-1409+4,'I')
  elif j<1510:add('T02',79+min(16,max(0,j-1446)),'I')
  else:
   # Sammanhängande ut- och tillbakarörelse. Ingrid väntar ut Emmas omprövning.
   add('T03',min(95,57+j-1510,95+1588-j),'I')
 elif j<1658:phone(bg,j)
 elif j<1741:E()
 elif j<1763:add('T03',j-1741+74,'I')
 elif j<1788:
  # Samma riktning från fickan och ut. Klipp i vilan när fingret ligger på mobilen.
  add('T14',ramp(j,1763,20,1769,26,1770,43,1787,60),'I',(.75,174,143,441,132))
 elif j<1815:
  # Byt hela kroppen i bottenläget. Handen kommer upp till munnen en gång.
  add('T15',ramp(j,1788,57,1792,48,1799,33,1805,27,1812,34),'I',(.75,174,143,441,132))
 elif j<2126:
  if 'AE' in shots[j]:E('lyssna' if 1874<=j<1938 else 'tal')
  if 'AI' in shots[j]:I()
 elif j<2183:E()
 elif j<2359:
  if j>=2260 and 'T16' in shots[j]:add('T16',18+j-2260,'E')
  I('lyssna')
 elif j<2427:add('T12',j-2373,'E',(.68,175,119,216,157))
 elif j<2462:knocks('T17',ramp(j,2427,18,2440,31,2441,33,2442,40,2461,59),432)
 elif j<2558:knocks('T18',dest(j)-dest(2462),432)
 elif j<2615:E()
 elif j<2734:knocks('T19',ramp(dest(j)-dest(2615),0,25,5,31,6,33,7,37,8,41,11,49,13,53,14,55,17,60,35,79,51,95),463)
 elif j<3090:
  # Samma överlapp från knackning till viskning. Kameran byter utsnitt, inte fötterna.
  if cx-ww*.5<215:
   add('T21',0,'G',(.64,182,124,172,80))
  E('tal',(.65,175,119,346,146))
  t=ramp(dest(j)-dest(2870),-32,0,-12,21,-1,31,0,33,2,38,4,42,6,50,9,53,10,55,13,59,36,81,50,95) if j>=2828 else 0
  knocks('T19',t,463)
 elif j<3260:
  add('T21',min(95,max(0,j-3185)),'G',(.64,182,124,172,80))
  # Håll Ingrid vänd mot dörren genom åkningen. Emma vrider sig först när hon hör killen.
  add('T20',ramp(j,3220,0,3259,39),'E',(.65,175,119,346,146))
  knocks('T19',95,463)
 elif j<3280:E('vila');I('vila')
 elif j<3327:knocks('T22',a(3280,3327),462)
 elif j<3367:raise AssertionError(j)
 elif j<3407:add('T24',j-3367+14,'E',screen=(4.26,-136,-771))
 elif j<3538:
  add('T25',ramp(j,3407,18,3437,48,3463,80,3468,85,3502,85,3537,21),'E',(.69,175,119,211,154))
 elif j<3635:
  E('lyssna',(.71,175,119,277,148));I('tal',(.79,166,143,438,126))
  add('T26',ramp(j,3559,0,3592,33,3626,95),'K',(.78,182,154,106,200))
 elif j<3682:add('T27',a(3635,3682),screen=(2.04,-295,268))
 elif j<3737:add('T28',a(3682,3737),screen=(2.68,-492,146))
 elif j<3784:card('T29',min(42,j-3737+9))
 elif j<3811 or 3874<=j<3919 or 4054<=j<4117:
  two(0,261,158)
  if j>=4054:card('T29',4119-j)
  else:card('T29',95)
 elif j<3874:add('T30',j-3811+2,'G',(.97,184,124,398,100))
 elif j<3940:add('T31',j-3919+26,'G',(.97,184,124,398,100))
 elif j<3957:card('T32',max(47,51+j-3949))
 elif j<3977:card('T33',max(44,49+j-3966))
 elif j<4030:two(a(3977,4030),457,166)
 elif j<4054:card('T33',j-4031+64)
 elif j<4191:
  add('T35',ansats.source(j,'T35'),'E',screen=ansats.body(j,'T35')[:3])
  if not 4131<=j<4149:
   add('T36',ansats.source(j,'T36'),'I',screen=ansats.body(j,'T36')[:3])
   if j>=4149:add('T37',a(4149,4191),'V',screen=(2.24,ramp(j,4149,-762,4166,-604,4175,-487,4190,-386),442))
 elif j<5180:
  if 'T38' in shots[j]:
   t=ramp(j,4478,0,4505,40,4522,41,4555,95)
   add('T38',t,'V',(.89,184,94,324,121))
  elif j<4317:add('T30',0,'G',(.95,184,124,393,139))
  elif j<4406:two(0,263,154);card('T29',0,449)
  elif j<4522:add('T34',0,'E',screen=(6.35,-790,-858))
  elif j<4648:two(0,292,154)
  elif j<4738:add('T08',0,'I')
  elif j<4775:two(0,211,154)
  elif j<4845:
   # ”Mina.” Paus. Ingrid tar initiativet på ”Våra”. Erbjudandet börjar efter ordet.
   t=max(0,j-4804)
   add('T39',t,'EI',(1.39,320,91,333,154))
  else:add('T39',95,'E',(1.23,218,78,213 if j in range(4951,5040) else 289,154))
 else:
  elapsed=dest(j)-dest(5180)
  z=2.68+.21*spel.ease(elapsed,14,86)
  u=min(95,elapsed)
  add('T43',u,'I',screen=(z,528-166*z,620-105*z))
  add('T42' if j<5260 else 'T44',u if j<5260 else j-5272+3,'E',screen=(z,198-185*z,744-76*z))
 return bg
