"""4C. Tider anges i 24 b/s relativt första försöket med kortet."""
from pathlib import Path
import numpy as np
import json,subprocess,wave
here=Path(__file__).resolve().parent
root=here.parents[2]
work=root/'renders/dorren'
work.mkdir(exist_ok=True,parents=True)
v5=here.parent/'v5'
old=json.loads((v5/'tider.json').read_text())
start,end=-173,646
# Lokal ruta, källruta, löpande talklocka, ny regi
shots=[[start,3614,1,0],[0,3786,0,1],[78,3787,1,1],[167,3875,0,1],
       [263,3876,1,0],[336,3949,1,1],[390,4002,0,1],[460,4003,1,1],
       [478,4021,1,0],[581,4124,1,1],[611,4154,0,1]]
line='Vi behöver inte din mansplaining nu.'
rate=44100
sample=lambda n:round(n*rate/24)
def read(file):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',file,'-ac','1','-ar',str(rate),'-f','f32le','-']),'<f4').astype(float)
def put(f,x,gain=1):
    a=sample(f-start)
    mix[a:a+len(x)]+=gain*x
hall=read(root/'scenes/film/korridor.wav')[:sample(end-start)]
mix=hall*.011/np.std(hall)
subs=[]
for num,at in [(29,start),(30,-99),(31,78),(32,263),(33,460)]:
    src=old['lines'][num-1]
    audio=read(next((v5/'repliker').glob(f'{num}-*.wav')))
    for lag,gain in [(0,1),(.031,.055),(.057,.037),(.081,.022),(.116,.012)]:
        put(at+lag*24,audio,gain)
    for a,b,words in old['subs']:
        if src['f']<=a<src['end']:
            subs.append([at+a-src['f']-start,at+b-src['f']-start,words])
# Korta upptakten och klipp efter "nu". Sista fristående ljudet hör inte till repliken.
x=read(here/'roster/Ingrid-1.mp3')[sample(3):sample(62)].copy()
x[:220]*=np.linspace(0,1,220)
x[-550:]*=np.linspace(1,0,550)
x*=np.interp(np.arange(len(x))*24/rate,[0,20,23,28,47,51,59],[1,1,1.14,1.06,1.06,1.17,1.17])
x*=min(.112/np.std(x),.8/max(abs(x)))
for lag,gain in [(0,1),(.031,.055),(.057,.037),(.081,.022),(.116,.012)]:
    put(164+lag*24,x,gain)
subs.append([164-start,225-start,line])
# Återanvänd dörrklick och fotsteg ur 4G. Klipp bort anslagets bas för kortet.
foley=read(here.parent/'4g/mix.wav')
def cue(at,src,duration,gain,speed=1,thin=False):
    x=foley[sample(src):sample(src+duration)].copy()
    if thin:x-=np.convolve(x,np.ones(45)/45,'same')
    x=np.interp(np.arange(0,len(x),speed),np.arange(len(x)),x)
    x[:45]*=np.linspace(0,1,45)
    x*=np.linspace(1,0,len(x))**1.25
    put(at,x,gain)
for n,g in [(0,.52),(13,.55),(24,.28),(29,1.42),(45,1.16),(52,.53),(56,.5),(60,.48),
            (64,.5),(67,.51),(70,.54),(73,.53),(77,.44),(239,.32),(253,.46),(351,1.55),(353,.63)]:
    cue(n,14.48,2.1,g,1.28 if n==29 else .87+.08*(n%5),True)
for n in [410,414,423,427,448,451,456,465,629,632]:
    cue(n,26 if n%2 else 30,3.8,1.85 if n<610 else .95,.9+.07*(n%4))
mix[:500]*=np.linspace(0,1,500)
mix[-sample(6):]*=np.linspace(1,0,sample(6))
assert np.isfinite(mix).all() and max(abs(mix))<1
with wave.open(str(work/'mix.wav'),'wb') as w:
    w.setparams((1,2,rate,0,'NONE','NONE'))
    w.writeframes(np.rint(mix*32767).astype('<i2').tobytes())
def stamp(n):
    ms=round(n*1000/24)
    return f'00:00:{ms//1000:02},{ms%1000:03}'
(here/'Dorren.srt').write_text('\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{s}\n' for i,(a,b,s) in enumerate(sorted(subs),1)))
(here/'tider.json').write_text(json.dumps(dict(start=start,end=end,shots=shots,line=line,recorded=True),ensure_ascii=False,indent=2)+'\n')
