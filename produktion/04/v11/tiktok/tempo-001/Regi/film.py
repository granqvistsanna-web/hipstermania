import os,sys,cv2 as cv,numpy as np,json,subprocess as sp,math
from pathlib import Path
cv.setNumThreads(2)
W=720;H=W*16//9
poses={};cams={};cams0={};subs={}
for t in ('96-556','556-1180'):
 for r in json.load(open('frames/poses-'+t+'.json')):
  if r[0]=='head':poses[r[1],r[2]]=r
  if r[0]=='cam':cams[r[1]]=r[3:6];cams0[r[1]]=r[2]
  if r[0]=='text':subs[r[1]]=r[3:7]
lips={i:(w,m) for i,w,m in json.load(open('frames/lips.json'))}
cache={};traces={}
def read(k,t):
 if k not in cache:cache[k]=(cv.VideoCapture('paket/Urval/'+k+'.mp4'),-1,None)
 c,u,img=cache[k];t=int(min(95,max(0,round(t))))
 if t!=u:
  if t!=u+1:c.set(1,t)
  ok,img=c.read();assert ok,(k,t)
  cache[k]=(c,t,img)
 return img.copy()
def track(z,role,k,t):
 pair=z.shape[1]>400
 x0,x1,y0,y1=(166,299,36,110) if pair and role=='E' else (360,466,39,109) if pair else (40,320,58,172) if role=='E' else (60,284,76,197)
 b,g,r=cv.split(z[y0:y1,x0:x1].astype(np.int16))
 m=((r>169)&(r-g>38)&(g>92)&(b>77)&(g-b<60)).astype('uint8')
 ys,xs=np.where(m)
 x,y=np.median(xs)+x0,np.median(ys)+y0
 if role=='I':x-=(6 if pair else 12)
 if role=='E':y-=3
 if role=='I':y-=2
 a=0
 if k=='T08':a=np.interp(t,[0,16,30,46,62,82,95],[0,0,9,13,3,0,0])
 traces.setdefault(k+'-'+role,{})[str(int(round(t)))]=[round(x,2),round(y,2),a]
 return x,y,a
def draw(img,role,i,x,y,z,ang,side):
 row=poses[i,role];look,down,blink,smile=row[9:13];w,m=lips[i];h,mw,te,to=m if w==role and m else [0,5,0,0]
 a=math.radians(ang);co=math.cos(a)*z;si=math.sin(a)*z
 def pt(u,v):return (round(x+co*u-si*v),round(y+si*u+co*v))
 def line(coords,c,t=2):cv.polylines(img,[np.int32([pt(*q) for q in coords])],False,c,max(1,round(z*t)),cv.LINE_AA)
 def oval(u,v,rx,ry,c,t=-1):cv.ellipse(img,pt(u,v),(max(1,round(rx*z)),max(1,round(ry*z))),ang,0,360,c,-1 if t<0 else max(1,round(z*t)),cv.LINE_AA)
 brown=(35,31,76);ink=(26,16,37);glass=(28,38,95);white=(193,235,255);e=role=='E'
 joy=float(np.interp(i,[512,519,531,540,545,556],[0,.25,.68,1,.96,0])) if e else 0
 for j in [-1,1]:
  u=j*(26 if e else 15);v=0;ey=1-blink
  if e:
   oval(u,0,25.7,25.7,glass,4.6);line([(u+j*24,-2),(u+j*31,-2)],glass,5)
   line([(u-13,-15-joy*2),(u-3,-18-joy*3),(u+8,-17-joy*1.8)],brown,2.4)
   if ey>.15 and not (joy>.5 and 539<=i<=543):oval(u+look*7,4+down*2,2.6,4.5*ey,ink)
   if joy>.5 and 539<=i<=543:
    line([(u-12,4),(u-7,1),(u,-.5),(u+6,.2),(u+11,3)],brown,2.75)
   else:line([(u-23,1),(u+23,1)],brown,2)
  else:
   if ey>.15:
    oval(u,2,10,3.8*ey,white);oval(u+look*6,1+down*1.6,2.7,3.3*ey,ink)
   line([(u-11,-1-j),(u+10,-1+j)],ink,2.6)
   line([(u-10,-12-j),(u+8,-13+j*3)],(60,162,232),3.7)
  for du,dv in [(4,14),(0,17),(-4,13),(-6,18)]:oval(u+du,dv,0.9,0.9,(74,104,197))
 if e:
  line([(-3,-1),(3,-1)],glass,4);line([(3*side,13),(8*side,23),(2*side,25)],brown,2.2);mx,my=side*3,40
 else:
  line([(-6*side,7),(-24*side,29),(-13*side,28)],(82,112,203),1.6);mx,my=-4*side,42
 lip=(58,19,165) if e else (101,55,156)
 if joy>.04 and h<.75:
  a=np.linspace(-1,1,25)
  u=mx+(6+7.8*joy)*a
  top=my+1-joy*2.7-(1+4*joy)*a*a-.85*a*joy
  low=top+(1-a*a)*joy*8
  def band(hi,lo,col):
   cv.fillPoly(img,[np.int32([pt(s,t)for s,t in zip(u,hi)]+[pt(s,t)for s,t in zip(u[::-1],lo[::-1])])],col,cv.LINE_AA)
  band(top-1.6,low+1.6,lip)
  if joy>.22:
   band(top,low,ink)
   band(top,top+(low-top)*.48,white)
 elif h<.75:
  line([(mx-6,my-smile*.3),(mx,my+1),(mx+6,my-smile*.3)],lip,2.7)
 else:
  oval(mx,my,mw+2,h+2,lip);oval(mx,my,mw,h,ink)
  if te>.08:oval(mx,my-h*.55,mw*.67,max(.45,te*h*.44),white)
  if to>.1:oval(mx,my+h*.58,mw*.51,to*h*.5,(104,76,225))
