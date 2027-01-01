"""002 efter Emma 1 och Kalle. Källa, v5-mapp och separat byggmapp som argument."""
import json, os, sys, subprocess as sp
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

here = Path(__file__).resolve().parent
tempo = here.parent
sys.path.insert(0,str(tempo.parent/'oppning'))
from fonem import shapes

base,master,d = (Path(s).resolve() for s in sys.argv[1:4])
d.mkdir(exist_ok=True)
assert d not in (base,master)
rate,step = 48000,2000
def read(name): return json.loads((base/name).read_text())
def wav(path):
    sr,x=wavfile.read(path)
    assert sr==rate and x.dtype==np.int16
    return x.astype(float)/32768

def take(name,a,b,rms):
    raw=sp.check_output(['ffmpeg','-v','error','-i',here/name,'-ar','48000','-ac','1','-f','f32le','-'])
    x=np.frombuffer(raw,'<f4')[a*step:b*step].astype(float)
    fade=np.linspace(0,1,240)
    x[:240]*=fade
    x[-240:]*=fade[::-1]
    return x*min(rms/x.std(),.74/max(abs(x)))

def room(x):
    echo=signal.sosfilt(signal.butter(2,[150,5400],fs=rate,btype='bandpass',output='sos'),x)*.038
    out=np.column_stack([x,x])
    for ch,lag in enumerate([765,1132]):
        out[lag:,ch]+=echo[:-lag]
    return out

t,v5=read('tempo.json'),read('v5.json')
parts={k:[k,n,a,b] for k,n,a,b in t['parts']}
assert parts[2][2:]==[18,97] and parts[3][2]==137
assert parts[17][2:]==[2652,2753] and parts[26][2:]==[3235,3276]
# Sju oanvända rutor mellan de två första replikerna. Inga ändrade Flow-hastigheter.
parts[2][3]=104
t['order'][97:104]=[173]*7
absolut=np.zeros(24*step)
absolut[step:23*step]=take('Ingrid-145353.mp3',0,22,.097)
chilla=take('Kalle-145436.mp3',25,56,.095)
t['svar']={'ingrid':[m[:4] for m in shapes(absolut)],'kalle':shapes(chilla)}
# Andra knackningen får sex rutor innan vi ser dörren. Emmas ”Du”
# hörs över Johan. Tillbaka till Emma när hon kommer med förslaget.
open_at=t['order'].index(3584)+6
assert t['order'][open_at+20]==3618
t['svar']['oppning']=open_at
parts[220]=[220,22,parts[22][2],open_at]
parts[221]=[221,23,open_at,open_at+20]
parts[22][2]=open_at+20
v5['subs']=sorted([[a,b,'Absolut.' if a==157 else s] for a,b,s in v5['subs']]+[[3311,3340,'Okej, chilla.']])
# Händerna, texten och ljudet från F11 ligger nu före hela Johans svar.
ids=list(parts)
ids.remove(220)
ids.remove(221)
ids[ids.index(22):ids.index(22)]=[220,221]
ids.remove(26)
ids.insert(ids.index(23),26)
t['parts']=[parts[k] for k in ids]
for name,obj in [('tempo.json',t),('v5.json',v5)]:
    (d/name).write_text(json.dumps(obj,ensure_ascii=False))
for name in ['figurer','lager','tracks.json','bilder.json','gaster.json','hallspar.json','klipp.json','redigering.json','mun.json']:
    if not (d/name).exists(): (d/name).symlink_to(base/name)

audio=wav(base/'Tempo.wav')
assert len(audio)==3405*step
rain=wav(tempo.parent/'oppning/Balkongton.wav')
def bed(a,b,offset,level):
    dst=audio[a*step:b*step]
    dry=rain[offset*step:(offset+b-a)*step]*level
    ramp=np.clip(np.arange(len(dst))/300,0,1)
    dst+=(dry-dst)*(ramp*ramp[::-1])[:,None]
# Ta bort Mm och plåtslaget i pausen. Hämta talet före ritljuden från v5.
bed(80,97,0,.82)
bed(1435,1449,18,.81)
i=t['order'].index(1164)-40
audio[i*step:(i+25)*step]=wav(master/'v5.wav')[1164*step:1189*step]*10**(-.62/20)*32767/32768
audio[2680*step:2711*step]+=room(chilla)
# Flytta endast kören från första plinget till första ljusstrålen.
def flytta(x,old,new):
    a,b=(old-40)*step,(new-40)*step
    audio[a:a+len(x)]-=x
    audio[b:b+len(x)]+=x

kor=wav(tempo/'omtag/Anglakor.wav')
def ramp(n):
    u=np.clip(np.arange(len(kor))/n,0,1)
    return u*u*(3-2*u)
assert v5['rows'][3355][0]==3132
flytta(kor*(1.44*ramp(180)*ramp(6200)[::-1])[:,None],t['order'].index(3386),t['order'].index(3355))
# Återskapa dörrstoppet från det separata effektspåret utan Johans röst.
os.environ['D']=str(master)
sys.path.insert(0,str(tempo))
import mix as ljudmix
stop=t['order'].index(3688)
effect=ljudmix.effects(ljudmix.klipp()[1])[stop*step:(stop+5)*step].copy()
flytta(effect,stop,open_at+12)
def segment(k):
    _,_,a,b=parts[k]
    if k==2:
        x=np.concatenate([audio[a*step:97*step],rain[17*step:24*step]*.82])
        x[(80-a)*step:]+=room(absolut)
        return x
    shift=0 if k==1 else 40
    return audio[(a-shift)*step:(b-shift)*step].copy()
clips=[segment(k) for k in ids]
for left,right in zip(ids,ids[1:]):
    if (left,right) not in [(2,3),(22,26),(26,23),(25,27)]:continue
    u=np.sin(np.linspace(0,np.pi/2,360))[:,None]**2
    clips[ids.index(left)][-360:]*=1-u
    clips[ids.index(right)][:360]*=u
mix=np.concatenate(clips)
assert len(mix)==3412*step and np.abs(mix).max()<.9
wavfile.write(d/'Tempo.wav',rate,np.rint(mix*32768).astype('<i2'))
with (d/'Tempo.ffconcat').open('w') as f:
    print('ffconcat version 1.0',file=f)
    for k,n,a,b in t['parts']:
        print(f"file 'film{k}.mp4'\nduration {(b-a)/24:.9f}",file=f)
if sys.argv[4:]:
    env=dict(os.environ,D=str(d),SMS_2012='1',DIALOG_002='v3',CHARACTER_LOOK='polished')
    sp.run(['node','render.cjs',*sys.argv[4:]],cwd=tempo,env=env,check=True)
