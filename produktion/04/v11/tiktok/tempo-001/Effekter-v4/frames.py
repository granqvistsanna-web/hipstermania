from pathlib import Path
import cv2 as cv,numpy as np,sys,os
tmp=Path(os.environ['V4DIR'])
prod=Path(__file__).resolve().parents[5]
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Regi'))
from characterlook import variant
source=prod/f'001-TikTok-Tempo-v3{variant}.mp4'
out=prod/f'001-TikTok-Tempo-v4{variant}.mp4'
if __name__=='__main__':
 cap=cv.VideoCapture(str(source));prev=None
 for q in range(5065):
  ok,im=cap.read(); assert ok
  a=cv.resize(im[435:1720],(110,125))
  if prev is not None:
   m=cv.absdiff(a,prev).mean()
   if m>15:print(q,round(m),end=' ',flush=True)
  prev=a
  if q in [236,302,415,744,860,1115,1400,1658,2149,2209,2379,2862,3307,3434,3606,3625,3686,3807,4156,4920]:cv.imwrite(str(tmp/f'f{q}.png'),im)
