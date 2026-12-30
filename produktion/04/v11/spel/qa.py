import numpy as np,json,wave,subprocess as sp,sys
from pathlib import Path
w=Path('renders/spel11').resolve()
r=w.parents[1]
d=r/'produktion/04/v11/spel'
f=d/'Toalettkon-v11b-9x16.mp4'
def load(key):return json.loads((w/(key+'.json')).read_text())
tid=load('tid');cap=load('captionY');cues=load('text');N=len(tid)
meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))
video,audio=meta['streams']
print(video['width'],video['height'],video['avg_frame_rate'],video['duration'],audio['codec_name'],audio['duration'],audio['channels'],flush=True)
assert int(video['nb_frames'])==N and video['avg_frame_rate']=='24/1' and audio['channels']==2 and abs(float(audio['duration'])-N/24)<.001
assert abs(float(video['duration'])-N/24)<.00001
with wave.open(str(w/'mix.wav')) as q:
 pcm=np.frombuffer(q.readframes(q.getnframes()),'<i2').reshape(-1,2)
for file in [f,d/'Toalettkon-v11b.mp3']:
 decoded=np.frombuffer(sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',file,'-map','0:a','-f','s16le','-']),'<i2').reshape(-1,2)
 assert len(pcm)<=len(decoded)<len(pcm)+2048
 worst=1.
 for a,b,*_ in load('klipp'):
  k=slice(round(a*44100/24),round(b*44100/24))
  for ch in [0,1]:
   value=np.corrcoef(pcm[k,ch],decoded[k,ch])[0,1]
   worst=min(worst,value)
 print(file.name,'correlation',worst,flush=True)
 for a,b,tag,*_ in load('klipp'):
  if tag not in ['19','20','21','28','41','48']:continue
  with wave.open(str((d.parent if tag in ['41','48'] else d)/'repliker'/(tag+('-Kalle.wav' if tag in ['41','48'] else '-Emma.wav')))) as source:
   x=np.frombuffer(source.readframes(source.getnframes()),'<i2')
  start=round(a*44100/24)
  corr=max(np.corrcoef(x,decoded[start+j:start+j+len(x),0])[0,1] for j in [-1,0,1])
  print(tag,round(a/24,3),round(corr,4),flush=True)
  assert corr>.9
 assert worst>.965
positions=[cap[row[0]] if not 2527<=i<2588 else 294 for i,row in enumerate(tid)]
expected=np.zeros(N,int)
for a,b,txt in cues:
 assert len(set(positions[a:b]))==1,(a,b,txt)
 expected[a:b]=positions[a]
ref=np.load(r/'renders/duo10/dark-ica.npy')
black=[];lost=[];stuck=[];missing=[];diff=[];last=None
width,height=180,320
samples=[154,600,931,1512,1598,1617,1693,2306,2546,2634,2970,3125,3226,3243,3264,3278,3613,3658,3691,3729,3891,4779,4812,5209,5324,5367,5432,5487]
montage=[]
with sp.Popen(['ffmpeg','-nostdin','-threads','3','-v','error','-xerror','-i',f,'-an','-filter_threads','2','-vf','scale=180:320:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
 for i,(base,role,shape,*bar) in enumerate(tid):
  raw=p.stdout.read(width*height*3)
  rgb=np.frombuffer(raw,'u1').reshape(height,width,3)
  if i in samples:montage.append(raw)
  if rgb.max()<20:black.append(i)
  gray=np.einsum('ijk,k->ij',rgb,[.299,.587,.114],dtype=np.float32,casting='unsafe')
  delta=np.mean(gray<17)-ref[base]
  if delta>.02 and np.mean(gray<9)>.015:lost.append((i,round(float(delta),3)))
  if expected[i]:
   y=round(expected[i]/6)
   if (rgb[max(0,y-23):y+23,9:-9,1]>165).sum()<9:missing.append(i)
  if last is not None:
   dif=abs(gray-last).mean()
   if dif<.015:stuck.append(i)
   diff.append(dif)
  last=gray
 assert not p.stdout.read(1) and p.wait()==0
sp.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-video_size','180x320','-i','-','-vf','tile=7x4','-frames:v','1','-q:v','2',w/'film.jpg'],input=b''.join(montage),check=True)
print('stuck',stuck[:60]);print('black',black[:30],'lost',len(lost),lost[:15],'missing caption',missing[:25],'motion median',np.median(diff),'still',len(stuck),flush=True)
assert not missing and not lost and black==list(range(N-12,N)) and np.median(diff)>.1
print('Full validation passed.',flush=True)
