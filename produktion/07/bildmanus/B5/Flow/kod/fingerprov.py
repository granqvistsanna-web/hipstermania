import byggregi as reg
from byggregi import *
reg.cigarette=lambda *a:(-100,-100)
m=setupc()[2];tiles=[]
for i in range(24):
 p=takec(i+496)
 x,y,_=(grips+[(528,398,0),(528,398,0)])[i];dx,dy=correction(i)
 x+=dx;y+=dy
 mat=np.float32([[2/m[0,0],0,160-2*x-2*m[0,2]/m[0,0]],[0,2/m[0,0],122-2*y-2*m[1,2]/m[0,0]]])
 q=cv.warpAffine(p,mat,(320,244))
 for h in range(-50,51,10):
  for w in range(-70,71,10):
   cv.circle(q,(w*2+160,h*2+122),1,(240,246,255) if w*h else (240,65,21),-1)
 cv.putText(q,str((i,x,y)),(3,19),0,.55,(255,255,255),1,cv.LINE_AA)
 tiles.append(q)
cv.imwrite(str(root/'kontroll/greppgrid.jpg'),np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,24,4)]),[cv.IMWRITE_JPEG_QUALITY,97])
