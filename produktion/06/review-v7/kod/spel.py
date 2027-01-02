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
  # Paint from the same cel in lens coordinates. Move only the ink below
  # each lid, before transforming the whole head. No whites on a glance.
  for px,py,center in [(94,70,66),(188,66,163)]:
   part=a[py:py+12,px-7:px+7].copy()
   ink=clamp((178-part[:,:,2].astype('f'))/72)
   # Rebuild the skin under the original pupil, retaining the actual lid.
   dst=a[py:py+12,px-7:px+7]
   under=a[py+11:py+23,px-7:px+7].copy()
   dst[:,:,:3]=blend(dst[:,:,:3],under[:,:,:3],cv.dilate(ink,np.ones((3,3),'uint8')))
   if gaze=='blink':continue
   off={'side':19,'mid':10,'down':0,'far':-12,'read':-6,'scan':8,'scroll':5}[gaze]
   tx=center+off
   dy=round((px-tx)*.048)
   ph=7 if gaze=='side' else 8 if gaze=='mid' else 10
   q=cv.resize(np.dstack((part[:,:,:3],np.uint8(255*ink))),(12,ph),interpolation=cv.INTER_AREA)
   overlay(a,q,tx-6,py+dy-1)
  if gaze in ('scroll','read','scan'):
   # Shift the lid and pupil together, tapering at the inside of the frame.
   for cx,cy in [(66,69),(174,62)]:
    shift=6 if gaze in ('scroll','read') else 4
    src=a[cy-19:cy+24,cx-45:cx+45].copy()
    sy,sx=np.mgrid[:43,:90].astype('f')
    u=clamp((45-np.abs(sx-45))/6)*clamp((19-np.abs(sy-19))/7)
    a[cy-19:cy+24,cx-45:cx+45]=cv.remap(src,sx,sy-shift*u,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
  if gaze=='blink':
   # Closed cel cut entirely inside each rim, with fixed eyebrows and bridge.
   a[lens]=eyes[0][lens]
  else:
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
from tider import rows,frames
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
# Ersätt läsrytmen endast för de repliker som har spelats in.
import json
for j,track in enumerate(json.loads((temp/'mun.json').read_text())):
 for key in list(speech):
  if key[1]==j and key[0] in range(79,1540) and j==0:del speech[key]
 for n,vis in track.items():
  if vis!='-':speech[int(n),j]=vis
blink=[[5.8,9.95,12.58,16.3,20.2,25.36,27.75,29.28,33.78,35.35,40.5,43.45,47.41,51.58,53.42,55.85,59.88,62.91,65.53,68.2,71.8,75.44,78.95,82.48,84.63,88.18,91.74,94.93,98.78,102.4,106.64,108.98,112.8,115.91,117.7,121.39,124.91,129.87],
 [4.85,7.77,12.32,16.96,19.77,23.91,27.34,29.43,31.61,35.18,37.39,40.93,44.82,49.34,52.46,55.21,58.74,62.37,66.6,70.02,73.43,76.8,80.4,84.7,87.81,91.99,96.78,100.63,103.38,107.32,111.67,114.3,116.26,119.3,121.75,126.53,128.13,132.16,135.3]]
def act(n,j):
 t=n/24;g='side';b=0;mo='flat'
 if not j:
  if intervals(t,[(6.85,7.6),(10.75,16.59),(18.97,21.07),(23.43,24.5),(26,26.8),(28.52,31.07),(49.55,51.8),(53.54,56.67),(59.02,60.87),(69.08,70.55),(80.35,81.29),(84.6,88.43),(93.2,95.26),(103.49,104.66),(117.51,118.82),(121.48,128.73)]):g='down'
  if intervals(t,[(13.21,13.8),(29.51,29.96),(55.5,56.24),(110.56,111.37),(123.01,123.67),(125.11,126.61)]):g='read'
  if intervals(t,[(123.67,124.86),(126.61,127.12)]):g='scan'
  if intervals(t,[(8.22,8.94),(27.70,27.94),(64.04,64.65),(90.03,90.71),(95.28,96.44),(108.83,110.56),(128.77,129.06)]):g='mid'
  if intervals(t,[(4.62,5.75),(14.04,15.34),(26.87,27.63),(30,33),(36.08,36.98),(41.53,42.91),(48.05,49.47),(61.6,63.4),(65.9,68.58),(75.2,76.82),(88.45,89.94),(96.08,97.93),(99.07,100.91),(105.7,106.8),(114.9,115.81),(118.69,119.94),(121.9,123.61)]):b=1
  if intervals(t,[(21.9,24.3),(55.03,56.74),(69.15,71.55),(86.75,88.24),(103.6,104.71),(124.08,128.16)]):b=-1
  if intervals(t,[(3,9.5),(14.35,17.55),(28.02,28.96),(30.19,37.41),(41.41,43.78),(46.55,49.21),(52.7,53.44),(73.88,77.24),(82.47,84.31),(97.76,101.69),(114.38,117.21),(118.51,121.42),(121.93,123.88),(135.66,138.3)]):mo='smile'
 else:
  if intervals(t,[(5.45,7.25),(11.3,16.88),(18.48,19.05),(28.76,31.42),(36.87,37.62),(44.8,45.27),(49.25,52.29),(54.05,55.75),(58.35,62.11),(64.92,66.06),(69.83,71.18),(77.23,80.64),(82.95,84.17),(93.9,95.8),(109.79,110.53),(117.35,118.88),(121.71,122.34),(125.36,128.36),(132.45,135.19)]):g='down'
  if intervals(t,[(7.78,9.12),(17.16,18.3),(32.18,33.82),(36.03,37.06),(43.48,44.56),(56.7,58.24),(73.29,74.77),(89.18,91.16),(97.91,99.07),(101.51,102.86),(111.1,111.94),(118.71,119.48),(130.32,131.37)]):g='wide';b=1
  if intervals(t,[(37.44,40.22),(45,46.84),(56.76,58.25),(86.6,88.3),(90,92.17),(101.08,104.58),(107.18,108.38),(131.36,132.5)]):b=2
  if intervals(t,[(4.55,6.12),(24.5,27.17),(29.49,30.42),(40.95,42.84),(50.93,53.13),(72.68,76.3),(81.81,85.6),(114.88,116.77),(118.4,121.73),(127.07,129.87),(134.94,138.33)]):mo='smile'
 if not j and 12.15<=t<35.9 and g in ('down','read'):
  g='scroll' if g=='down' else 'read'
 if j and 128.36<=t<129.85:b=1
 if any(0<=n-round(at*24)<3 for at in blink[j]) or (not j and t>=131.95) or (j and t>=136.21):g='blink'
 mo=speech.get((n,j),mo)
 if 136.49-j*.23<=t<138.21 and n%10<6:mo='b'
 return g,b,mo
if __name__=='__main__':
 for j,lay in enumerate([emma,rest]):
  result=[]
  for g,b,mo in zip(['side','mid','down','blink','side','read','scan','side'],[0,1,0,0,-1,2 if j else 1,0,2 if j else -1],['smile','a','o','flat','b','r','f','flat']):
   f=lay[0].copy();paste(f,expression(j,g,b,mo),*[(312,387),(194,367)][j])
   result.append(f[335:575,152:392] if j else f[360:600,304:544])
  cv.imwrite(str(temp/('face%d.jpg'%j)),np.vstack((np.hstack(result[:4]),np.hstack(result[4:]))),[1,97])
