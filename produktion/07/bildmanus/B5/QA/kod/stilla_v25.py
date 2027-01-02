"""Kontrollera låsta poser i 15 och 16 med två skilda referensrutor.
Räkna bara bort minspel, text och de sex rutorna då silhuetten byts ut."""
import numpy as np, cv2 as cv
from kontroll_v21 import dec
import montage_v21 as m
from pathlib import Path
import sys
cv.setNumThreads(2)
def measure(version):
 masks=[]
 for i in [0,1]:
  mask=np.zeros((1920,1080),'uint8')
  mask[440:]=1
  mask[870:1310,80:515]=0
  if i==0:mask[752:1104,643:1004]=0
  else:mask[730:1105,647:969]=0
  masks.append(mask)
 data=[]
 for i,(a,z) in enumerate([(3098,3302),(3308,3464)]):
  msk=masks[i]
  def stats(q):
   q=cv.bitwise_and(q,q,mask=msk)
   mx=cv.minMaxLoc(q)
   return [cv.mean(q,mask=msk)[0],mx[1],cv.countNonZero(np.uint8(q>=16)),cv.countNonZero(np.uint8(q>=32)),cv.minMaxLoc(cv.GaussianBlur(q,(9,9),2.3))[1],*mx[3]]
  for k,(_,y,uv) in enumerate(dec(m.path(version),a,z),a):
   if k==a:start=old=y
   data.append([k,a,*stats(cv.absdiff(y,old)),*stats(cv.absdiff(y,start))])
   old=y
  print(a,z,'målyta',cv.countNonZero(msk),flush=True)
 assert len(data)==360
 h='ruta,referens,snitt,max,16,32,max_utjamnad,x,y,snitt_fran_start,max_fran_start,16_fran_start,32_fran_start,max_fran_start_utjamnad,x_start,y_start'
 target=m.safe('kontroll/lasning-'+version+'-mp4.csv')
 np.savetxt(target,np.array(data),fmt=['%d']*2+['%.5f']+['%d']*6+['%.5f']+['%d']*6,delimiter=',',header=h,comments='')
 print('Högsta värde',dict(zip(h.split(','),np.amax(np.array(data),axis=0).round(5).tolist())))
 for j in (3,6,13):
  print('största utslag',h.split(',')[j],np.around(np.array(data)[np.argmax(np.array(data)[:,j])],3).tolist())
if __name__=='__main__':measure(sys.argv[1])
