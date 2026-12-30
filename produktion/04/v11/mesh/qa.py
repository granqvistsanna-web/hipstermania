import numpy as np,json,wave,subprocess as sp,sys
from pathlib import Path
w=Path('renders/mesh11').resolve()
r=w.parents[1]
d=r/'produktion/04/v11/mesh'
f=d/'Toalettkon-v11c-9x16.mp4'
def load(key):return json.loads((w/(key+'.json')).read_text())
tid=load('tid');cap=load('captionY');cues=load('text');N=len(tid)
meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))
video,audio=meta['streams']
print(video['width'],video['height'],video['avg_frame_rate'],video['duration'],audio['codec_name'],audio['duration'],audio['channels'],flush=True)
assert int(video['nb_frames'])==N and video['avg_frame_rate']=='24/1' and audio['channels']==2 and abs(float(audio['duration'])-N/24)<.001
assert abs(float(video['duration'])-N/24)<.00001
with wave.open(str(w/'mix.wav')) as q:
 pcm=np.frombuffer(q.readframes(q.getnframes()),'<i2').reshape(-1,2)
def n(i):return round(i*44100/24)
old=wave.open(str(r/'renders/spel11/mix.wav'))
before=np.frombuffer(old.readframes(old.getnframes()),'<i2').reshape(-1,2)
assert np.array_equal(before[n(2272):n(2272)+round(2.22*44100)],pcm[n(2278):n(2278)+round(2.22*44100)])
assert np.array_equal(before[n(2342):n(5500)],pcm[n(2348):n(5506)])
assert [line[0]for line in cues if line[-1].startswith('Ja, fast')]==[1599]
assert all(tid[i][2][0]==0 for i in range(1593,1599))
assert not any(a<=i<b for a,b,_ in cues for i in range(1593,1599))
for file in [f,d/'Toalettkon-v11c.mp3']:
 decoded=np.frombuffer(sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',file,'-map','0:a','-f','s16le','-']),'<i2').reshape(-1,2)
 assert len(pcm)<=len(decoded)<len(pcm)+2048
 for start,end in [(2.28,2.38),(2.47,2.54)]:
  clip=decoded[n(2278)+round(start*44100):n(2278)+round(end*44100)]
  print('Post-typ dBFS',round(20*np.log10(clip.std()/32768),1))
  assert clip.std()/32768<.02
 worst=1.
 for a,b,*_ in load('klipp'):
  k=slice(round(a*44100/24),round(b*44100/24))
  for ch in [0,1]:
   value=np.corrcoef(pcm[k,ch],decoded[k,ch])[0,1]
   worst=min(worst,value)
 print(file.name,'correlation',worst,flush=True)
 for a,b,tag,*_ in load('klipp'):
  if tag not in ['19','20','21','28','41','48']:continue
  # Compare untouched dialogue to V11b, and compare the repaired line with the clean stem.
  if tag=='28':
   with wave.open(str(d/'repliker/28-Emma.wav')) as q:
    x=np.frombuffer(q.readframes(q.getnframes()),'<i2')
  else:
   x=before[n(a-6):n(b-6),0]
  start=round(a*44100/24)
  corr=max(np.corrcoef(x,decoded[start+j:start+j+len(x),0])[0,1] for j in [-1,0,1])
  print(tag,round(a/24,3),round(corr,4),flush=True)
  assert corr>.9
 assert worst>.965
positions=[cap[row[0]] if not 2533<=i<2594 else 294 for i,row in enumerate(tid)]
expected=np.zeros(N,int)
for a,b,txt in cues:
 assert len(set(positions[a:b]))==1,(a,b,txt)
 expected[a:b]=positions[a]
# Compare dark pixels against the preceding export on the same timeline.
reference=d.parent/'spel/Toalettkon-v11b-9x16.mp4'
def reference_luma():
 raw=sp.check_output(['ffmpeg','-v','error','-xerror','-threads','3','-i',reference,'-an','-vf','scale=108:192:flags=area,format=gray','-f','rawvideo','-'])
 frames=np.frombuffer(raw,'u1').reshape(5517,192,108)
 return (frames<17).mean(axis=(1,2))
ref=reference_luma()
black=[];lost=[];stuck=[];missing=[];diff=[];last=None
width,height=180,320
samples=[225,600,1044,1424,1591,1595,1603,1615,1710,2279,2307,2336,2552,2640,2976,3131,3232,3270,3619,3664,3697,3897,4795,4818,5215,5280,5373,5493]
montage=[]
with sp.Popen(['ffmpeg','-nostdin','-threads','3','-v','error','-xerror','-i',f,'-an','-filter_threads','2','-vf','scale=180:320:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
 for i,(base,role,shape,*bar) in enumerate(tid):
  raw=p.stdout.read(width*height*3)
  rgb=np.frombuffer(raw,'u1').reshape(height,width,3)
  if i in samples:montage.append(raw)
  if rgb.max()<20:black.append(i)
  gray=np.einsum('ijk,k->ij',rgb,[.299,.587,.114],dtype=np.float32,casting='unsafe')
  delta=np.mean(gray<17)-ref[i if i<1593 else max(1592,i-6)]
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
