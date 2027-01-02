"""Mät var fristående rester kan synas i bild. Prov i källans koordinater före beskärning."""
from emma_v08 import *
def dust(c,j,z,hm,gm):
 # Skilj den riktiga kroppen från den tidigare friläggningens lösa bildpunkter.
 # I höjd med håret rymmer kroppsmattan endast den sammanhängande halsen och jackan.
 # Huvud, båda hårspetsarna och det höjda greppet läggs på efter det här steget.
 u=z[:450,:,3]
 total,labels,stat,cn=cv.connectedComponentsWithStats(np.uint8(u>12))
 primary=np.argmax(stat[1:,cv.CC_STAT_AREA])+1
 core=np.uint8(labels==primary)
 assert stat[primary,cv.CC_STAT_AREA]>8800
 y,x=np.ogrid[:len(u),:720]
 hx,hy=local(hm,x,y)
 zone=(hy<363)&(hy>295)&(hx>217)&(hx<604)
 inside=cv.dilate(core,np.ones((3,3),'uint8'))>0
 loose=(u>0)&~inside&zone
 return loose,core
def inspect(c):
 n={'B':1,'B2':2,'B3':10}[c]
 raw,mat,px,cam=reference(n,True)
 points,loc=tracks(c)
 hair=warp4(retouch(),px)
 result=[]
 for j,img in a.read(c):
  if c=='B2' and j<35:continue
  hm,gm=points[j]
  orig=body(c,j,img,hm,gm,loc[j])
  bad,primary=dust(c,j,orig,hm,gm)
  y,x=np.nonzero(bad)
  if not len(x):
   result.append([j]+[0]*9)
   continue
  xx=cam[0,0]*x+cam[0,2];yy=cam[1,1]*y+cam[1,2]
  on=(xx>=0)&(xx<1080)&(yy>439)&(yy<1920)
  ox,oy=local(hm,x,y)
  mask=hair[np.rint(oy).astype(int),np.rint(ox).astype(int),3]
  im_alpha=orig[y,x,3].astype('f')
  worth=im_alpha*(1-mask/255.)*on
  visible=worth>=40
  right=int(np.count_nonzero(visible&(ox>433)));left=int(np.count_nonzero(visible&(ox<=433)))
  result.append([j,len(x),int(visible.sum()),round(worth.max()),left,right,int(xx[visible].min()) if visible.any() else 0,int(xx[visible].max()) if visible.any() else 0,int(yy[visible].min()) if visible.any() else 0,int(yy[visible].max()) if visible.any() else 0])
  if j in [17,36,56,66,95]:
   q=np.zeros_like(orig[:450,:,:3])+64
   over(q,orig[:450])
   col=q.copy()
   col[bad]=[12,18,249]
   cv.imwrite(str(out('kontroll/los-'+c+'-'+str(j)+'.png')),np.vstack([q[265:410,190:590],col[265:410,190:590]]))
 q=np.int32(result)
 print(c,len(q),'rutor',np.count_nonzero(q[:,2]),'med synliga partiklar.',q.sum(0).tolist()[:6],q[q[:,2].argmax()].tolist(),flush=True)
 np.savetxt(str(out('kontroll/los-'+c+'-v17.csv')),q,delimiter=',',fmt='%d',header='j,los,over40,max,vanster,hoger,x0,x1,y0,y1',comments='')
if __name__=='__main__':
 for c in ('B3','B2','B'):inspect(c)
