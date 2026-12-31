from meta import *
import cv2 as cv, numpy as np,sys
import film as f
import math,subprocess as sp, functools,bisect,os
from pathlib import Path
project=Path(__file__).resolve().parents[2]
@functools.lru_cache(maxsize=4)
def source(k):
 c=cv.VideoCapture(str(project/'Klipp-001'/'Urval'/(k+'.mp4')))
 images=[c.read()[1] for _ in range(96)]
 assert images[-1] is not None, k
 c.release()
 return images
def frame(k,t):return source(k)[t]
plates=cv.VideoCapture('full/miljo.mp4')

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
 n=bisect.bisect_left(ids,i)
 if round(plates.get(1))!=n:plates.set(1,n)
 ok,a=plates.read();assert ok,i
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
@functools.lru_cache(maxsize=92)
def matte(k,t):
 z=frame(k,t)
 b,g,r=cv.split(z.astype('int16'));a=np.clip((g-np.maximum(b,r)-33)/130.,0,1).astype('float32');a*=np.clip((g-150)/54.,0,1).astype('float32')
 a=cv.GaussianBlur(a,(3,3),.65)
 c=z.astype('float32');c[:,:,1]=np.where(a>.02,np.minimum(g,np.maximum(r,b)+15),g)
 c=c*np.float32([.85,.78,.88])+np.float32([19,2,5]);c*=1-a[:,:,None]
 return cv.convertScaleAbs(np.dstack((c,a*255)))
def blend(bg,k,t,z,dx,dy):
 img=matte(k,t)
 if k=='T39' and t==95 and z>3:img=img[:,:311]
 x0=max(0,int(dx)-4);x1=min(W,int(dx+z*img.shape[1])+5)
 y0=max(0,int(dy)-4);y1=min(H,int(dy+z*img.shape[0])+5)
 if x0>=x1 or y0>=y1:return
 roi=bg[y0:y1,x0:x1]
 lay=cv.warpAffine(img,np.float32([[z,0,dx-x0],[0,z,dy-y0]]),(x1-x0,y1-y0),borderValue=(0,0,0,255))
 b,g,r,a=cv.split(lay)
 cv.multiply(roi,cv.merge([a]*3),roi,scale=1/255)
 cv.add(roi,cv.merge([b,g,r]),roi)
