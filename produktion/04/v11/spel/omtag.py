"""Byt Emmas tre yttranden i V11. Ingen tidssträckning eller ny talsyntes."""
import numpy as np,json,re
from scipy.io import wavfile
from scipy.signal import find_peaks
def lips(x,words,frames):
 if words.lower().strip(' .…')=='mm':return [[0,6,0,0]]*frames
 env=np.array([np.sqrt(np.mean(x[n(i):n(i+1)]**2))for i in range(frames)])
 peak=max(.03,np.percentile(env,92))
 vowels=re.findall('[aeiouyåäö]',words.lower())or'a'
 beats=find_peaks(env,height=.014,distance=2)[0]
 out=[]
 for i,h in enumerate(env):
  if h<.006 or not len(beats):out.append([0,6,0,0]);continue
  j=np.argmin(abs(beats-i))
  v=vowels[min(len(vowels)-1,int((j+.5)*len(vowels)/len(beats)))]
  tall,w,t,l=(5.4,4.9,0,0)if v in 'oyuåö' else (4.65,8.9,.6,0)if v in 'ei' else (6.2,7.3,.19,.44)
  out.append([round(float(tall*min(1,(h/peak)**.7)),2),w,t,l])
 return out
sr=44100
def n(i):return round(i*sr/24)
def update(D,t,ed,subs,pcm,bed,room):
 takes=[
  (1593,1657,'112025',1.18,46,'Ja, fast du får gärna ta bort den.',[(10,'19',1673,1705),(36,'20',1705,1761)]),
  (1688,1783,'112025',4.75,83,'Sa inte Maja förresten att han var socialdemokrat?',[(83,'21',1792,1864)]),
  (2302,2352,'111946',10.03,64,'Alltså, som en krydda typ.',[(64,'28',2351,2405)])]
 manifest=[]
 for lo,hi,time,start,k,txt,parts in reversed(takes):
  src=D/'roster'/f'Emma-1-20261230-{time}.mp3'
  origin=bed(src)[:,0]
  if lo==1593:
   # Cut twelve silent frames between "Ja" and "fast". Keep both onsets intact.
   p=round(start*sr)
   x=np.concatenate((origin[p:p+n(10)],origin[p+n(22):p+n(22)+n(36)]))
  else:x=origin[round(sr*start):round(sr*start)+n(k)].copy()
  assert len(x)==n(k)
  level=x[abs(x)>.008].std()
  x*=min(.107/max(level,.001),.74/abs(x).max())
  ramp=np.sin(np.linspace(0,np.pi/2,360))**2
  x[:360]*=ramp;x[-360:]*=ramp[::-1]
  ticks=lips(x,txt,k)
  diff=k-(hi-lo)
  def shift(rows):
   assert all(b<=lo or a>=hi or lo<=a<b<=hi for a,b,*_ in rows)
   return [[a+diff,b+diff,*rest] if a>=hi else [a,b,*rest] for a,b,*rest in rows if b<=lo or a>=hi]
  ed=shift(ed);subs=shift(subs)
  subs.append([lo,lo+k,txt]);subs.sort()
  fresh=[]
  for count,tag,a,b in parts:
   j=len(fresh);ed.append([lo+j,lo+j+count,tag,a,b])
   fresh.extend([[round(g),'E',m] for g,m in zip(np.linspace(a,b-1,count),ticks[j:j+count])])
   clip=x[n(j):n(j+count)]
   fil=f'repliker/{tag}-Emma.wav'
   wavfile.write(D/fil,sr,np.rint(clip*32767).astype('<i2'))
   manifest.append(dict(**json.loads(src.with_suffix('.json').read_text()),fil=fil,kalla='roster/'+src.name,start=start+j/24+(.5 if tag=="20" else 0),slut=start+(j+count)/24+(.5 if tag=="20" else 0)))
  ed.sort()
  t[lo:hi]=fresh
  j=np.arange(n(lo),n(lo)+len(x))
  y=np.stack([room[(j+d*sr)%len(room),0] for d in (0,11)],axis=1)
  y[:360]*=ramp[:,None];y[-360:]*=ramp[::-1,None]
  for ch in range(2):
   for ms,g in [(0,1),(24+ch*6,.071),(52-6*ch,.046),(111,.021)]:
    delay=round(ms*sr/1000)
    y[delay:,ch]+=x[:len(x)-delay]*g
  # The old V11 mix has short voice reflections beyond the last voiced sample.
  tail=pcm[n(hi):].copy()
  tail[:360]=np.rint(tail[:360]*ramp[:,None])
  pcm=np.concatenate((pcm[:n(lo)],np.rint(np.clip(y,-.87,.87)*32767).astype('<i2'),tail))
 (D/'Emma-klipp.json').write_text(json.dumps(sorted(manifest,key=lambda r:r['fil']),indent=2))
 assert len(t)==5517 and abs(len(pcm)-n(len(t)))<=1
 return t,ed,subs,pcm
