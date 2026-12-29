"""Build the shorter edit from existing takes, without remote calls."""
import numpy as np,wave,json,os,re
from pathlib import Path
os.chdir(Path(__file__).parent)
def read(file):
 with wave.open(str(file)) as f:
  v=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('float32').reshape(-1,f.getnchannels()).mean(axis=1)/32768
  if f.getframerate()!=44100:v=np.interp(np.arange(0,len(v),f.getframerate()/44100),np.arange(len(v)),v)
  return v
def sample(f):return round(f*44100/24)
def fade(x,n=400):
 x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
 return x
t=json.loads(Path('../tider.json').read_text())
x=read('../mix.wav')
# Keep original scene-frame addresses for the actor tracks.
parts=[[0,1068],[1113,2763],[3345,5968]]
def shift(n):
 return n-(45 if n>1068 else 0)-(582 if n>2763 else 0)
a,b=3683,3837
amb=read('../../../../scenes/film/korridor.wav')
bridge=amb[:sample(b)-sample(a)].copy()
bridge*=.006/np.mean(bridge**2)**.5
voices=[]
def take(id,offset,first,term,level):
 file=Path('../../storyboard/roster/'+str(id))
 voice=read(file.with_suffix('.wav'))[round(offset*44100):].copy()
 voice*=min(.82/max(abs(voice)),level/np.mean(voice**2)**.5)
 fade(voice,180)
 data=json.loads(file.with_suffix('.json').read_text())
 idx=''.join(data['characters']).index(term)
 chars=[[round((tm-offset)*24),char.lower()] for char,tm in zip(data['characters'][idx:],data['character_start_times_seconds'][idx:])]
 start=sample(first)-sample(a)
 bridge[start:start+len(voice)]+=voice
 count=round(len(voice)*24/44100)
 env=[round(min(1,np.mean(voice[sample(n):sample(n+1)]**2)**.5/level*.76),3) for n in range(count)]
 voices.append(dict(f=first,end=first+count,i=47,who='E',env=env,chars=chars))
take(56,2.60,3683,'tänk om hen',.078)
take(58,4.59,3731,'Det var ju',.089)
x[sample(a):sample(b)]=fade(bridge)
mix=np.concatenate([fade(x[sample(i):sample(j)].copy()) for i,j in parts])
mix=mix[:sample(shift(t['total']))]
with wave.open('mix.wav','wb') as f:
 f.setparams((1,2,44100,0,'NONE','NONE'));f.writeframes((mix.clip(-.97,.97)*32767).astype('<i2').tobytes())
subs=[[i,j,s] for i,j,s in t['subs'] if any(u<=i<z for u,z in parts) and not a<=i<b]
subs+= [[3683,3727,'Tänk om hen har svimmat?'],[3731,3785,'Det var ju jättemycket ångest i luften'],[3785,3836,'under förbandet, kände du inte det?']]
t['subs']=[[shift(i),shift(j),s] for i,j,s in sorted(subs)]
t['shortEdit']=dict(parts=parts,voices=voices)
t['total']=shift(t['total'])
def stamp(n):
 ms=round(n*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
Path('Toalettkon.srt').write_text(''.join(f'{j+1}\n{stamp(i)} --> {stamp(k)}\n{txt}\n\n' for j,(i,k,txt) in enumerate(t['subs'])))
Path('tider.json').write_text(json.dumps(t,ensure_ascii=False,default=float))
ps=[s for s in Path('manus.txt').read_text().splitlines() if s]
dialog=[ps[i+1] for i,z in enumerate(ps) if z in ('EMMA','INGRID','TJEJEN I BASKER','TJEJEN I KEPS','ORDNINGSVAKTEN','KILLE I JEANSJACKA')]
assert ' '.join(dialog)==' '.join(s for i,j,s in t['subs'])
print(len(dialog),'repliker',len(t['subs']),'texter',t['total'],'bilder',len(mix)/44100,'sekunder')

