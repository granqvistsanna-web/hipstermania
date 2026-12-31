from meta import *
from cache import asset
import numpy as np,cv2 as cv
import film as f
S=json.load(open('full/skin.json'));A={};R={}
from functools import lru_cache
@lru_cache(maxsize=3)
def tracker(k):
 c=cv.VideoCapture(asset('flow-001/Klipp-001/Urval/'+k+'.mp4'))
 assert c.isOpened(),k
 return c
@lru_cache(maxsize=16)
def frame(k,t):
 c=tracker(k)
 if c.get(1)!=t:c.set(1,t)
 ok,z=c.read()
 assert ok,(k,t)
 return z
def track(k,t,r):
 z=frame(k,t)
 if k in ['T39']:
  x,y,a=f.track(z,r,k,t);return [x,y,a,.56]
 if k in ['T00','T13','T01','T02','T03','T14','T15','T08','T12','T16','T20','T24','T25'] or not k.startswith('T'):
  x,y,a=f.track(z,r,k,t)
  if k=='T08':a=0
  if k=='T13':a=-12*np.interp(t,[0,20,40,52,75,95],[0,.1,1,1,0,0])
  return [x,y,a,1]
 _,l,b,w,h,x,y=S[k][t][0]
 if k in ['T17','T18','T19','T22','T29','T32','T33']:
  return [l+w-36,b+60,7,.94]
 if k in ['T21','T30','T31']:
  a=np.clip((x-182)*.4,0,31) if k=='T21' else 0
  return [x+12,y-15+a*.16,a,.85]
 if k=='T26':return [x+4,b+44,-6,.83]
 if k in ['T34','T35','T42','T44']:return [x+2,y-13,-8 if k=='T34' and x>199 else 0,.72 if k in ['T34','T35'] else .67]
 if k in ['T36']:return [x+5,b+39,6,.71]
 if k in ['T37','T38']:
  turn=np.clip((y-102)/20,0,1)
  return [x+(9 if k=='T37' else 0),y-6+turn*9,turn*14,1]
 if k=='T43':return [x-4,b+48,-3,.72]
 raise ValueError(k)
if __name__=='__main__':
 for k in S:
  if k in ['T04','T23','T27','T28']:continue
  for r in ('EI' if k=='T39' else 'E' if k.startswith('Emma') or k in ['T12','T13','T16','T20','T24','T25','T34','T35','T42','T44'] else 'I'):
   a=np.array([track(k,t,r) for t in range(96)],np.float32)
   a=cv.GaussianBlur(a,(1,5),.9)
   R[k+(':'+r if k=='T39' else '')]=a.tolist()
   print(k,r,a[0,:2],a[48,:2],np.max(np.abs(np.diff(a[:,:2],axis=0))))
 json.dump(R,open('full/xy.json','w'))
