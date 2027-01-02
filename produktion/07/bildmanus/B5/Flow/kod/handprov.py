import cv2 as cv,numpy as np, json
from pathlib import Path
src=cv.VideoCapture('tagningar/C.mp4')
a=json.loads(Path('urval.json').read_text())[2]['frames']+[43,60]
tiles=[]
for i in range(96):
 _,im=src.read()
 if i not in a:continue
 crop=im[340:660,160:640].copy()
 for y in range(350,660,25):
  for x in range(175,640,25):
   cv.circle(crop,(x-160,y-340),1,(240,220,220),-1)
   if (x==175 and y%50==0) or (y==350 and x%50==0):cv.putText(crop,str(y if x==175 else x),(x-164,y-337),0,.38,(15,0,45),1,cv.LINE_AA)
 cv.putText(crop,str(i),(433,45),0,.7,(255,255,255),2,cv.LINE_AA)
 tiles.append(crop)
for i in range(2):cv.imwrite('kontroll/hand%d.jpg'%i,np.vstack([np.hstack(tiles[k:k+3]) for k in range(i*12,i*12+12,3)]))
