"""48 kHz, tvåtusen sampel per filmruta. Gemensam ljudbild fram till klippningen."""
import numpy as np
from scipy import signal
from scipy.io import wavfile
from pathlib import Path
import subprocess as sp, json, os
os.chdir(Path(__file__).parent)
Path('work').mkdir(exist_ok=True)
sr=48000
N=10*sr
rng=np.random.default_rng(1284)
def read(file,ch):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',file,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-']),'<f4').reshape(-1,ch)
voice=read('../ljud/17-19-dialog.wav',1)
clips=json.loads(Path('../ljud/Tidslinje.json').read_text())['clips']
assert [r['voice_frame']-2472 for r in clips if 31<=r['n']<=33]==[15,48,48,127]
assert len(voice)==N and not np.any(voice[92*2000:116*2000])
room=read('../../../scenes/film/korridor.wav',2)[:N]
def band(x,lo,hi):
    return signal.sosfilt(signal.butter(2,[lo,hi],fs=sr,btype='bandpass',output='sos'),x,axis=0)
def rms(x,v):
    return x*v/x.std()
def fade(x,a,b):
    v=np.clip((x-a)/(b-a),0,1)
    return v*v*(3-2*v)
t=np.arange(N)[:,None]/2000
door=fade(t,2,14)-fade(t,64,77)
air=rms(band(rng.normal(size=(N,2)),115,950),.0014)+rms(band(rng.normal(size=(N,2)),1500,7100),.0013)
air+=rms(band(rng.normal(size=(N,1)),47,210),.0016)
amb=air+rms(band(room,145,680),.0025)+rms(band(room,120,3500),.012)*door
fx=np.zeros_like(amb)
def put(f,sound,peak,pan=.4):
    a=round(f*2000)
    fx[a:a+len(sound)]+=sound[:,None]*peak/max(abs(sound))*np.array([1-pan,1+pan])
def knock(f,peak,base,wood=False):
    u=np.arange(10000)/sr
    x=band(rng.standard_normal(len(u)),150,1900 if wood else 7200)*np.exp(-u/.006)
    for h,k,v in [(1,.04,.5),(2.14,.022,.28),(4.65,.016,.18),(7.16,.009,.12)]:
        x+=v*np.sin(2*np.pi*base*h*u)*np.exp(-u/k)
    put(f,x*fade(u,0,.0007),peak)
for args in [(1,.055,428),(2.9,.13,252),(3.36,.06,607),(7.5,.04,381),(76.34,.14,90,True),(77.13,.14,372),(77.7,.065,762)]:
    knock(*args)
for f in rng.uniform(.25,236,58):
    u=np.arange(1800)/sr
    x=np.exp(-u/.006)*(.5*np.sin(6.283*(rng.uniform(600,2800)*u+u*u*11045))+.19*rng.standard_normal(len(u)))
    put(f,x*fade(u,0,.0007),rng.uniform(.002,.011),rng.uniform(-.72,.72))
# En kort vibration i tyg, med uppvarvning och eftergång.
u=np.arange(16080)/sr
phase=2*np.pi*np.cumsum(100+49*fade(u,0,.048)-44*fade(u,.19,.322))/sr
buzz=(np.sin(phase)+.63*np.sin(2*phase)+.29*np.sin(3*phase)+.16*np.sin(5*phase)+.23*band(rng.standard_normal(len(u)),350,2600))
put(116,buzz*(fade(u,0,.023)-fade(u,.206,.318))*(1+.1*np.sin(u*166)),.093,.055)
for f,d,level in [(3,.32,.017),(65,.47,.02),(120,.52,.025)]:
    u=np.arange(round(d*sr))/sr
    put(f,band(rng.standard_normal(len(u)),260,2200)*np.sin(np.pi*u/d)**2,level,.12)
bed=amb+fx
mix=(bed+voice)*(fade(t,0,.42)-fade(t,239.36,239.99))
assert abs(mix).max()<1
# Endast rumstonen korsas vid skarven. Dialogen efter snittet är identisk.
i=96*2000
short=np.concatenate([mix[:i],mix[i+24000:]])
g=fade(np.arange(1440)[:,None],0,1439)
short[i-1440:i]=(1-g)*mix[i-1440:i]+g*mix[i+24000-1440:i+24000]
for name,x in [('A',mix),('B',short)]:
    wavfile.write('work/'+name+'.wav',sr,np.rint(x*32767).astype('<i2'))
    print(name,len(x),abs(x).max(),x.std())
