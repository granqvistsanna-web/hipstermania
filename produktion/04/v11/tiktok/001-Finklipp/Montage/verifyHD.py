import csv,cv2 as cv,hashlib
from pathlib import Path
from source720 import names
from cache import root
d=root/'flow-001/Klipp-001/Flow-720p'
used={v:k for k,v in names.items()}
clips=sorted(d.glob('*.mp4'))
assert len(clips)==67 and set(used)<=set(f.name for f in clips)
with open('Flow-720p.csv','w',encoding='utf-8-sig')as out:
 w=csv.writer(out,delimiter=';',lineterminator='\n');w.writerow(['Fil','Urval','Bredd','Höjd','Bilder','Bilder per sekund','SHA256'])
 digests=set()
 for f in clips:
  c=cv.VideoCapture(str(f));wh=[int(c.get(i)) for i in [3,4,7,5]]
  assert sorted(wh[:2])==[720,1280] and wh[2:]==[96,24],(f,wh)
  c.set(1,95);assert c.read()[0],f
  c.release()
  sha=hashlib.sha256(f.read_bytes()).hexdigest();digests.add(sha)
  w.writerow([f.name,used.get(f.name,'')]+wh+[sha])
 print(len(digests),len(used))
