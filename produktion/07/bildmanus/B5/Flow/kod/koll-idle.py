from pathlib import Path
import cv2 as cv,numpy as np,subprocess as sp,json
root=Path(__file__).resolve().parents[1]
dst=root/'montage'
def check(p):
 streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
 assert len(streams)==1
 s=streams[0];assert (s['width'],s['height'],s['r_frame_rate'])==(1080,1920,'24/1')
 print(p.name,s['nb_frames'],s['duration'],flush=True)
 return int(s['nb_frames'])
def sample(p,ks):
 cap=cv.VideoCapture(str(p))
 frames=[]
 for k in ks:
  cap.set(cv.CAP_PROP_POS_FRAMES,k)
  ok,img=cap.read();assert ok,k
  frames.append(img)
 cap.release()
 return frames
def small(img):return cv.resize(img,(225,400),interpolation=cv.INTER_AREA)
grid=[]
for p in sorted((dst/'greenscreen').glob('*.mp4')):
 assert check(p)==96
 a,mid,b,c=sample(p,[6,31,71,94])
 delta=cv.cvtColor(cv.absdiff(a,b),cv.COLOR_BGR2GRAY)
 emma=p.stem.startswith('B')
 fixed=delta[:485 if emma else 570]
 print('diff',cv.boundingRect((delta>18).astype('uint8')),np.sum(delta>18),'head',fixed.mean(),'feet',delta[1880:].mean(),'hold',cv.absdiff(b,c).mean())
 assert np.sum(delta>18)>500 and fixed.mean()<1.1 and delta[1880:].mean()<1.1 and cv.absdiff(b,c).mean()<1
 q=small(b)
 dd=small(cv.applyColorMap(np.uint8(np.clip(delta.astype('f')*3,0,255)),cv.COLORMAP_INFERNO))
 grid.append(np.hstack([q,dd]))
cv.imwrite(str(root/'kontroll/variation.jpg'),np.vstack((np.hstack(grid[:3]),np.hstack(grid[3:]))))
if not (dst/'Sex-vilororelser.mp4').exists():quit()
plan=json.loads((dst/'idle/rorelser.json').read_text())
assert len(plan)==6
seq=[]
for row in plan:
 p=dst/'idle'/(row['id']+'.mp4')
 count=check(p);assert count==row['outFrame']-row['inFrame']
 seq.append(np.hstack([small(x) for x in sample(p,[8,count-3])]))
cv.imwrite(str(root/'kontroll/utdrag.jpg'),np.vstack((np.hstack(seq[:3]),np.hstack(seq[3:]))))
assert check(dst/'Sex-vilororelser.mp4')==sum(q['outFrame']-q['inFrame'] for q in plan)
master=dst/'Kostymbyxorna-B5-Flow.mp4'
assert check(master)==3476
assert master.with_suffix('.srt').read_bytes()==(root.parent/'Kostymbyxorna-B5.srt').read_bytes()
shots=[25,175,496,503,507,513,518,1100,1720,2055,2375,2794,2952,3000,3120,3313,3420,3475]
pics=sample(master,shots)
assert pics[-1].max()<7
cv.imwrite(str(root/'kontroll/film.jpg'),np.vstack([np.hstack([small(im) for im in pics[j:j+6]]) for j in range(0,len(pics),6)]))
for k,frame in zip(shots[-4:-1],pics[-4:-1]):
 ref=sample(root.parent/'Kostymbyxorna-B5.mp4',[k])[0]
 print('slutbild',k,cv.absdiff(frame,ref).mean())
 assert cv.absdiff(frame,ref).mean()<3
