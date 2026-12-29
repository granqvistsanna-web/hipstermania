"""A separate cut of Burkarna. Keep all four original reads intact."""
import numpy as np, wave,json,os
from pathlib import Path
os.chdir(Path(__file__).parent)
def read(file):
 with wave.open(str(file)) as f:
  x=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('float32')/32768
  x=x.reshape(-1,f.getnchannels()).mean(axis=1)
  if f.getframerate()!=44100:x=np.interp(np.arange(0,len(x),f.getframerate()/44100),np.arange(len(x)),x)
  return x
def smp(n):return round(n*44100/24)
def fade(x,n=200):
 x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
 return x
take=json.loads(Path('../v4/tider.json').read_text())
cues=json.loads(Path('../v4/repliker.json').read_text())[:4]
v=take['voices'][:4]
total=476
mix=np.zeros(smp(total))
def add(f,x):
 start=smp(f)
 mix[start:start+len(x)]+=x
room=read('../../../scenes/film/korridor.wav')
room*=.012/np.mean(room**2)**.5
for n in range(0,len(mix),len(room)-44100):
 x=room[:len(mix)-n].copy()
 fade(x,min(len(x)//2,22050))
 mix[n:n+len(x)]+=x
mix*=np.interp(np.arange(len(mix)),[smp(i) for i in [0,48,69,219,234,258,278,318,336,396,416,436,451,476]],[1.45,1.3,1,1,.6,.54,1,.9,.72,.92,.6,.62,1.18,.85])
subs=[]
for cue,voice,start in zip(cues,v,[86,121,173,257]):
 x=read(cue['reuse']+'.wav' if cue['reuse'] else '../v4/roster/03.wav')
 x=fade(x[:smp(voice['end']-voice['f'])].copy())
 x*=min(.85/max(abs(x)),.11/(np.mean(x*x)**.5))
 add(start,x)
 for i,g in [(0.8,.062),(1.4,.039),(1.98,.024)]:add(start+i,x*g)
 voice['end']+=start-voice['f'];voice['f']=start
 if cue['n']==4:subs.extend([[start,start+35,'Det var en investering.'],[start+40,voice['end'],'Det här är en princip.']])
 else:subs.append([start,voice['end'],cue['text']])
rng=np.random.default_rng(744)
def rustle(f,d,vol,bw=7):
 u=np.arange(smp(d))/44100
 noise=np.convolve(rng.normal(0,1,len(u)),np.ones(bw)/bw**.5,'same')
 x=noise*np.sin(np.pi*u/u[-1])**1.4*vol
 add(f,x*(.69+.22*np.sin(17*u)+.09*np.cos(49*u)))
def bump(f,hz,vol):
 u=np.arange(10240)/44100
 x=np.sin(2*np.pi*hz*u)+.42*np.sin(2*np.pi*hz*2.15*u)+.17*np.sin(2*np.pi*hz*4.74*u)
 add(f,fade(x*vol*np.exp(-u*34),90))
for f,d in [(72,16),(131,14),(235,8),(326,18),(346,21),(373,13)]:
 rustle(f,d,.004 if f<320 else .0065,31)
for f in [70,79]:bump(f,97,.033)
for f in [143,342,360,394]:
 bump(f,722,.014);bump(f+.28,1320,.008);rustle(f,2.4,.004)
add(415,read('../storyboard/burkar.wav')*1.1)
fade(mix,6000)
with wave.open('mix.wav','wb') as f:
 f.setparams((1,2,44100,0,'NONE','NONE'))
 f.writeframes((mix.clip(-.97,.97)*32767).astype('<i2').tobytes())
def stamp(n):
 ms=round(n*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
Path('Toalettkon.srt').write_text(''.join(f'{j+1}\n{stamp(i)} --> {stamp(k)}\n{txt}\n\n' for j,(i,k,txt) in enumerate(subs)))
Path('tider.json').write_text(json.dumps(dict(total=total,voices=v,subs=subs,events=[],opening=True),ensure_ascii=False))
print(total,len(mix)/44100,max(abs(mix)),subs)
