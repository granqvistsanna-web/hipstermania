import numpy as np, cv2 as cv
from pathlib import Path
base=Path(__file__).resolve().parents[1]
def measure(c):
 e=c.startswith('B')
 pts=[(290,85,195,150),(85,325,91,101),(405,425,120,100),(292,318,160,119)] if e else [(210,35,216,195),(490,346,103,145),(185,550,93,136),(302,380,100,132)]
 cap=cv.VideoCapture(str(base/('tagningar/'+c+'.mp4')))
 out=[]
 for j in range(96):
  _,a=cap.read()
  if j==0:ref=a.copy()
  row=[]
  for x,y,w,h in pts:
   i=max(0,x-90);l=max(0,y-76)
   r=cv.matchTemplate(a[l:y+h+76,i:x+w+90],ref[y:y+h,x:x+w],cv.TM_CCOEFF_NORMED)
   _,v,_,(u,t)=cv.minMaxLoc(r)
   row.extend([u+i-x,t+l-y,round(v,2)])
  out.append(row)
 cap.release()
 return np.float32(out).reshape(-1,4,3)
if __name__=='__main__':
 for c in ['B','B2','D','D2']:
  p=measure(c)
  print(c)
  for j in range(0,96,6):print(j,' '.join('%d,%d %.2f'%tuple(z) for z in p[j]))
  np.save(base/'kontroll'/(c+'track.npy'),p)
