"""Läs in hela tagningar. Mät pannans förflyttning och vridning från första posen."""
import cv2 as cv,numpy as np,json
from source720 import raw
from scipy.ndimage import gaussian_filter1d
cv.setNumThreads(1)
xy=json.load(open('full/xy.json'))
def feature(z,k):
 # Två färgfält, hår och kind. Kragen och ölburken påverkar inte ögonens ankare.
 w,h={'T43':(360,136),'T42':(360,124),'T34':(360,130),'T30':(360,189),'T31':(360,189),
      'T21':(360,207),'T05':(360,190),'T06':(360,189),'T07':(360,190)}.get(k,(360,180 if k.startswith('Emma')or k=='T13' else 193))
 z=cv.resize(z[:2*h,:2*w],(w,h),interpolation=cv.INTER_AREA)
 b,g,r=cv.split(z.astype('float32'))
 skin=np.clip((r-g-32)/34,0,1)*np.clip((r-140)/42,0,1)
 figure=np.clip((np.maximum(b,r)-g+108)/99,0,1)
 feat=.43*figure+.57*skin
 return cv.GaussianBlur(feat,(7,7),1.6)
def orbit(k,t0=0):
 f0=feature(raw(k,t0),k);mat=np.eye(2,3,dtype=np.float32)
 if k in ['T30','T31','T21']:point=[190.,116.,1.]
 elif k in ('T05','T06','T07'):point=[199.5,122.,1.]
 else:point=xy[k][0][:2]+[1.]
 if k=='T43':point=[164.8,94.3,1.]
 if k=='T34':point=[194.,86.,1.]
 pts=[]
 for t in range(96):
  ft=feature(raw(k,t),k)
  delta=mat.copy()
  try:cc,delta=cv.findTransformECC(f0,ft,delta,cv.MOTION_EUCLIDEAN,(cv.TERM_CRITERIA_EPS|cv.TERM_CRITERIA_COUNT,22,1.e-6),None,3)
  except cv.error:cc=0
  if cc>.6:mat=delta
  x,y=mat@np.float32(point)
  a=np.rad2deg(np.arctan2(mat[1,0],mat[0,0]))
  pts.append((x,y,a,cc))
 out=gaussian_filter1d(np.array(pts),.95,axis=0,mode='nearest')
 print(k,'r',round(float(out[:,3].min()),2),'angle',out[:,2].min().round(1),out[:,2].max().round(1),'pos',out[::24,:3].round(1).tolist(),flush=True)
 return out[:,:3].round(4).tolist()
if __name__=='__main__':
 allkeys=['T43','T30','T31','T21','T34','Emma-tal','Emma-lyssna','Ingrid-tal','Ingrid-lyssna','T00','T13','T05','T06','T07']
 d={k:orbit(k)for k in allkeys}
 json.dump(d,open('spar.json','w'))
