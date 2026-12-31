"""Kontrollera läppar, röstens fördröjning och vilka komprimerade rutor som bytts."""
import os,json,csv,subprocess as sp
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
d=Path(os.environ['D'])
plan=json.load(open('plan.json'))
frames=np.load(d/'clean.npy')
hist=np.abs(np.diff(frames.astype('i2'),axis=0)).mean((1,2))
((k,u,v,shot),)=plan['units']
start=plan['start']
stem='Hipstermania-Balkongen'
rate,mix=wavfile.read(stem+'.wav')
_,base=wavfile.read('../nytt-slut/'+stem+'.wav')
raw=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',plan['voice'],'-f','f32le','-ac','1','-ar','48000','-']),'<f4')
assert rate==48000
assert np.array_equal(base[:start*2000],mix[:start*2000])
assert np.array_equal(base[start*2000+len(raw):],mix[start*2000+len(raw):])
assert int(np.max(np.abs(mix.astype(np.int32))))<32767
data=json.loads((d/f'data{k}.json').read_text())
assert len(data)==v-u
labels={0:'Nä',14:'han',16:'skulle',22:'bara',27:'hämta',34:'sin',38:'pedal',46:'och',49:'dra',65:'Han',67:'ville',72:'ha',75:'en',77:'cigg',85:'for',89:'the',92:'road'}
with open('Bildrutor.csv','w',encoding='utf-8-sig',newline='') as fp:
 out=csv.writer(fp)
 out.writerow(['film','5C','replik','ordstart','rms dB','mun x','mun y','rotation','öppning','halvbredd','tänder','tunga','rundning','fingrar x','fingrar y','bildändring'])
 for i,r in enumerate(data,u):
  assert r['index']==i and r['shot']==shot and r['triangles']>0
  assert r['I'][3]==r['E'][3]==0
  j=i-start
  x=raw[j*2000:(j+1)*2000] if j>=0 else []
  level=round(10*np.log10(1e-10+np.mean(x*x)),1) if len(x) else ''
  out.writerow([i,i-2472,j,labels.get(j,''),level,*np.round(r['J'],3),*np.round(r['palm'],3),round(hist[i-1],4)])
def mouth(t):
 return data[start+t-u]['J'][3:]
for f in [*range(u-start,0),*range(8,13),22,30,31,38,*range(58,64),*range(100,v-start)]:
 assert mouth(f)[0]==0, f
for f in (3,15,23,28,33,43,52,66,73):
 assert mouth(f)[0]>4,f
for f in (17,35,77,78,79,85,86):
 assert mouth(f)[2]>.85,f
for f in (87,94,96):
 assert mouth(f)[4]>.75,f
palm=np.array([r['palm'] for r in data])
assert np.max(np.linalg.norm(np.diff(palm,axis=0),axis=1))<14
print('Kontroll av',len(data),'bildrutor. B, M, P, pauser, vokaler, s, f och rundning godkända.')
print('Oförändrade PCM-sampel före och efter den nya ljudfilen.')
def check_audio(src,f):
 buf=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-ss',str((f-12)/24),'-i',src,'-t','5.5','-f','f32le','-ac','2','-ar','48000','-']),'<f4').reshape(-1,2).mean(axis=1)
 for a,b in [(0,57),(65,100)]:
  ref=raw[a*2000:b*2000]
  best=np.argmax(signal.correlate(buf,ref,mode='valid',method='fft'))
  delta=best-(12+a)*2000
  score=np.corrcoef(buf[best:best+len(ref)],ref)[0,1]
  assert abs(delta)<100 and score>.92,(src,delta,score)
  print(src,'fras',1+(a>0),'förskjutning',delta,'sampel, korrelation',round(score,5))
def packets(src):
 p=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts_time,data_hash','-show_data_hash','sha256','-of','json',src])
 q=json.loads(p)['packets']
 lookup={int(round(float(x['pts_time'])*24)):x['data_hash'] for x in q}
 assert sorted(lookup)==list(range(len(q)))
 return [lookup[i] for i in range(len(q))]
for src in [stem+'.mp4',stem+'-textad.mp4','Balkongen-5C.mp4']:
 check_audio(src,start-2472 if '5C' in src else start)
check_audio('Johan-36.mp4',start-u)
a=packets('../nytt-slut/'+stem+'.mp4')
b=packets(stem+'.mp4')
short=packets('Balkongen-5C.mp4')
assert len(a)==len(b)==3184 and len(short)==712
diff=[i for i in range(len(b)) if a[i]!=b[i]]
assert diff==list(range(u,v)),diff[:5]
assert short==b[2472:]
print('Endast rutor',u,'till',v-1,'ändrade mot föregående 5C. Utdragets alla 712 bildrutor är identiska med mastern.')
