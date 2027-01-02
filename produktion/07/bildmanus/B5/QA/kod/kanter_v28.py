"""Följ öppningarna i hand- och skokanterna i varje avkodad helbild.
Arbeta på filmens pixlar, med mätpunkterna från källtagningen E."""
import cv2 as cv,numpy as np,json,csv,sys
from pathlib import Path
cv.setNumThreads(1)
p=Path('prov/Lovisa-v07')
data=json.loads((p/'Reglage.json').read_text())
cam=np.float32(data['camera'])
term=np.load(p/'Vrist.npz')['fit']
def patch(img,mat,x,y,w,h,ang=0,s=1):
 t=np.arange(-w,w,dtype='f')/s
 u=np.arange(-h,h,dtype='f')/s
 c=np.cos(ang);a=np.sin(ang)
 X=x+(t*c)[None,:]-(u*a)[:,None]
 Y=y+(t*a)[None,:]+(u*c)[:,None]
 xx=mat[0,0]*X+mat[0,1]*Y+mat[0,2]
 yy=mat[1,0]*X+mat[1,1]*Y+mat[1,2]
 return cv.remap(img,np.float32(xx),np.float32(yy),cv.INTER_LINEAR)
def metrics(movie):
 v=cv.VideoCapture(str(movie))
 table=[];samples=[];elbows=[]
 for j in range(86):
  ok,img=v.read()
  assert ok
  if j<8:continue
  mat=cam@np.vstack([np.float32(data['coat'][j]),[0.,0.,1.]])
  row=[3012+j];view=[]
  for x,y in data['hand'][j]:
   q=patch(img,cam,x,y,58,66,s=1.6)
   view.append(q)
   b,g,r=cv.split(q.astype('i'))
   skin=np.uint8((r-b>67)&(r>137)&(g-b>21))
   n,l,a,c=cv.connectedComponentsWithStats(skin)
   area=a[1:,4].max()
   row.extend([area,int(skin.sum()-area)])
  for s,(x,y,m,rad,_) in enumerate(term[j]):
   q=patch(img,cam,x,y,58,66,np.arctan(m),s=1.85)
   foot=q[20:77,37:79].astype('i')
   b,g,r=cv.split(foot);gray=(2*b+5*g+3*r)/10.
   leg=gray[4:30];ankle=gray[41:51]
   row.extend([round(leg.mean(),3),round(ankle.mean(),3),round((ankle.mean()-leg.mean()),3),int((r-b).max())])
   view.append(q)
  table.append(row)
  if j in [8,17,30,47,63,75,85]:samples.append(np.hstack(view))
  if j in [8,20,30,47,57,68,85]:
   d=np.load(p/'Armar.npz')['d'][j]
   elbows.append(np.hstack([patch(img,mat,u+d[y-325,int(u>330)],y,68,75,s=1.8) for u,y in [(210,509),(483,505)]]))
 assert not v.read()[0]
 v.release()
 return np.asarray(table),np.vstack(samples),np.vstack(elbows)
def test(ver):
 old,past,oldelbow=metrics('prov/v26/13.mp4')
 values,now,elbow=metrics('prov/'+ver+'/13.mp4')
 with open('kontroll/kanter-'+ver+'.csv','x') as out:
  w=csv.writer(out)
  w.writerow(['ruta','hand_v','rest_v','hand_h','rest_h','ben_v','vrist_v','steg_v','rod_v','ben_h','vrist_h','steg_h','rod_h'])
  w.writerows(values)
 for key,d in [('före',old),('efter',values)]:
  print(key,'lägst',d.min(0).round(2).tolist(),'högst',d.max(0).round(2).tolist(),flush=True)
 cv.imwrite('kontroll/kanter-'+ver+'.png',np.hstack([past,now]))
 cv.imwrite('kontroll/armveck-'+ver+'.png',np.hstack([oldelbow,elbow]))
 assert np.all(values[:,0]==np.arange(3020,3098))
 assert np.min(values[:,[1,3]])>200
 assert np.max(values[:,[8,12]])<35
if __name__=='__main__':test(sys.argv[1])

