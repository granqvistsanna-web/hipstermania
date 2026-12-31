"""Kontrollera hela den inbrända texten i det avkodade videospåret.
Färg inne i bokstäverna samt läge, första och sista ruta för varje block.
"""
import numpy as np, cv2 as cv, subprocess as sp, csv, os, sys
from pathlib import Path
src=Path(sys.argv[1]).resolve();d=Path(sys.argv[2]).resolve();d.mkdir(exist_ok=True,parents=True)
os.chdir(Path(__file__).resolve().parents[1]/'Montage');sys.path.insert(0,str(Path.cwd()))
from typotempo import cues,cue,title,banner,N,ms
cv.setNumThreads(1)
w,h=954,250;ox,oy=32,160
vid=sp.Popen('ffmpeg -v error -xerror -threads 3 -i'.split()+[src]+f'-filter_threads 1 -vf crop={w}:{h}:{ox}:{oy},scale=in_color_matrix=bt709 -an -pix_fmt bgr24 -f rawvideo -'.split(),stdout=sp.PIPE)
text={};painted=np.zeros((1920,1080,3),'uint8')
for n,a,b,s in cues:
 painted[:]=0;title(painted,a);mat=painted[oy:oy+h,ox:ox+w]
 bright=cv.inRange(mat,(207,226,240),(255,255,255))
 core=cv.erode(bright,None,iterations=1)
 yy,xx=np.where(core>0)
 white=cv.inRange(mat,(125,130,148),(255,255,255))
 plate=cv.inRange(mat,(5,5,5),(100,87,100))
 assert len(yy)>90 and min(xx)>10 and max(xx)<w-10
 assert np.sum(painted[:,:,2]>244)==np.sum(mat[:,:,2]>244)
 text[n]=(yy,xx,white>0,plate>0,xx.min()+ox,xx.max()+ox)
stats={n:[]for n,*_ in cues};before={};after={}
starts={a-1:n for n,a,b,t in cues};ends={b:n for n,a,b,t in cues}
for q in range(N):
 frame=np.frombuffer(vid.stdout.read(w*h*3),np.uint8).reshape((h,w,3))
 if q not in cue and q not in starts and q not in ends:continue
 bg=cv.inRange(frame,(0,0,0),(88,74,78))>0
 letters=cv.inRange(frame,(120,135,156),(255,255,255))>0
 def test(n):
  yy,xx,surface,panel,l,r=text[n]
  # Testa både bokstavsform och den mörka plattan, också när två repliker angränsar.
  iou=np.sum(letters & surface)/max(1,np.sum((letters & panel)|surface))
  return iou
 if q in starts:before[starts[q]]=test(starts[q])
 if q in ends:after[ends[q]]=test(ends[q])
 if q in cue:
  n,t=cue[q];yy,xx,letters0,panel,l,r=text[n]
  dots=frame[yy,xx]
  hit=np.mean((dots[:,2]>212)&(dots[:,0]>174)&(dots[:,1]>202))
  black=np.mean(bg[panel])
  stats[n].append([test(n),hit,black,*np.median(dots[:,::-1],axis=0)])
assert not vid.stdout.read() and vid.wait()==0
vals=[]
with (d/'Textbild.csv').open('w',newline='',encoding='utf-8-sig')as f:
 wri=csv.writer(f,delimiter=';',lineterminator='\n')
 wri.writerow(['Block','In','Ut (exkl.)','Text','Rader','Rutor','Vänster px','Höger px','Lägsta formöverensstämmelse','Lägsta täckning i bokstäverna','Mörk platta','Median RGB','Likhet rutan före','Likhet rutan efter'])
 for n,a,b,s in cues:
  yy,xx,_,_,l,r=text[n];m=np.array(stats[n]);assert len(m)==b-a
  val=[*m[:,:3].min(axis=0).round(5),round(before[n],4),round(after[n],4)];vals.append(val)
  col=' '.join(map(str,np.median(m[:,3:],axis=0).round().astype(int)))
  wri.writerow([n,ms(a),ms(b),s.replace('\n',' '),1+s.count('\n'),b-a,l,r,*val[:3],col,*val[3:]])
A=np.array(vals);print('Block',len(A),'textade rutor',len(cue),'min',A.min(axis=0),'max',A.max(axis=0))
for i in [*A.argmin(axis=0)[:3],*A.argmax(axis=0)[3:]]:print(int(i)+1,A[i])
assert np.all(A[:,:2]>.93) and np.all(A[:,3:]<.8) and len(A)==110
