from source720 import source,raw
import numpy as np, cv2 as cv
from cache import root
import sys
a=[]
for key in sys.argv[1:]:
 frames=[]
 for t in (0,15,28,40,52,64,76,88,95):
  z=raw(key,t)
  if z.shape[1]==1280:z=z[:542,:]
  else:z=z[:850,:]
  z=cv.resize(z,(136 if z.shape[1]==720 else 220,160 if z.shape[1]==720 else 94),interpolation=cv.INTER_AREA)
  cv.putText(z,key if t==0 else str(t),(0,14),0,.41,(20,15,37),1,cv.LINE_AA)
  frames.append(z)
 a.append(np.hstack(frames))
cv.imwrite(str(root/'takes.jpg'),np.vstack(a),[cv.IMWRITE_JPEG_QUALITY,90])
