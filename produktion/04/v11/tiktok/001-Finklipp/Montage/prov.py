"""Visuella utsnitt. Tal anger källruta j, prefix q anger faktisk ruta."""
import os,sys,cv2 as cv,numpy as np,math
from typotempo import dest,timeline
from cache import root
oldgaps=[(48, 60), (101, 121), (375, 381), (426, 438), (466, 476), (675, 683), (807, 825), (887, 891), (925, 929), (1219, 1223), (1321, 1325), (1652, 1658), (1851, 1859), (2146, 2150), (2177, 2183), (2318, 2324), (2353, 2359), (2417, 2427), (2499, 2515), (2652, 2660), (2854, 2858), (2885, 2895), (2916, 2922), (2976, 2982), (3015, 3031), (3107, 3119), (3260, 3280), (3403, 3407), (5200, 5216), (5260, 5272), (5346, 5362), (5418, 5426), (5483, 5517)]
def grid(spec,nums,ncols,width,path,rect=None,labels=True):
 src={'1':'../../tempo-001/Tidigare/001-Fore-tempo2.mp4','5':str(root/'Tempo2.mp4') if (root/'Tempo2.mp4').is_file() else '../../../../../001-TikTok-Tempo.mp4','2':'../../../../../002-TikTok-Dela-kort.mp4','3':'../../../../../002-TikTok-Tempo.mp4','4':'../001-Toalettkon.mp4','A':'../../flow-001/Sejdeln/Sejdeln-A.mp4','B':'../../flow-001/Sejdeln/Sejdeln-B.mp4'}.get(spec)
 if spec in ('new','single'):
  from exportTempo import paint,single
 elif src:
  c=cv.VideoCapture(src);assert c.isOpened(),src
 else:
  from source720 import raw,frame
 imgs=[]
 for n in nums:
  q=int(n[1:]) if n[0]=='q' else dest(int(n)) if spec in ['1','4','5','new','single'] else int(n)
  if spec=='1' and n[0]!='q':q=timeline[q]-sum(max(0,min(timeline[q],v)-u) for u,v in oldgaps)
  if spec=='new':im=paint(q)
  elif spec=='single':im=single(timeline[q])
  elif src:
   if q!=int(c.get(1)):c.set(1,q)
   ok,im=c.read();assert ok,(src,q)
  else:im=frame(spec[1:],q) if spec.startswith('+') else raw(spec,q)
  if rect:
   x,y,w,h=rect
   im=im[y:y+h,x:x+w]
  h,w=im.shape[:2];ht=int(round(h*width/w))
  z=cv.resize(im,(width,ht),interpolation=cv.INTER_AREA if width<w else cv.INTER_CUBIC)
  if labels:
   cv.putText(z,n,(3,15),0,.45,(0,0,0),3,cv.LINE_AA)
   cv.putText(z,n,(3,15),0,.45,(208,236,255),1,cv.LINE_AA)
  imgs.append(z)
 while len(imgs)%ncols:imgs.append(np.zeros_like(imgs[0]))
 img=np.vstack([np.hstack(imgs[i:i+ncols]) for i in range(0,len(imgs),ncols)])
 cv.imwrite(str(root/(path+'.jpg')),img,[cv.IMWRITE_JPEG_QUALITY,94])
if __name__=='__main__':
 spec,cols,width,path,box,*nums=sys.argv[1:]
 grid(spec,nums,int(cols),int(width),path,[int(x) for x in box.split(',')] if box!='-' else None)
