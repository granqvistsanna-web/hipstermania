from film import *
from pathlib import Path
import json
tiles=[]
for n in [1,2,3,5,6,7,8,9,11,12,13,14,15,16]:
 name,left,right,x,y,z,X0,Y0=b.setup(n,False)
 l,x0,y0,z=a.actor(n);mf=a.matrix(n,x0,y0,z)
 xy=mf@np.float32([2*(x+78),2*(y+51),1])
 print(n,name,left,(x,y),np.round(mf.flatten(),3),xy,flush=True)
 if n in [5,3,11,13,14]:
  u,v0=round(x+22),round(y-13)
  bg=np.full((204,218,3),[57,50,45],dtype='uint8')
  view=l[2*v0:2*v0+204,2*u:2*u+218].copy()
  over(bg,view)
  cv.putText(bg,f'{n} {u} {v0}',(8,21),cv.FONT_HERSHEY_SIMPLEX,.6,(204,250,255),1,cv.LINE_AA)
  tiles.append(bg)
  cv.imwrite(str(out('prov/Lovisa-v01/Actor-%02d.png'%n)),l)
cv.imwrite(str(out('kontroll/ora-alla-v02.png')),np.hstack(tiles))

