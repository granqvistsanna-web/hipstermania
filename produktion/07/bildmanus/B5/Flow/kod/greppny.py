import cv2 as cv,numpy as np
cap=cv.VideoCapture('tagningar/C2.mp4')
tiles=[]
for i in range(36):
 _,a=cap.read()
 if i<12:continue
 crop=a[340:500,180:600].copy()
 for y in range(350,500,10):
  for x in range(190,600,10):
   cv.circle(crop,(x-180,y-340),1,(240,246,255) if x%50*y%50 else (240,65,21),-1)
   if (y==350 and x%50==0) or (x==190 and y%50==0):cv.putText(crop,str(y if x==190 else x),(x-187,y-341),0,.35,(16,0,45),1,cv.LINE_AA)
 cv.putText(crop,str(i),(10,143),0,.7,(255,255,255),2,cv.LINE_AA)
 tiles.append(crop)
cv.imwrite('kontroll/nygrepp.jpg',np.vstack([np.hstack(tiles[i:i+3]) for i in range(0,24,3)]),[cv.IMWRITE_JPEG_QUALITY,98])
