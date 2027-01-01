from art import *
import subprocess as sp, json,shutil
video=tmp/'joined.mp4'
def capture(*args):return sp.check_output(list(args))
pts=sorted(map(int,capture('ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',str(video)).split()))
assert pts==list(range(0,5065000,1000))
def pcm(path):
 return np.frombuffer(capture('ffmpeg','-v','error','-i',str(path),'-vn','-ac','1','-ar','44100','-f','f32le','-'),np.float32)
a=pcm(source);b=pcm(video)
def corr(l,r):
 start,end=round(l*44100/24),round(r*44100/24)
 x,y=a[start:end],b[start:end]
 return float(np.sum(x*y)/np.sqrt(np.sum(x*x)*np.sum(y*y)))
scores=[(round(corr(l,r),4),n) for n,l,r,s in typ.cues]
print('Audio compared with v3, lowest cue correlations',sorted(scores)[:6],flush=True)
cap=cv.VideoCapture(str(video))
masks={}
for n,l,r,s in typ.cues:
 canvas=np.zeros((1920,1080,3),'uint8')
 typ.title(canvas,l)
 yy,xx=np.where(canvas[:,:,1]>228)
 masks[n]=(yy,xx)
assert len(masks)==110
low=[];prev=None;edits=[]
sheet=np.zeros((8*224,10*126,3),np.uint8)
for q in range(5065):
 ok,im=cap.read();assert ok,q
 if q in typ.cue:
  n,s=typ.cue[q];y,x=masks[n]
  v=im[y,x,1]
  if v.mean()<215 or np.mean(v>173)<.98:low.append((q,n,round(v.mean(),2)))
 frame=cv.resize(im,(126,224),interpolation=cv.INTER_AREA)
 if q%64==0:
  y,x=divmod(q//64,10)
  sheet[y*224:(y+1)*224,x*126:(x+1)*126]=frame
 if prev is not None and cv.absdiff(frame,prev).mean()>26:edits.append(q)
 prev=frame
assert not cap.read()[0]
print('Titles',len(low),low[:8],flush=True)
cv.imwrite(str(tmp/'check.jpg'),sheet,[cv.IMWRITE_JPEG_QUALITY,96])
assert not low
assert min(scores)[0]>.87
print('Frames',len(pts),'cuts',edits)
srt=source.with_suffix('.srt')
if 'publish' in sys.argv:
 assert not out.exists() and not out.with_suffix('.srt').exists()
 shutil.copyfile(video,out)
 shutil.copyfile(srt,out.with_suffix('.srt'))
 assert out.stat().st_size==video.stat().st_size and out.with_suffix('.srt').read_bytes()==srt.read_bytes()
 print(out)

