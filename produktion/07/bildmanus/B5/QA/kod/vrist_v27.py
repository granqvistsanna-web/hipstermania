"""Mät var strumpbyxorna möter skon i den befintliga tagningen E.
Spåra den korta ljusa huden, ingen ny fotställning. Koordinater före kamera."""
from som_v27 import *
def ankle(raw,x0,y0,x1,y1):
 b,g,r,a=cv.split(raw[y0:y1,x0:x1].astype('f'))
 yy,xx=np.where((r>139)&(r-b>45)&(a>196))
 assert len(xx)>32
 xx+=x0;yy+=y0
 u=float(np.median(xx));v=float(np.median(yy))
 m,q=np.polyfit(xx-u,yy-v,1)
 v+=q
 residual=(yy-v)-m*(xx-u)
 return u,v,m,np.percentile(residual,92.),len(xx)
if __name__=='__main__':
 steps=[]
 for j in range(86):
  raw=sourceE(j)
  steps.append([ankle(raw,273,1077,365,1128),ankle(raw,426,1020,557,1114)])
 d=np.float32(steps)
 assert d.shape==(86,2,5)
 # Ta bort subpixelbrus även vid stillastående. Tå och sulkant lämnas fria.
 h=cv.GaussianBlur(d.reshape(86,10),(1,5),.84,borderType=cv.BORDER_REFLECT_101).reshape(d.shape)
 f=QA/'prov/Lovisa-v07/Vrist.npz'
 assert not f.exists()
 np.savez_compressed(f,raw=d,fit=h)
 for i in [0,30,85]:print(i,h[i].round(3))
 print('min',h.min(0).round(3),'max',h.max(0).round(3))

