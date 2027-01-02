"""Utsnitt ur den spelade mobilbilden. Hitta det närmaste verkliga provet."""
from pathlib import Path
import cv2 as cv,numpy as np,sys,json
name,nums,idx,w,c,roi,file=json.loads(sys.argv[1])
s=sorted((Path('visning')/name).glob('%02d-*.jpg'%idx))
ns=[int(f.stem[3:]) for f in s]
assert ns, name
shots=[]
for n in nums:
 if n>max(ns)+4:break
 i=int(np.argmin([abs(n-u) for u in ns]))
 im=cv.imread(str(s[i]))
 if roi:
  x,y,a,b=roi;im=im[y:b,x:a]
 if w:im=cv.resize(im,(w,round(im.shape[0]*w/im.shape[1])),interpolation=cv.INTER_AREA if w<im.shape[1] else cv.INTER_LINEAR)
 h,wd=im.shape[:2];im=cv.copyMakeBorder(im,0,17,0,0,cv.BORDER_CONSTANT,value=(29,17,32));cv.putText(im,str(ns[i]),(4,h+12),cv.FONT_HERSHEY_SIMPLEX,.41,(207,234,244),1,cv.LINE_AA);shots.append(im)
if shots:
 shots.extend([np.zeros_like(shots[0])]*((-len(shots))%c))
 assert '/' not in file
 cv.imwrite('kontroll/'+file+'.jpg',np.vstack([np.hstack(shots[i:i+c]) for i in range(0,len(shots),c)]),[cv.IMWRITE_JPEG_QUALITY,96])
 print(ns[-1])