def blend(bg,z,f,dx,dy):
 b,g,r=cv.split(z.astype('int16'));a=np.clip((g-np.maximum(b,r)-33)/130.,0,1).astype('float32');a*=np.clip((g-150)/54.,0,1).astype('float32')
 a=cv.GaussianBlur(a,(3,3),.65)
 c=z.astype('float32');c[:,:,1]=np.where(a>.02,np.minimum(g,np.maximum(r,b)+15),g)
 c=c*np.float32([.85,.78,.88])+np.float32([19,2,5]);c*=1-a[:,:,None]
 M=np.float32([[f,0,dx],[0,f,dy]])
 layer=cv.warpAffine(np.dstack((c,a)),M,(W,H),borderValue=(0,0,0,1))
 return cv.convertScaleAbs(layer[:,:,:3]+bg*layer[:,:,3:])
def compose(i,orig):
 if i<96:
  frame=cv.resize(read('T40',(i-36)*95/59),(W,H),interpolation=cv.INTER_CUBIC)
  return frame
 idx=i if os.path.exists('frames/t%d.jpg'%i) else {182:662,277:662,381:662,470:417,487:417}.get(cams0[i],cams0[i]);bg=cv.imread('frames/t%d.jpg'%idx);assert bg is not None,i
 cx,ww,by=cams[i];s=W/ww
 def add(k,t,roles):
  nonlocal bg
  z=read(k,t);pair=len(roles)==2
  if pair:scale=1.24;px,py=320,81;wx,wy=338,153
  elif roles=='E':scale=.68;px,py=175,119;wx,wy=(229 if i<137 else 216),157
  else:scale=.75;px,py=166,143;wx,wy=441,132
  f=s*scale;dx=W/2+s*(wx-cx)-px*f;dy=H+s*(wy-by)-py*f
  if k=='Emma-Ingrid':
   for role,s0,px,py,wx,wy in [('E',.68,234,78,232,159),('I',.75,406,81,429,132)]:
    piece=z.copy()
    if role=='I':piece[:,:315]=(0,255,0)
    else:piece[:,315:]=(0,255,0)
    f=s*s0/.56;dx=W/2+s*(wx-cx)-px*f;dy=H+s*(wy-by)-py*f
    bg=blend(bg,piece,f,dx,dy)
    x,y,ang=track(z,role,k,t)
    draw(bg,role,i,x*f+dx,y*f+dy,f*.56,ang,1)
   return
  bg=blend(bg,z,f,dx,dy)
  for role in roles:
   x,y,ang=track(z,role,k,t);side=-1 if role=='E' and x<170 else 1
   draw(bg,role,i,x*f+dx,y*f+dy,f*(.56 if pair else 1),ang,side)
 def part(a,b):return 95*(i-a)/(b-a-1)
 if i<417:
  if i<182:add('T05',np.interp(i,[96,136,157,181],[0,30,61,95]),'E')
  elif 229<=i<277:add('T06',np.interp(i,[229,250,276],[29,84,95]),'E')
  elif 328<=i<381:add('T07',part(328,381),'E')
  if i<137 or 182<=i<229 or 263<=i<328 or i>=381:add('T08',np.interp(i,[96,182,229,277,328,381,417],[0,5,16,18,28,30,95]),'I')
 elif i<470:add('T09',part(417,470),'EI')
 elif i<512:
  k,t=('T10',np.interp(i,[470,486],[7,62])) if i<487 else ('T11',np.interp(i,[487,511],[7,73]))
  bg=blend(bg,read(k,t),2,0,0)
 elif i<556:add('T45',part(512,556),'EI')
 elif i<662:
  if i<611:add('T12',part(556,611),'E')
  else:add('Emma-tal',part(611,662),'E')
 elif i<682:add('Ingrid-lyssna',part(662,682),'I')
 elif i<825:
  if i<717:add('Emma-lyssna',part(682,717),'E')
  elif i<783:add('Emma-tal',part(717,783),'E')
  else:add('Emma-vila',part(783,825),'E')
 elif i<964:
  if i<903:add('Emma-Ingrid',part(825,903),'EI')
  else:
   add('Emma-tal',part(903,964),'E');add('Ingrid-vila',part(903,964),'I')
 else:add('Ingrid-tal',part(964,1053),'I')
 if i in subs:
  l,t,r,b=[round(n*W/1080) for n in subs[i]]
  bg[t-2:b+2,l-2:r+2]=orig[t-2:b+2,l-2:r+2]
 return bg
if __name__=='__main__':
 test=len(sys.argv)>1
 c=cv.VideoCapture('001.mp4')
 if not test:
  out=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -i 001.mp4 -map 0:v -map 1:a -t 42.375 -vf scale=1080:1920:flags=lanczos -c:v libx264 -threads 3 -crf 16 -preset veryfast -pix_fmt yuv420p -c:a copy -movflags +faststart ljudprov.mp4'.split(),stdin=sp.PIPE)
 samples=[]
 for i in ([int(t) for t in sys.argv[1:]] if test else range(36,1053)):
  if test:c.set(1,i-36)
  orig=cv.resize(c.read()[1],(W,H),interpolation=cv.INTER_AREA)
  img=compose(i,orig)
  if test:samples.append(cv.resize(img,(252,448),interpolation=cv.INTER_AREA))
  else:
   out.stdin.write(img.tobytes())
   if i%100==0:print(i,flush=True)
 if test:cv.imwrite('proof.jpg',np.vstack([np.hstack(samples[i:i+5]) for i in range(0,len(samples),5)]))
 else:out.stdin.close();assert out.wait()==0
 json.dump(traces,open('tracking.json','w'))
