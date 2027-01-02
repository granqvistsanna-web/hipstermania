"""Kontrollera B3-hårets två skilda bildlager. Mät lösa delar i tidigare mask."""
from emma_v08 import *
def proof(name='kant-v17'):
 layer,m,raw,cam=reference(10,True)
 points,loc=tracks('B3')
 samples={0,12,17,20,30,44,55,56,57,60,62,70,95}
 stats=[]
 for j,img in a.read('B3'):
  hm,gm=points[j]
  M=join(cam,hm)
  x,y=local(M,np.float32([738,772]),np.float32([1287,1300]))
  if j in (17,56):print(j,'koordinater',x,y,'cam',cam,flush=True)
  cleaned=body('B3',j,img,hm,gm,loc[j])
  comp,lab,s,c=cv.connectedComponentsWithStats(np.uint8(cleaned[:,:,3]>35))
  for i in range(1,comp):
   if s[i,4]>120 or s[i,1]>410 or s[i,1]<265:continue
   u,v=local(hm,*c[i]);tx,ty=cam@np.float32([*c[i],1])
   stats.append([j,i,*s[i],u,v,tx,ty])
  if j not in samples:continue
  # Höger hårkant utan och med kroppsmatta.
  hair=warp4(retouch(),join(M,raw))
  bod=warp4(cleaned,cam)
  x0,y0=520,1103;rr=np.s_[y0:1397,x0:914]
  gray=np.zeros_like(bod[:,:,:3][rr])+96
  plates=[]
  for mat in (hair,bod):
   pic=gray.copy()
   over(pic,mat[rr])
   plates.append(pic)
  p=np.hstack(plates)
  cv.imwrite(str(out('kontroll/'+name+'-'+str(j)+'.png')),p)
 q=np.asarray(stats)
 print(len(stats),'små öar',flush=True)
 if q.size:
  q=q[q[:,7]>288]
  print(q[:11],flush=True)
 np.savetxt(str(out('kontroll/'+name+'-pixlar.csv')),q,delimiter=',',fmt='%.3f',header='j,index,x,y,w,h,area,u,v,cx,cy',comments='')
if __name__=='__main__':proof()
