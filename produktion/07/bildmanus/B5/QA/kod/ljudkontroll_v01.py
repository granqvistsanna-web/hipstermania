"""Kontrollera effektbanken mot sin indexfil, ZIP-kopian och bildtid i 004."""
import hashlib,sys,subprocess as sp,json,zipfile
import numpy as np
from pathlib import Path
from montage import QA
def pcm(f,frames):
 a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
 assert len(a)==1
 t=a[0]
 assert t['codec_name']=='pcm_s24le' and t['channels']==2 and t['sample_rate']=='48000'
 assert t['time_base']=='1/48000' and int(t['duration_ts'])==frames
 p=sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(f),'-map','0:a:0','-f','f32le','-'])
 b=np.frombuffer(p,'<f4').reshape(-1,2)
 assert len(b)==frames and np.isfinite(b).all() and np.abs(b).max()<1.0 and b.any()
 return b
def measure():
 root=QA/'Ljud-v01'
 catalog=json.loads((root/'Effektlista.json').read_text())
 cues=json.loads((root/'Effektskiss-v01.json').read_text())
 bank=root/'Kostymbyxorna-004-effekter-v01.zip'
 assert len(catalog)==10
 sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
 with zipfile.ZipFile(bank) as z:
  assert z.testzip() is None
  assert len(z.namelist())==13
  for n in z.namelist():
   p=(root/n.split('/',1)[1]).resolve()
   assert root in p.parents and p.read_bytes()==z.read(n)
  for track in catalog:
   p=root/track['fil']
   assert track['sha256']==sha(p) and track['license']=='CC0 1.0'
   raw=pcm(p,track['frames'])
   peak=20*np.log10(abs(raw).max())
   assert abs(peak-track['peak'])<.08
  print('Identiskt innehåll, 10 av 10 källklipp i 48 kHz stereo 24 bitar')
 ref=root/cues['fil']
 assert sha(ref)==cues['sha256']
 samples=pcm(ref,3476*2000)
 assert not samples[3464*2000:].any()
 assert len(samples)==cues['samples']
 data=dict(klipp=len(catalog),kallor=len(set(q['url'] for q in catalog)),bank=sha(bank),guide=sha(ref),provfrekvens=48000,bitar=24,sampel_per_kanal=len(samples),tyst_slut=len(samples)-3464*2000,top_dBFS=round(float(20*np.log10(abs(samples).max())),2))
 assert data['kallor']==9
 print(data)
 (QA/'kontroll/ljudbank-v01.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
if __name__=='__main__':measure()
