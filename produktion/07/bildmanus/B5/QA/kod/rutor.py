"""Visa avkodade rutor eller utsnitt ur MP4 i följd. Inga ändringar av filmen."""
from pathlib import Path
import cv2 as cv,numpy as np,sys,json,math,os
cv.setNumThreads(2)
QA=Path(__file__).resolve().parents[1]
os.chdir(QA)
def read(file,nums):
 cap=cv.VideoCapture(str(file))
 assert cap.isOpened(),file
 j=0
 for n in nums:
  if n<j or n-j>50:cap.set(cv.CAP_PROP_POS_FRAMES,n);j=n
  while j<n:assert cap.grab();j+=1
  ok,img=cap.read();assert ok,(n,file)
  j+=1
  yield img
 cap.release()
def grid(file,frames,roi=None,w=0,cols=4,dst='kontroll/granskning.jpg',labels=True):
 files=file if isinstance(file,list) else [file]
 it=[read(f,frames) for f in files]
 size=0
 for j,n in enumerate(frames):
  for i,t in enumerate(it):
   img=next(t)
   crop=(roi[j] if roi and isinstance(roi[0],list) else roi)
   if crop:
    x,y,u,v=crop;img=img[y:v,x:u]
   if w:img=cv.resize(img,(w,round(img.shape[0]*w/img.shape[1])),interpolation=cv.INTER_AREA if w<img.shape[1] else cv.INTER_CUBIC)
   h,width=img.shape[:2]
   if not j and not i:
    H=h+(20 if labels else 0)
    rows=math.ceil(len(frames)*len(it)/cols)
    canvas=np.full((rows*H,cols*width,3),(36,24,31),np.uint8)
   u=(size%cols)*width;v=(size//cols)*H
   canvas[v:v+h,u:u+width]=img
   if labels:cv.putText(canvas,('ABCD'[i]+'  ' if len(it)>1 else '')+str(n),(u+6,v+h+15),cv.FONT_HERSHEY_SIMPLEX,.45,(200,227,241),1,cv.LINE_AA)
   size+=1
 out=(QA/dst).resolve()
 assert QA in out.parents and out.suffix in ('.jpg','.png')
 out.parent.mkdir(exist_ok=True,parents=True)
 assert cv.imwrite(str(out),canvas,[cv.IMWRITE_JPEG_QUALITY,97])
if __name__=='__main__':grid(**json.loads(sys.argv[1]))
