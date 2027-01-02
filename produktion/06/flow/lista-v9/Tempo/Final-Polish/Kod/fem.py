"""Den lågmälda high fiven. Samma 25 rutor och samma ljudträff."""
import numpy as np
import cv2 as cv
from scipy.interpolate import PchipInterpolator
from functools import lru_cache
from bygg import f,clamp,smooth,paste,blend
import figurton

# Varje hand får sin egen ansats. Avstånd från mitten, höjd, vinkel och
# perspektivförkortning i sidled. Snabb kontakt följs av en kort efterrörelse.
poses=[]
for keys in [
 [[0,443,1330,-14,1],[2,414,1005,-13,1],[5,342,520,-8,1],[7,274,379,-5,.998],
  [9,180,312,-2,.976],[10,103,300,3.8,.928],[11,106,308,4.2,.918],
  [12,145,315,3.1,.939],[14,198,353,-.7,.967],[16,226,425,-3,.99],
  [19,322,636,-8,1],[22,402,982,-12,1],[24,461,1288,-16,1]],
 [[0,464,1450,-15,1],[2,441,1126,-15,1],[5,371,655,-10,1],[7,293,436,-6,1],
  [9,190,342,-3,.987],[10,104,332,3.1,.939],[11,108,335,3.7,.921],
  [12,139,337,3.1,.937],[14,174,365,1.4,.953],[16,223,450,-1,.981],
  [19,307,692,-7,1],[22,426,1084,-14,1],[24,464,1390,-16,1]]]:
 arr=np.array(keys);poses.append(PchipInterpolator(arr[:,0],arr[:,1:])(np.arange(25)))

@lru_cache(2)
def part(j):
 src=f.five_layers()[1+j].copy()
 # Fortsätt ärmtyget utanför bild även när handlederna vrids in.
 src=cv.copyMakeBorder(src,0,180,0,0,cv.BORDER_REPLICATE)
 v=figurton.polished(src[:,:,:3])
 y,x=np.ogrid[:len(src),:1140]
 u=1140-x if j else x
 # Ljus från pendlarna längs pekfingret. Mörkare ton vid mudden.
 skin=clamp((v[:,:,2].astype('f')-156)/53)
 shade=.115*clamp((y-555)/375)+.15*np.exp(-((y-(987 if j else 947)-(u-(654 if j else 750))*(1.07 if j else .81))/31)**2)
 v=blend(v,np.full_like(v,(67,25,93)),clamp(skin*shade))
 edge=clamp((src[:,:,3].astype('f')-cv.erode(src[:,:,3],np.ones((11,11),'uint8')))/255)
 light=clamp((785-y)/510)
 v=blend(v,np.full_like(v,(160,201,255)),(.078*skin+.22*edge)*light)
 src[:,:,:3]=v
 return src
def layer(j,age):
 d,drop,ang,sx=poses[j][age]
 sign=1 if j else -1
 pivot=np.float64([178 if j else 961,878])
 mat=cv.getRotationMatrix2D(tuple(map(float,pivot)),-sign*ang,1.)
 mat[:,0]*=sx
 mat[:,2]=[540+sign*d,878+drop]-mat[:,:2]@pivot
 return cv.warpAffine(part(j),mat,(1080,1920),flags=cv.INTER_CUBIC)
def five(age,polish):
 bg=f.five_layers()[0].copy()
 mask=np.zeros_like(f.grain)
 for j in [0,1]:
  hand=layer(j,age)
  alpha=hand[:,:,3].astype('f')/255
  if j and 8<=age<=13:
   s=np.s_[410:1410,329:740]
   contact=clamp(smooth(alpha[s],15)*.64+smooth(alpha[s],4)*.37)*mask[s]
   bg[s]=blend(bg[s],np.full_like(bg[s],(51,17,70)),contact*.67)
  figurton.cover(mask,alpha,0,0)
  paste(bg,hand,0,0)
 glass=f.asset_cache('toast')
 mask*=1-glass[:,:,3].astype('f')/255
 paste(bg,glass,0,0)
 f.fizz(bg,119.875+age/24,True)
 return f.finish(bg,mask=mask)
