import os,sys,cv2 as cv,numpy as np,json,subprocess as sp,math
from cache import asset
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
 if k not in cache:cache[k]=(cv.VideoCapture(asset('flow-001/Klipp-001/Urval/'+k+'.mp4')),-1,None)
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
import emma
def draw(img,role,i,x,y,z,ang,side,j):
 assert role=='E'
 emma.draw(img,poses[i,role],lips.get(i,(None,None)),x,y,z,ang,side,j)
