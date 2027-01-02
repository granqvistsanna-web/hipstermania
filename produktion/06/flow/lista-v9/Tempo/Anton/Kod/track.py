"""Följ mössans vikning, tinninglockar, öra och käklinje i de två Flow-tagningarna."""
from timing import *
from scipy.ndimage import gaussian_filter1d
cv.setNumThreads(2)
baseimg=cv.imread(str(anton/'Anton-start.png'))
norm=np.float32([720/941,1280/1672])
origin=np.float32([215,200])
def tform(M,points):
 return np.matmul(np.array(points),M[:,:2].T)+M[:,2]
def align(name):
 vid=cv.VideoCapture(str(anton/(name+'.mp4')))
 assert vid.get(cv.CAP_PROP_FPS)==24 and vid.get(cv.CAP_PROP_FRAME_COUNT)==96
 ref=cv.cvtColor(cv.resize(baseimg,(720,1280),interpolation=cv.INTER_AREA),cv.COLOR_BGR2GRAY)
 # Marker vid hårfäste, örats insida, käkvinkel, haka och nedre mösskant
 P=(np.float32([(102,230),(135,244),(194,226),(208,183),(261,236),(307,270),(315,298),(331,368),(357,357),(386,319),(411,339),(350,398),(319,461),(155,493),(208,516),(448,250),(91,192),(228,74),(148,144),(95,293),(103,350),(446,366)])+origin)*norm
 data=[];errs=[]
 for i in range(96):
  frame=vid.read()[1]
  img=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
  pts,good,val=cv.calcOpticalFlowPyrLK(ref,img,P,None,winSize=(41,41),maxLevel=3,criteria=(3,60,.001))
  active=np.flatnonzero(good[:,0]>0);A,status=cv.estimateAffinePartial2D(P[active],pts[active],method=cv.LMEDS)
  # Ankra genom ansiktets mitt och bevara huvudets form
  xy=tform(A,([218,341]+origin)*norm)
  scale=np.hypot(*A[0,:2]);ang=np.arctan2(*A[:,0][::-1])
  data.append([*xy,ang,scale])
  diff=tform(A,P)-pts;err=np.linalg.norm(diff,axis=1);errs.append(np.percentile(err,[50,85,98]))
 vid.release()
 data=gaussian_filter1d(np.array(data),.75,axis=0,mode='nearest')
 print(name,'err',np.round(np.max(errs,axis=0),1),'min/max',data.min(0).round(3),data.max(0).round(3))
 print(np.c_[np.arange(0,96,10),data[::10,:2],np.degrees(data[::10,2])].round(1))
 np.savetxt(name+'.txt',data,fmt='%.7f')
if __name__=='__main__':
 for name in ['Gest','Axel']:align(name)
