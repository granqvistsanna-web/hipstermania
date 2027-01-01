"""Målade ansiktsbyten, replikkarta och regi. Alla tider i sekunder, 24 b/s."""
from pathlib import Path
import numpy as np, cv2 as cv, sys, os, re, bisect
from functools import lru_cache
code=Path(__file__).resolve().parent
root=code.parents[1]
sys.path.insert(0,str(root/'flow/fem/v2'))
from scen import *
cv.setNumThreads(2)
assert m.style['default']=='polished'
sheets=root.parents[1]/'characters'
def sheet(j,n):return cv.imread(str(sheets/('ingrid' if j else 'emma')/'sheets'/n))
# Reuse the printed mouth shapes at their own aspect ratio.
lips=[]
for j,items in enumerate([[(744,348,90,74,32),(1180,340,116,67,39),(240,757,64,58,22),(735,797,62,52,22),(1158,756,98,36,35)],[(724,331,58,49,26),(1181,361,87,43,38),(245,815,41,38,19),(730,793,66,48,29),(269,320,74,30,34)]]):
 src=sheet(j,'03-Tal.png')
 parts={}
 for key,(cx,cy,w,h,d) in zip('aborf',items):
  p=src[cy-h//2:cy+h//2,cx-w//2:cx+w//2].copy()
  b,g,r=cv.split(p.astype('f'))
  mask=clamp((np.minimum(g,b)*.12+147-g)/32)*clamp((b-g+13)/20) if not j else np.maximum(clamp((106-g)/23),clamp((b-g+13)/20))
  contours,_=cv.findContours(np.uint8(mask>.35),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
  z=np.zeros(mask.shape,'uint8');cv.drawContours(z,[max(contours,key=cv.contourArea)],-1,255,-1)
  p=cv.resize(np.dstack((p,cv.GaussianBlur(z,(3,3),.65))),(d,round(h*d/w)),interpolation=cv.INTER_AREA)
  parts[key]=p
 lips.append(parts)
worried=read('Montage/Grepp.png')[231:261,968:1124,:3].copy()
wb,wg,wr=cv.split(worried.astype('f'))
walpha=clamp((wg-164)/31);walpha[:,:14]=0;walpha[:11,:23]=0;walpha[:,139:]=0
worried=np.dstack((worried,np.uint8(255*walpha)))
shut=sheet(1,'02-Uttryck.png')[684:719,133:316]
shut=cv.resize(np.dstack((shut,np.uint8(255*clamp((128-shut[:,:,2].astype('f'))/38)))),(145,26),interpolation=cv.INTER_AREA)
def overlay(a,p,x,y):
 paste(a[:,:,:3],p,x,y)
 a[:,:,3]=np.uint8(255*include(a[:,:,3].astype('f')/255,p,x,y))
def erase(p,mask):
 p[:,:,:3]=cv.inpaint(p[:,:,:3],np.uint8(mask),3,cv.INPAINT_TELEA)
@lru_cache(None)
def expression(j,gaze,brow,mouth):
 a=normal[j].copy();h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
 if not j:
  # Glasses remain an independent opaque rim around the original painted lenses.
  if gaze=='blink':a=eyes[0].copy()
  else:
   if gaze=='wide':a[lens]=question[0][lens]
   if gaze in ['down','far','mid']:
    for px,py,tx in [(94,70,68),(188,66,166)]:
     p=a[py:py+12,px-7:px+7].copy()
     # Recover the painted pupil separately from its lid.
     ink=clamp((178-p[:,:,2].astype('f'))/72)
     a[py:py+12,px-7:px+7,:3]=a[py+11:py+23,px-7:px+7,:3]
     dest=tx+{'down':0,'far':-16,'mid':12}[gaze]
     overlay(a,np.dstack((p[:,:,:3],np.uint8(255*ink))),dest-7,py)
   if brow:
    for x0,y0 in [(40,30),(148,26)]:
     p=a[y0:y0+20,x0:x0+48]
     mask=clamp((128-p[:,:,2].astype('f'))/42);mask[:,44:]=0;mask[:,:1]=0;mask[:1]=0
     cnts,_=cv.findContours(np.uint8(mask>.25),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
     mid=max(cnts,key=cv.contourArea)
     z=cv.drawContours(np.zeros(mask.shape,'uint8'),[mid],-1,1,-1)
     mask*=cv.dilate(z,np.ones((3,3),'uint8'))
     q=np.dstack((p[:,:,:3].copy(),np.uint8(mask*255)))
     erase(p,cv.dilate(np.uint8(mask>.1),np.ones((3,3),'uint8')))
     overlay(a,q,x0,y0+(-4 if brow>0 else 5))
  cx,cy=121,149
  a[132:,89:148]=normal[0][132:,89:148]
  a[138:162,95:144,3]=0
  if mouth in ['smile','flat']:
   p=(normal if mouth=='smile' else question)[0]
   a[138:162,95:144]=p[138:162,95:144]
 else:
  if gaze=='wide':a[37:78]=question[1][37:78]
  if gaze=='down':a[37:80]=eyes[1][37:80]
  if gaze=='blink':
   a[41:76,:,3]=0
   overlay(a,shut,6,40)
  if gaze in ['right','mid']:
   p=eyes[1][38:78].copy()
   a[38:78]=cv.flip(p,1)
  if brow==2:
   a[:38,:,3]=0
   overlay(a,worried,0,1)
  elif brow:
   p=a[8:37].copy()
   a[5:38,:,3]=0
   a[8-5*brow:37-5*brow]=p
  cx,cy=73,157
  if mouth=='smile':a[140:,41:106]=eyes[1][140:,41:106]
  if mouth not in ['smile','flat']:a[141:,41:106,3]=0
 if mouth in lips[j]:
  p=lips[j][mouth]
  overlay(a,p,cx-p.shape[1]//2,min(h-p.shape[0],cy-p.shape[0]//2))
 if j:
  # Keep the far eye foreshortened at the new angle and behind the hairline.
  # Preserve the bridge, mouth, near eye and freckles at native scale.
  patch=a[:82,:66].copy()
  patch[:,:3,3]=0
  patch[68:,:10,3]=0
  a[:78,:66,3]=0
  a[:82,10:66]=cv.resize(patch,(56,82),interpolation=cv.INTER_AREA)
  a[:32,:22,3]=0
 return a
rows=[line.split(' ',3) for line in (root/'tiktok/text.txt').read_text().splitlines()]
frames=[round(float(row[0])*24) for row in rows]
def cue(n):return bisect.bisect_right(frames,n)-1
def intervals(t,ls):return any(a<=t<b for a,b in ls)
# Stops and weights of Swedish vowel groups. A comma or an ellipsis gets a rest.
speech={}
for i,(row,start,end) in enumerate(zip(rows,frames,frames[1:])):
 if len(row)<4:continue
 who=int(row[2]=='I')
 syll=[]
 for word in row[3].lower().replace('|',' ').split():
  if word.startswith(('m','b','p')):syll.append(('-',.38))
  vowels=re.findall('[aeiouyåäö]+',word)
  for k,v in enumerate(vowels):
   syll.append((dict(a='a',ä='b',e='f',i='b',o='o',u='r',y='r',å='o',ö='r')[v[0]],1.15 if not k else .85))
  if not vowels:syll.append(('-',.9))
  if word.endswith(('…',',')):syll.append(('-',1.9 if '…' in word else .75))
  elif len(vowels)>1 or len(word)>3:syll.append(('-',.38))
 if row[3]=='Mm?':syll=[('f',1),('-',2)]
 if row[3]=='Mm.':syll=[('-',1)]
 if row[3]=='Ja?':syll=[('a',.6),('f',.3),('-',1.5)]
 ln=end-start
 duration=ln-max(3,min(10,round(ln*.14)))
 weights=np.array([v for s,v in syll])
 loc=np.rint(np.cumsum(weights)*duration/weights.sum()).astype(int)
 for (vis,_),a,b in zip(syll,[0,*loc[:-1]],loc):
  if vis!='-':
   for h in range(start+1+a,start+1+min(b,a+6)):speech[h,who]=vis
blink=[[9.53,117.13,124.72,132.79,5.8,12.58,16.3,20.2,25.36,29.28,33.78,35.35,40.5,43.45,47.41,51.58,53.42,55.85,59.88,62.91,65.53,68.2,71.8,75.44,78.95,82.48,84.63,88.18,91.74,94.93,99.8,102.4,106.64,108.98,112.8,115.91,120.9,122.75,126.63,128.52,135.37,140.52,143.43],
 [118.48,130.65,133.72,4.85,7.77,12.32,16.96,19.77,23.91,27.34,29.43,31.61,35.18,37.39,40.93,44.82,49.34,52.46,55.21,58.74,62.37,66.6,70.02,73.43,76.8,80.4,84.7,87.81,91.99,96.78,100.63,103.38,107.32,111.67,114.3,116.26,121.39,127.51,128.13,136.2,139.76,142.79]]
def act(n,j):
 t=n/24;g='side';b=0;mo='flat'
 if not j:
  if intervals(t,[(5.07,11.44),(12.95,16.39),(20.36,23.6),(30.75,32.85),(35.36,37.88),(42.9,46.19),(51.65,53.92),(55.56,56.72),(60.1,61.25),(63.45,64.7),(75.76,76.64),(78.08,79.7),(84.6,94.99),(100.2,101.39),(108.73,109.86),(116.4,119.87),(122.8,127.1),(128.59,135.46),(139,140.44)]):g='down'
  if intervals(t,[(16.8,17.92),(24,24.6),(32.94,34.65),(56.92,58.43),(65.96,67.26),(69.07,69.91),(78.26,79.1),(95.1,97.37),(105.12,106.64),(119.98,120.76),(127.21,128.45),(140.72,141.59)]):g='wide';b=1
  if intervals(t,[(36.28,38.3),(87,94.88),(97.37,100.2),(110,111.67),(134,137.1)]):b=-1
  if intervals(t,[(4,19.5),(24,25.5),(28.2,31.38),(43.48,58.4),(62.2,63.84),(66,67.9),(72,82.73),(101.43,105.6),(105.91,108.54),(113.4,116.4),(119.9,122.82),(126.4,128.7),(143,145)]):mo='smile'
 else:
  if intervals(t,[(4.9,10.6),(15.58,16.96),(19.2,29.39),(31.49,37.4),(39.88,40.95),(51.14,52.3),(60.3,61.3),(76.25,77.04),(89.18,92.03),(101.32,102.2),(116.19,120.4),(123.35,127.45),(135.53,140.65)]):g='down'
  if intervals(t,[(128.18,129.5)]):g='right'
  if intervals(t,[(11.3,12.4),(37.45,39.86),(52.35,53.41),(54.28,55.18),(58.6,59.66),(66.37,67.8),(95.7,96.7),(104.57,107.19),(107.53,108.74),(112.3,113.5),(127.5,128.15)]):g='wide';b=1
  if intervals(t,[(37.45,43.1),(82.2,86.2),(94.8,100.18),(106.97,110.61),(136.4,140.77)]):b=2
  if intervals(t,[(6.63,8.2),(14.6,18.7),(28.3,31.52),(46.82,50.43),(54.55,56.02),(73.4,81.89),(110.84,112.3),(119.59,123.5),(126.66,127.93),(141.86,145)]):mo='smile'
 # The messages now play over faces. Change focus before the other woman does.
 if not j:
  if 8.6<=t<9.5:g='wide';b=1
  if 9.5<=t<10.68:g='down'
  if 10.68<=t<11.2:g='side'
  if 14.19<=t<15.9:g='side';b=1
  if 117.22<=t<118.85:g='down'
  if 118.85<=t<119.6:g='wide';mo='smile'
  if 124.76<=t<126.4:mo='smile';b=1
  if 131.6<=t<132.64:mo='smile'
  if 132.92<=t<134.7:b=-1;mo='flat'
 else:
  if 116.9<=t<118.6:g='down';b=1
  if 118.64<=t<119.6:g='side';mo='smile'
  if 129.5<=t<130.8:g='down';b=1
  if 130.8<=t<131.6:g='side';b=2
  if 131.6<=t<133.86:g='down'
  if 133.86<=t<134.7:g='side';b=2
 if any(0<=n-round(at*24)<3 for at in blink[j]) or intervals(t,[(121.82+j*.12,122.45+j*.28),(143.32-j*.37,145)]) or (not j and 135.7<=t<138.85):g='blink'
 mo=speech.get((n,j),mo)
 if intervals(t,[(121.86+j*.13,122.7+j*.32),(143.34-j*.34,144.76)]) and n%10<6:mo='b'
 return g,b,mo
if __name__=='__main__':
 for j,lay in enumerate([emma,rest]):
  result=[]
  for g,b,mo in zip(['side','wide','down','blink','side','down','side','wide'],[0,1,0,0,-1,2 if j else 1,0,2 if j else -1],['smile','a','o','flat','b','r','f','flat']):
   f=lay[0].copy();paste(f,expression(j,g,b,mo),*[(312,387),(194,367)][j])
   result.append(f[335:575,152:392] if j else f[360:600,304:544])
  cv.imwrite(str(temp/('face%d.jpg'%j)),np.vstack((np.hstack(result[:4]),np.hstack(result[4:]))),[1,97])
