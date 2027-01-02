import cv2 as cv,numpy as np
for n in ['Bloss','Ingrid']:
 a=cv.imread('lager/'+n+'.png',-1)[:1340,200:1000]
 a=np.uint8(np.round(a[:,:,:3]*(a[:,:,3:4]/255)+np.array([36,22,32])*(1-a[:,:,3:4]/255)))
 a=a[540:].copy()
 for y in range(280,670,10):
  for x in range(110,500,10):
   cv.circle(a,(2*x-200,2*y-540),1,(240,246,255) if x%50*y%50 else (240,65,21),-1)
   if (x==110 or y==280) and x%20+y%20 in (0,10):cv.putText(a,str(y if x==110 else x),(2*x-207,2*y-541),0,.38,(210,225,222),1,cv.LINE_AA)
 cv.imwrite('kontroll/arm'+n+'.jpg',a,[cv.IMWRITE_JPEG_QUALITY,97])
