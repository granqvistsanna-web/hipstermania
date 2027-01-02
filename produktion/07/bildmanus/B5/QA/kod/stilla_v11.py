"""Skilj kodningsbrus från faktisk rörelse i 15 och 16 i exporterad H.264."""
from roll_v11 import *
sys.path.insert(0,str(QA/'kod'))
from kontroll import dec
import montage as m
os.chdir(QA.parents[1])
def mask():
 union=np.zeros((H,W),np.uint8)
 for k in range(3098,3464):
  n=SEQ[k][0]
  for i,key in enumerate(sp4.positions[str(k)]):
   lay,x,y=a.face(n,i==0,key[0])
   union[y:y+len(lay),x:x+lay.shape[1]]|=lay[:,:,3]
 union[:440]=255
 # Täck skalfiltrets yttersta kant. Inga undantag för krage, hår, knut, axlar eller hus.
 return np.uint8(cv.dilate(union,np.ones((13,13),'uint8'))==0)
def measure(version):
 apply('v11')
 msk=mask()
 assert cv.countNonZero(msk)>1330000
 start=None;old=None;data=[]
 for k,(_,y,uv) in enumerate(dec(QA/m.path(version),3098,3464),3098):
  if start is None:start=y;old=y
  d=cv.absdiff(y,old)
  acc=cv.absdiff(y,start)
  def stats(q):
   q=cv.bitwise_and(q,q,mask=msk)
   return [cv.mean(q,mask=msk)[0],cv.minMaxLoc(q)[1],cv.countNonZero(np.uint8(q>=16)),cv.countNonZero(np.uint8(q>=32)),cv.minMaxLoc(cv.GaussianBlur(q,(9,9),2.3))[1]]
  data.append([k,*stats(d),*stats(acc)])
  old=y
 assert len(data)==366
 h='ruta,snitt,max,16,32,max_utjamnad,snitt_fran_start,max_fran_start,16_fran_start,32_fran_start,max_fran_start_utjamnad'
 target=out('kontroll/lasning-'+version+'-mp4.csv')
 np.savetxt(target,np.array(data),fmt=['%d']+['%.5f','%d','%d','%d','%d']*2,delimiter=',',header=h,comments='')
 print('Stillayta',cv.countNonZero(msk),'rutor',len(data))
 print('Högsta värde',dict(zip(h.split(','),np.amax(np.array(data),axis=0).round(5).tolist())))
if __name__=='__main__':measure(sys.argv[1])
