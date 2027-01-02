"""Mät ärmkanter efter axelregistrering. En fast förskjutningskarta per kroppsruta."""
from figur_lovisa_v25 import *
import csv
dst=QA/'prov/Lovisa-v06'
def trace():
 frames=[]
 for j in range(86):
  src=sourceE(j)
  mask=cv.warpAffine(src[:,:,3],INV(mov.COAT[j]),(720,820),flags=cv.INTER_LINEAR)
  seg=mask[325:676]>144
  first=np.argmax(seg,axis=1)
  last=719-np.argmax(seg[:,::-1],axis=1)
  assert np.all((first>100)&(first<315)&(last<580)&(last>350))
  frames.append(np.array([first,last]).T)
 info=np.asarray(frames,'f')
 ref=np.median(info[:6],axis=0)
 # En mjuk förändring längs tygstycket. Skydda mudd och axel.
 delta=info-ref
 d=cv.GaussianBlur(np.clip(delta,-30,30),(51,7),8.6,sigmaY=1.07,borderType=cv.BORDER_REFLECT)
 for k in (0,15,28,47,63,85):
  print(k,info[k,25::40,:].astype(int).tolist(),'rörelse',np.round(d[k,25::40,:],1).tolist(),flush=True)
 with open(dst/'Armar.npz','xb') as f:np.savez_compressed(f,ref=ref,raw=info,d=d)
if __name__=='__main__':trace()
