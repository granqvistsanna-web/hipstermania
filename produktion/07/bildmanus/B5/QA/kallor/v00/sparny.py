from matny import *
def transforms(code):
 e=code.startswith('B');cap=cv.VideoCapture(str(base/('tagningar/'+code+'.mp4')))
 out=[]
 for j in range(96):
  ok,frame=cap.read();assert ok
  a=cv.cvtColor(frame[:670],cv.COLOR_BGR2GRAY)
  if not j:
   ref=a.copy();sets=[]
   for x,y,w,h in ([(210,40,360,281),(78,324,121,125)] if e else [(161,40,330,366),(461,345,148,174)]):
    mask=np.zeros_like(a);mask[y:y+h,x:x+w]=255
    sets.append(cv.goodFeaturesToTrack(ref,95,.002,7,mask=mask))
  ms=[]
  for f in sets:
   pts,ok,err=cv.calcOpticalFlowPyrLK(ref,a,f,None,winSize=(31,31),maxLevel=3)
   use=(ok>0)&(err<24)
   m,good=cv.estimateAffinePartial2D(f[use],pts[use],ransacReprojThreshold=4)
   if m is None:m=np.eye(2,3)
   cen=np.mean(f[:,0,:],axis=0)
   scale=np.hypot(*m[0,:2])
   k=np.clip(scale,.99,1.01)/scale
   m[:,2]+=(1-k)*(m[:,:2]@cen);m[:,:2]*=k
   ms.append(m)
  out.append(ms)
 cap.release()
 return cv.GaussianBlur(np.float32(out).reshape(96,-1),(1,5),.85).reshape(96,2,2,3)
if __name__=='__main__':
 for c in ['B','B2','D','D2']:
  a=transforms(c);np.save(base/'kontroll'/(c+'aff.npy'),a)
  print(c,[(j, np.round(np.rad2deg(np.arctan2(m[:,1,0],m[:,0,0])),1).tolist()) for j,m in enumerate(a) if j%8==0])
