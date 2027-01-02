"""Mät mönstret på båda ärmar i slutlig MP4, och kontrollera handleden vid fickan.
Använd endast kalibreringen från E, ingen bildsökning för att rätta måttet."""
import numpy as np, cv2 as cv
from pathlib import Path
import json,csv,sys
cv.setNumThreads(2)
P=Path('prov/Lovisa-v07')
track=json.loads((P/'Reglage.json').read_text())
cam=np.asarray(track['camera'],'f')
shift=np.load(P/'Armar.npz')['d']
def at(m):return np.vstack([np.float32(m),[0.,0.,1.]])
def exam(version):
 movie=Path('prov',version,'13.mp4')
 cap=cv.VideoCapture(str(movie))
 assert cap.isOpened()
 # Två fläckgrupper i överarmen, med lite marginal till ärmkanter och krage.
 points=[(228,465),(210,509),(468,459),(483,505)]
 def piece(p,M,j):
  x,y=p
  dx=shift[j,y-325,int(x>330)]
  xx,yy=np.meshgrid(np.arange(x-14,x+15,dtype='f')+dx,np.arange(y-18,y+19,dtype='f'))
  a=M[0,0]*xx+M[0,1]*yy+M[0,2]
  b=M[1,0]*xx+M[1,1]*yy+M[1,2]
  p=cv.remap(frame,a.astype('f'),b.astype('f'),cv.INTER_LINEAR)
  return cv.cvtColor(p,cv.COLOR_BGR2GRAY)
 rows=[];pics=[]
 for j in range(86):
  ok,frame=cap.read()
  assert ok
  if j<8:continue
  M=at(cam)@at(track['coat'][j])
  patches=[piece(p,M,j) for p in points]
  if j==8:ref=last=patches
  def corr(samples):return [float(cv.matchTemplate(a,b,cv.TM_CCOEFF_NORMED)[0,0]) for a,b in zip(patches,samples)]
  aa=corr(ref);bb=corr(last)
  row=[3012+j,*aa,*bb]
  thumbs=[]
  for u,v in track['hand'][j]:
   x,y=map(round,cam@np.float32([u,v,1.]))
   hand=frame[y-10:y+11,x-10:x+11].astype('i')
   row.append(np.count_nonzero((hand[:,:,2]-hand[:,:,0])>45))
   thumbs.append(frame[y-52:y+72,x-53:x+53])
  rows.append(row)
  if j in [8,19,30,45,59,72,85]:pics.append(np.hstack(thumbs))
  last=patches
 assert not cap.read()[0]
 cap.release()
 data=np.asarray(rows)
 assert len(rows)==78
 out=Path('kontroll/tyg-'+version+'.csv')
 with open(out,'x') as file:
  w=csv.writer(file)
  w.writerow(['ruta','v1','v2','h1','h2','v1_forr','v2_forr','h1_forr','h2_forr','hand_v','hand_h'])
  w.writerows(rows)
 cv.imwrite('kontroll/fickor-'+version+'.jpg',np.vstack(pics),[cv.IMWRITE_JPEG_QUALITY,97])
 print('Min',data.min(0).round(3))
 print('Ruta',data[data.argmin(0),0].astype(int).tolist())
 print('Median',np.median(data,0).round(3))
if __name__=='__main__':exam(sys.argv[1])

