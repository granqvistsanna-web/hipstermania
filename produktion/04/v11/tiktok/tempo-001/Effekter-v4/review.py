"""Normal and half-speed checks at the edit points with action and object contact."""
from frames import *
import subprocess as sp
spans=[(292,328),(404,429),(633,713),(769,804),(1088,1155),(1843,1885),(2076,2119),(2372,2403),(2450,2488),(3097,3140),(3296,3343),(3415,3443),(3589,3629),(3672,3704),(3760,3835),(4143,4168),(4420,4488)]
if variant == '-polerad':
 spans.extend([(430,498),(4816,4917)])
test='+'.join(f'between(n,{a},{b})' for a,b in spans)
sp.run(['ffmpeg','-v','error','-y','-threads','4','-i',str(tmp/'joined.mp4'),'-an','-vf',f"select='{test}',scale=360:640,setpts=N/(24*TB)",'-c:v','libx264','-preset','veryfast','-crf','15',str(tmp/'normal.mp4')],check=True)
sp.run(['ffmpeg','-v','error','-y','-i',str(tmp/'normal.mp4'),'-an','-vf','setpts=2*PTS','-r','24','-c:v','libx264','-crf','14',str(tmp/'half.mp4')],check=True)
for name in ['normal','half']:
 cap=cv.VideoCapture(str(tmp/(name+'.mp4')))
 rows=[];i=0
 while True:
  ok,a=cap.read()
  if not ok:break
  if i%10==0:rows.append(cv.resize(a,(90,160),interpolation=cv.INTER_AREA))
  i+=1
 while len(rows)%12:rows.append(rows[-1])
 cv.imwrite(str(tmp/(name+'.jpg')),np.vstack([np.hstack(rows[k:k+12]) for k in range(0,len(rows),12)]))
