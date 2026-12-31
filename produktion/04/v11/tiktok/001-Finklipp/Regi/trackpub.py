import numpy as np, cv2 as cv,json
cv.setNumThreads(2)
base=cv.imread('../../flow-001/Sejdeln/Sejdeln-001-start.png')
def layers(im,e):
 if e:area=im[477:718,24:343]
 else:area=im[411:683,348:659]
 b,g,r=cv.split(area.astype(np.float32))
 if e:
  a=np.clip((r-g-55)/15,0,1)*np.clip((r-161)/27,0,1)
  a+=.45*np.clip((94-r)/28,0,1)*np.clip((42-g)/22,0,1)
 else:
  a=np.clip((r-176)/35,0,1)*np.clip((g-77)/40,0,1)
  a+=.6*np.clip((g-b-60)/33,0,1)
 return cv.GaussianBlur(cv.resize(a,None,fx=.5,fy=.5),(5,5),1.)
def compute(n):
 c=cv.VideoCapture('../../flow-001/Sejdeln/Sejdeln-'+n+'.mp4')
 W=[np.eye(2,3,dtype='float32')for _ in range(2)]
 F=[layers(base,e)for e in [True,False]];out=[]
 for i in range(96):
  ok,fr=c.read();assert ok
  row=[]
  for role,e in enumerate([True,False]):
   inp=layers(fr,e)
   cc,W[role]=cv.findTransformECC(F[role],inp,W[role],cv.MOTION_EUCLIDEAN,(cv.TERM_CRITERIA_EPS|cv.TERM_CRITERIA_COUNT,32,1.e-6))
   ox,oy,x,y=(24,477,210,621) if e else (348,411,503,594)
   M=W[role];u,v=M@np.float32([(x-ox)*.5,(y-oy)*.5,1])
   theta=np.rad2deg(np.arctan2(M[1,0],M[0,0]))
   row.extend([float(ox+2*u),float(oy+2*v),float(theta),cc])
  out.append(row)
 c.release()
 sm=cv.GaussianBlur(np.float32(out),(1,5),.85)
 print(n,sm.min(0).round(2),sm.max(0).round(2),sm[::10].round(1))
 return sm.tolist()
json.dump({k:compute(k) for k in 'AB'},open('seated.json','w'))
