"""Kontrollera att tidbasen överensstämmer med ljudet och att inga talade ord kortats vid export."""
import subprocess as sp, wave,json
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
W=D.parents[3]/'renders/tempo04'
film=D/'Toalettkon-04-originaltempo.mp4'
def load(p):
 with wave.open(str(p)) as f:
  assert f.getframerate()==44100 and f.getnchannels()==1
  return np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('f')/32768
n=lambda f:round(f*44100/24)
frames=json.loads((W.parent/'tagning/hela.json').read_text())
edits=json.loads((W/'klipp.json').read_text())
after=load(W/'dialog.wav')
before=load(W.parent/'tagning/mix.wav')
ptr=shift=0
for a,b,i,j in edits+[[5926,5926,0,0]]:
 x=before[n(ptr):n(a)]
 y=after[n(ptr+shift):n(a+shift)]
 m=min(len(x),len(y))
 assert np.array_equal(x[:m],y[:m])
 ptr=b;shift+=j-i-b+a
assert shift==101 and len(after)==n(6027)
print('Alla oförändrade ljudavsnitt matchar originalmixen prov för prov.')
for t,p in [(1262,'09-Ingrid.wav'),(2607,'16-Emma.wav')]:
 x=load(D.parents[1]/'v5/repliker'/p)
 if t==1262:x=x[:int(1.915*44100)]
 y=after[n(t):n(t)+len(x)]
 for u,v in [(0,len(x)//2),(len(x)//2,len(x))]:
  assert np.corrcoef(x[u:v],y[u:v])[0,1]>.95
if film.exists():
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',film]))
 for s in info['streams']:print(s['codec_name'],s['nb_frames'],s['duration'])
 assert int(info['streams'][0]['nb_frames'])==6027
 out=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',film,'-map','0:a','-f','f32le','-']),'<f4')
 assert len(out)>=len(after)-1
 m=min(len(out),len(after))
 a=after[:m].astype(float);b=out[:m].astype(float)
 rho=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
 print('Ljudkorrelation efter AAC',rho)
 assert rho>.99