def phone(bg,j):
 t=round(ramp(j,1627,0,1638,44,1641,52,1657,95))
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
  if 4522<=j<4550:down=ramp(j,4522,1.55,4548,0)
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
   if 3919<=j<3940:gaze=ramp(j,3919,.86,3930,-.9);blink=max(0,1-abs(j-3925)/2)
   who,m=f.lips[i];h,w=(m or [0,6])[:2] if who=='K' else (0,6)
  else:
   h,w=(caps.get(i) or [0,6])[:2];blink=max(0,1-abs(j-3574)/2)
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
def compose(j,orig):
 if j>=5324 or shots[j]==['-']:return orig
 i=round(C[j][0],4);bg=getbg(i)
 if j<5180:_,cx,ww,by=cams[i];s=W/ww
 if 3737<=j<4117 and 'T29' in shots[j] or ('T32' in shots[j] or 'T33' in shots[j]):
  seam=round(W/2+(562-cx)*s)
  y1=max(0,round(H+(12-by)*s));y2=min(H,round(H+(367-by)*s))
  cv.line(bg,(seam,y1),(seam,y2),(42,17,26),max(2,round(3*s)),cv.LINE_AA)
  cv.line(bg,(seam+round(1.7*s),y1),(seam+round(1.7*s),y2),(95,107,96),max(1,round(.7*s)),cv.LINE_AA)
 def add(k,t,r='',world=None,screen=None):
  nonlocal bg
  t=int(np.clip(round(t),0,95))
  if screen:z,dx,dy=screen
  else:
   if world is None:
    world=(.68,175,119,216,157) if r=='E' else (.75,166,143,441,132)
   sc,px,py,wx,wy=world
   z=s*sc;dx=W/2+s*(wx-cx)-px*z;dy=H+s*(wy-by)-py*z
  blend(bg,k,t,z,dx,dy)
  for role in r:
   x,y,ang,m=xy[k+(':'+role if k=='T39' else '')][t]
   if k in ['T30','T31']:
    l,b=skinData[k][t][0][1:3]
    x,y=l+67,b+53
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
   f.draw(bg,role,i,X,Y,Z,ang,(-1 if rev else side))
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
 def a(u,v):return ramp(j,u,0,v-1,95)
 def E(k='tal',world=None):add('Emma-'+k,47-47*math.cos((j-1017)*math.pi/87),'E',world)
 def I(k='tal',world=None):add('Ingrid-'+k,47-47*math.cos((j-1059)*math.pi/84),'I',world)
 def knocks(k,t,wx=450):add(k,t,'I',(.79,125,170,wx,135))
 def two(t=0,x=270,y=157):add('T34',t,'E',(.963,177,86,x,y))
 def card(k,t,wx=397):add(k,t,'I',(.82,125,170,wx-6,151))
 if j<1325:
  if 'AE' in shots[j]:E()
  if 'AI' in shots[j]:I()
 elif j<1627:
  if 'AE' in shots[j]:E('tal' if j<1386 else 'lyssna')
  if j<1415:add('T00',ramp(j,1325,0,1370,47,1386,73,1396,95),'I')
  elif j<1436:add('T01',a(1415,1436),'I')
  elif j<1510:add('T02',a(1436,1510),'I')
  else:add('T03',ramp(j,1514,0,1574,95,1589,95,1621,0),'I')
 elif j<1658:phone(bg,j)
 elif j<1741:E()
 elif j<1763:add('T03',a(1741,1763),'I')
 elif j<1793:add('T14',a(1763,1793),'I',(.75,174,143,441,132))
 elif j<1815:add('T15',a(1793,1815),'I',(.75,174,143,441,132))
 elif j<2145:
  if 'AE' in shots[j]:E('lyssna' if 1874<=j<1938 else 'tal')
  if 'AI' in shots[j]:I()
 elif j<2183:add('T13',a(2145,2183),'E')
 elif j<2359:
  if 'T16' in shots[j]:add('T16',ramp(j,2183,0,2235,45,2260,47,2323,95),'E')
  I('lyssna')
 elif j<2427:E()
 elif j<2500:knocks('T17',ramp(j,2427,13,2440,34,2454,53,2499,95),432)
 elif j<2558:knocks('T18',a(2515,2558),432)
 elif j<2615:E()
 elif j<2734:knocks('T19',ramp(j,2615,22,2621,35,2629,59,2640,79,2733,95),463)
 elif j<2858:
  if 'T12' in shots[j]:add('T12',ramp(j,2734,0,2775,49,2828,50,2857,95),'E')
  I('tal')
 elif j<2891:knocks('T19',ramp(j,2858,10,2870,35,2880,59,2890,80),463)
 elif j<3125:
  if 'AE' in shots[j]:E()
  if 'AH' in shots[j]:I('lyssna')
 elif j<3260:
  add('T21',ramp(j,3194,0,3208,37,3238,85,3259,95),'G',(.64,182,124,66,79))
  I('lyssna')
  add('T20',ramp(j,3162,0,3200,33,3227,54,3259,95),'E')
 elif j<3280:E('vila');I('vila')
 elif j<3327:knocks('T22',a(3280,3327),462)
 elif j<3367:add('T23',a(3327,3367),screen=(2.65,-177,-225))
 elif j<3407:add('T24',a(3367,3407),'E',screen=(4.6,-146,-1025))
 elif j<3522:add('T25',ramp(j,3407,0,3461,72,3483,95),'E',(.68,175,119,209,155))
 elif j<3538:add('T12',a(3522,3538),'E')
 elif j<3635:
  E('lyssna',(.71,175,119,277,148));I('tal',(.79,166,143,438,126))
  add('T26',ramp(j,3558,0,3592,33,3626,95),'K',(.78,182,154,106,200))
 elif j<3682:add('T27',a(3635,3682),screen=(2.04,-295,268))
 elif j<3737:add('T28',a(3682,3737),screen=(2.68,-492,146))
 elif j<3784:card('T29',a(3737,3784))
 elif j<3811 or 3874<=j<3919 or 4054<=j<4117:
  two(0,261,158);card('T29',95)
 elif j<3874:add('T30',a(3811,3874),'G',(.97,184,124,398,138))
 elif j<3940:add('T31',a(3919,3940),'G',(.97,184,124,398,138))
 elif j<3957:card('T32',a(3940,3957))
 elif j<3977:card('T33',a(3957,3977))
 elif j<4030:two(a(3977,4030),457,166)
 elif j<4054:card('T33',95)
 elif j<4191:
  u=ramp(j,4117,0,4131,12,4149,42,4166,95)
  if 4131<=j<4149:add('T35',u,'E',screen=(3.45,-328,-1140))
  else:
   add('T35',u,'E',(.49,168,621,245,342))
   add('T36',u,'I',(.51,167,621,439,336))
   if j>=4149:add('T37',a(4149,4191),'V',screen=(2.24,ramp(j,4149,-762,4175,-468,4190,-366),442))
 elif j<5180:
  if 'T38' in shots[j]:
   t=ramp(j,4317,0,4331,18,4406,19,4505,49,4522,50,4555,95)
   add('T38',t,'V',(.89,184,94,324,121))
  elif j<4317:add('T31',95,'G',(.95,184,124,393,167))
  elif j<4406:two(0,263,154);card('T29',0,449)
  elif j<4522:add('T34',0,'E',screen=(6.65,-828,-980))
  elif j<4648:two(0,292,154)
  elif j<4738 or 4796<=j<4816:add('T08',0,'I')
  elif j<4796:two(0,211,154)
  elif j<4845:add('T39',ramp(j,4816,0,4824,35,4830,57,4844,95),'EI',(1.315,320,81,317,164))
  else:add('T39',95,'E',(1.23,218,78,213 if j in range(4951,5040) else 289,154))
 else:
  z=2.91 if j<5260 else 3.13
  u=round((j-5180)*1.12)%96
  add('T43',u,'I',screen=(z,542-166*z,620-105*z))
  add('T42' if j<5260 else 'T44',a(5180,5260) if j<5260 else a(5260,5324),'E',screen=(z,182-185*z,744-76*z))
 if i in subs:
  l,t,r,b=[round(n*W/1080) for n in subs[i][:4]]
  bg[t-2:b+2,l-2:r+2]=orig[t-2:b+2,l-2:r+2]
 return bg
