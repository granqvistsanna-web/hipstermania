"""002 utkast 3. Tider i 24 b/s. Röstklippen behåller sin inspelade hastighet."""
import os,sys,runpy,json,subprocess as sp
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy import signal
here=Path(__file__).resolve().parent
os.chdir(here)
d=Path(os.environ['D']).resolve()
src=Path('../../ljud/002-v3')
# Från glöden till svart. En start per replik, gemensamt anslag för nej.
starts=[0,74,157,186,333,422,451,590,705,734,800,1031,1260,1328,1395,1444,
        1479,1544,1567,1630,1761,1815,1872,1941,2010,2034,2100,2142,
        2197,2357,2391,2566,2592,2653,2843,2874,2943,3034,3078,3144,3335,
        3370,3461,3659,3708,3754]
cuts=[0,72,184,521,587,733,1254,1323,1477,1671,1731,1811,2195,2387,2591,2899,3019,3101,3161,3257,3329,3361,3445,3601,3623,3657,3704,3784]
roles=dict(E='Emma',I='Ingrid',J='Johan')
sr=48000
length=cuts[-1]*2000
def read(name):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',src/(name+'.mp3'),'-ac','1','-ar','48000','-f','f32le','-']),'<f4')
raw={r:read(name) for r,name in roles.items()}
stems={r:np.zeros(length,'f') for r in roles}
subs=[];log=[]
for line in Path('repliker.txt').read_text().splitlines():
 n,r,a,b,text=line.split(' ',4)
 n,a,b=int(n),float(a),float(b)
 t=starts[n]
 v=raw[r][round(a*sr)-3120:round(b*sr)+4320].copy()
 v[:1920]*=np.linspace(0,1,1920)
 v[-2880:]*=np.linspace(1,0,2880)
 rms=np.sqrt(np.mean(v[abs(v)>.006]**2))
 gain=min(.868/max(abs(v)),.133/rms)*(.60 if n==38 else .88 if n in [2,44,45] else 1)
 k=t*2000-3120
 assert not stems[r][k:k+len(v)].any()
 stems[r][k:k+len(v)]=v*gain
 log.append(dict(n=n,name=roles[r],frame=t,start=a,end=b,dB=round(float(20*np.log10(gain)),2)))
 if n==38 and r=='I':continue
 cues=text.split('|')
 end=min(starts[n+1] if n<45 else cuts[-1]-7,t+max(22,round((b-a)*24)+4))
 for i,part in enumerate(cues):
  if i:
   sec,part=part.split(' ',1)
   t=starts[n]+round((float(sec)-a)*24)
   subs[-1][1]=t
  subs.append([t,end,part])
assert {v['n'] for v in log}==set(range(1,46)) and len(log)==46
assert all(a<b<=c for (a,b,_),(c,_,_) in zip(subs,subs[1:]))
edit=dict(cuts=cuts,starts=starts,subs=subs,clips=log)
Path('klipp.json').write_text(json.dumps(edit,ensure_ascii=False,indent=1))

# Bygg om befintliga atmosfär- och effektlager från källorna utan dialog.
os.chdir('../../helfilm-v2')
sys.path.insert(0,str(Path.cwd()))
import tider
tider.title=str(d/'miljo')
tider.voice=np.zeros_like(tider.voice)
tider.skip=0
runpy.run_path('ljud.py')
os.chdir(here)
_,base=wavfile.read(d/'miljo.wav')
base=base.astype('f')/32768
# Sätt ljudankare vid paketet, blosset, burken, surret och dörren.
# Långa tillägg fylls med ren balkongton, samtliga skarvar tonas.
anchors=[(0,0),(241,205),(454,307),(577,416),(1010,653),(1701,1317),
         (2632,2091),(2899,2352),(3133,2588),(3370,2805),(3688,3047),(3724,3065),(3784,3120)]
bed=np.zeros((length,2),'f')
def place(frame,source,count):
 a,s=frame*2000,source*2000
 fade=2400 if a else 0
 if fade:
  g=np.linspace(0,1,fade)[:,None]
  bed[a-fade:a]+=g*(base[s-fade:s]-bed[a-fade:a])
 bed[a:a+count*2000]=base[s:s+count*2000]
last=0
for (t,s),(u,w) in zip(anchors,anchors[1:]):
 # Håll handlingarna i normal fart på var sida om klippet.
 span=min(w-s,u-t)
 half=span//2
 place(t,s,half)
 pos=t+half
 while pos<u-span+half:
  size=min(130,u-span+half-pos)
  place(pos,945+(pos%101),size)
  pos+=size
 place(pos,w-(span-half),span-half)
dry=sum(stems.values())
mix=bed+dry[:,None]
reflection=signal.sosfilt(signal.butter(2,[150,5400],fs=sr,btype='bandpass',output='sos'),dry)*.038
for ch,lag in enumerate([765,1132]):mix[lag:,ch]+=reflection[:-lag]
mix[-12000:]*=np.linspace(1,0,12000)[:,None]
def save(name,v):
 assert abs(v).max()<1,abs(v).max()
 wavfile.write(src/(name+'.wav'),sr,np.rint(v*32767).astype('<i2'))
save('002',mix)
# En munform per röst och bildruta. Mät öppning, rundning och s-ljud i röstspåret.
def shapes(v):
 x=v.reshape(-1,2000)
 rms=np.sqrt((x*x).mean(1))
 spectrum=abs(np.fft.rfft(x*np.hanning(2000),axis=1))**2
 def band(lo,hi):return spectrum[:,lo//24:hi//24].sum(1)
 power=band(80,10000)+1e-8
 hiss=np.clip(2*band(3400,10000)/power,0,1)
 low=band(120,480)/power
 vowel=np.clip(1.7*band(510,1300)/power,0,1)
 rounded=np.clip(low*1.6-2.8*band(1400,3200)/power,0,1)
 strength=np.clip((rms-.003)/.139,0,1)**.65
 opening=(3.9+3.4*vowel+1.1*(1-low))*strength*(1-.59*hiss)
 width=6+(3.8-5.3*rounded)*np.sqrt(strength)
 teeth=np.clip(.39+.62*hiss-.24*rounded,0,1)
 return np.column_stack([opening,width,teeth,.6*vowel,rounded]).round(3).tolist()
mouth={}
for r,v in stems.items():
 save(roles[r]+'-synk',v)
 mouth[r]=shapes(v)
(d/'mun.json').write_text(json.dumps(mouth,separators=(',',':')))
print(len(subs),'texter',length/sr,'s',abs(mix).max(),mix.std())
