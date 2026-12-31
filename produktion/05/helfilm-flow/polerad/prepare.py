"""Läs frilagda Flow-tagningar, mät huvudena och behåll originalens färger innanför kanten."""
from pathlib import Path
import cv2 as cv,numpy as np,subprocess as sp,os,json,hashlib,wave
from concurrent.futures import ThreadPoolExecutor
os.chdir(Path(__file__).parent)
d=Path(os.environ['D'])
src=Path('../../flow-helkropp/prov')
cv.setNumThreads(1)
clips={p.stem:p for p in Path('../frilagt').glob('*.mov')}
clips.update({p.name[:3]:p for p in (src/'alfa-omgang-02').glob('F*.mov')})
def sha(p):
 with open(p,'rb') as f:
  h=hashlib.sha256()
  for x in iter(lambda:f.read(1024**2),b''): h.update(x)
 return h.hexdigest()
def stock():
 files=[*src.glob('F*.mp4'),*Path('../../flow-balkongen/klipp').glob('*.mp4'),Path('../../flow-18-emma/prov/Flow-original.mp4')]
 downloads={sha(p):p.name for p in (Path.home()/'Downloads').glob('*.mp4') if p.stat().st_size<10000000}
 rows=[]
 for p in sorted(files)+sorted(clips.values()):
  key=sha(p)
  info=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-of','json','-show_entries','stream=width,height,r_frame_rate,nb_frames',p]))['streams'][0]
  rows.append(dict(file=str(p),sha256=key,download=downloads.get(key),**info))
 Path('kallor.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
def vector(k,frame,j,ref):
 if k in ['F04','F02','F11','F06']:return []
 if k=='F07':
  # Även öronen byter sida vid vändningen. Följ kindernas fria yta i ögonhöjd.
  r,g,b,a=frame[111:151].astype('f').transpose(2,0,1)
  skin=(a>200)&(r>190)&(r-g>47)
  ix=np.where(skin.sum(0)>20)[0]
  bias=np.interp(j,[0,20,36,48,57,72,95],[-14,-13,-5,0,7,13,13])
  return [(ix[0]+ix[-1])/2+bias,139+np.interp(j,[0,22,44,68,95],[0,-1,-4,-1,0]),0,1]
 if k=='F09': x,y,u,v,cx,cy=124,20,251,139,186,105
 elif k=='F08':x,y,u,v,cx,cy=90,16,206,125,124,67
 elif k=='Emma-bloss':x,y,u,v,cx,cy=82,48,277,151,187,137
 elif k.startswith('Emma') or k in ('F05','F10'):x,y,u,v,cx,cy=82,48,277,177,187,137
 else:x,y,u,v,cx,cy=94,52,263,175,150,139
 r,g,b,a=frame[y:v,x:u].astype('f').transpose(2,0,1)
 skin=np.clip((r-g-32)/42,0,1)*np.clip((r-125)/71,0,1)*a/255
 if not ref:ref.extend([skin,np.eye(2,3,dtype='f')])
 _,m=cv.findTransformECC(ref[0],skin,ref[1].copy(),cv.MOTION_AFFINE,(3,55,.00002),None,5)
 ref[1]=m
 offset=10 if k=='F10' else 0
 loc=m@[cx-x-offset,cy-y,1]+[x+offset,y]
 return [*loc,np.degrees(np.arctan2(m[1,0]-m[0,1],m[0,0]+m[1,1])),np.sqrt(np.linalg.det(m[:,:2]))]
def one(item):
 k,p=item
 w,h=(640,360) if k in ['F02','F04','F06','F09','F11'] else (360,640)
 raw=sp.Popen(['ffmpeg','-v','error','-threads','2','-i',p,'-pix_fmt','rgba','-f','rawvideo','-'],stdout=sp.PIPE)
 pts=[];ref=[]
 with (d/(k+'.rgba')).open('wb') as out:
  for j in range(79 if k=='F03' else 96):
   im=np.frombuffer(raw.stdout.read(w*h*4),np.uint8).reshape(h,w,4).copy()
   pts.append(vector(k,im,j,ref))
   # Ta kantfärgen från heltäckande grannar. Avlägsna små gröna fläckar i håret.
   a=im[:,:,3]
   edge=(cv.erode(a,None,iterations=2)<230)&(a>0)
   src=im[:,:,:3]
   inner=(a>240).astype('f')
   weight=cv.GaussianBlur(inner,(9,9),1.85)
   color=cv.GaussianBlur(src*inner[:,:,None],(9,9),1.85)/np.maximum(.001,weight[:,:,None])
   edge &= weight>.08
   src[edge]=np.clip(color[edge],0,255)
   r,g,b=cv.split(src.astype('f'))
   bad=(g>r+6)&(g>b+4)&(a>0)
   src[:,:,1][bad]=np.maximum(r,b)[bad]
   a[:]=cv.GaussianBlur(a,(5,5),.76)
   out.write(im)
  if k=='F03':
   for _ in range(17):out.write(im)
 assert raw.wait()==0
 pts=np.array(pts)
 if pts.size:
  q=cv.GaussianBlur(pts,(1,7),1.15)
  if k=='F07':q[0:17,0]=150
  q[:,3]=q[:,3].clip(.95,1.05)
  print(k,q[::12].round(2).tolist(),flush=True)
  return k,q.round(3).tolist()
 return k,[]
def sound():
 result={}
 for role,path in [('I','ingrid-195113/Ingrid'),('E','emma-002/Emma')]:
  with wave.open('../../ljud/'+path+'-synk.wav') as f:
   assert f.getframerate()==48000 and f.getnchannels()==1
   s=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('f')/32768
  if role=='I':
   for start,count in [(713,36),(614,24),(104,36)]:s=np.insert(s,start*2000,np.zeros(count*2000))
  assert len(s)==3348*2000
  result[role]=np.sqrt((s.reshape(-1,2000)**2).mean(axis=1)).round(5).tolist()
 return result
with ThreadPoolExecutor(4) as pool:
 tracks=dict(pool.map(one,sorted(clips.items())))
(d/'tracks.json').write_text(json.dumps(dict(tracks=tracks,rms=sound())))
if not os.getenv("DIALOG_002"):stock()
