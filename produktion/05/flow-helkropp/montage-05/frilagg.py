"""Frilägg Flow-exporterna i 720p med bevarad tidsbas och raka alfavärden."""
from pathlib import Path
import cv2 as cv,numpy as np,subprocess as sp,sys
cv.setNumThreads(2)
out=Path('../prov/alfa-720p')
out.mkdir(exist_ok=True)
for k in sys.argv[1:]:
 f,=Path('../prov').glob(k+'*720p.mp4')
 dest=out/(f.stem+'-alfa.mov')
 src=cv.VideoCapture(str(f))
 enc=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',str(int(src.get(3)))+'x'+str(int(src.get(4))),'-framerate','24','-i','-','-c:v','prores_ks','-profile:v','4','-pix_fmt','yuva444p10le','-alpha_bits','16','-threads','3',str(dest)],stdin=sp.PIPE)
 n=0
 while True:
  ok,img=src.read()
  if not ok:break
  assert sorted(img.shape[:2])==[720,1280]
  b,g,r=cv.split(img)
  diff=cv.subtract(g,cv.max(r,b))
  mask=cv.threshold(diff,90,255,cv.THRESH_BINARY_INV)[1]
  # Endast en smal remsa längs konturen behöver färg från bildens insida.
  a=cv.GaussianBlur(mask,(7,7),1.25)
  a=np.clip((a.astype(np.float32)-72)*2.12,0,255).astype('uint8')
  inside=cv.erode(cv.threshold(diff,5,255,cv.THRESH_BINARY_INV)[1],np.ones((5,5),'uint8'))
  edge=(inside==0)&(a>0)
  norm=cv.boxFilter(inside,-1,(15,15))
  color=cv.boxFilter(cv.bitwise_and(img,img,mask=inside),-1,(15,15))
  valid=edge&(norm>1)
  img[valid]=np.clip(color[valid].astype('float32')*255/norm[valid,None],0,255).astype('uint8')
  img[:,:,1]=np.minimum(img[:,:,1],np.maximum(img[:,:,0],img[:,:,2]))
  img[a==0]=0
  assert a.min()==0 and a.max()==255
  enc.stdin.write(cv.merge((*cv.split(img),a)).tobytes())
  n+=1
 enc.stdin.close();src.release()
 assert enc.wait()==0 and n==96
 print(dest,n)
