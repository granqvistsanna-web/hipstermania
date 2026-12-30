"""Preserve V11b, except for the brief anticipation and the noise after typ."""
from pathlib import Path
import numpy as np
from scipy.io import wavfile
import json,subprocess as sp
D=Path(__file__).resolve().parent
R=D.parents[3]
W=R/'renders/mesh11'
W.mkdir(parents=True,exist_ok=True)
src=R/'renders/spel11'
def read(key):return json.loads((src/(key+'.json')).read_text())
def save(key,x):(W/(key+'.json')).write_text(json.dumps(x,ensure_ascii=False))
t,ed,subs=map(read,['tid','klipp','text'])
sr,pcm=wavfile.read(src/'mix.wav')
def n(i):return round(i*sr/24)
assert sr==44100 and len(t)==5517 and len(pcm)==n(len(t))
room=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',R/'scenes/film/korridor.wav','-ac','2','-ar',str(sr),'-f','f32le','-']),'<f4').reshape(-1,2)
room=room*(.010/room.std())
def ambience(start,dur):
 j=np.arange(dur)+start
 return 32767*np.stack([room[(j+d*sr)%len(room),0] for d in (0,11)],axis=1)
# The final /p/ releases at 2.16 s. Two non-speech transients start at 2.295 s.
# Restore only that part of the original corridor bed, including the stereo reflections.
lo,hi=next(row[:2]for row in ed if row[2]=='28')
assert (lo,hi)==(2272,2336)
start=n(lo);length=n(hi)-start
ramp=np.sin(np.linspace(0,np.pi/2,360))**2
bed=ambience(n(2302),length)
bed[-360:]*=ramp[::-1,None]
keep=np.cos(np.clip((np.arange(length)/sr-2.226)/.049,0,1)*np.pi/2)**2
pcm[start:start+length]=np.rint(pcm[start:start+length]*keep[:,None]+bed*(1-keep[:,None]))
(D/'repliker').mkdir(exist_ok=True)
voice=wavfile.read(D.parent/'spel/repliker/28-Emma.wav')[1]
wavfile.write(D/'repliker/28-Emma.wav',sr,np.rint(voice*keep).astype('<i2'))
for j in range(lo+54,hi):t[j][2]=[0,6,0,0]
# Hold Emma's lips closed in the gap. Spread the existing pocket movement over the extra frames.
a=1593;k=6;p=n(a);size=n(k)
assert t[a][0]==1673 and not any(l<a<h for l,h,*_ in subs+ed)
amb=ambience(p,size)
m=240
ramp=np.sin(np.linspace(0,np.pi/2,m))**2
amb[:m]*=ramp[:,None];amb[-m:]*=ramp[::-1,None]
pcm[p-m:p]=np.rint(pcm[p-m:p]*ramp[::-1,None]);pcm[p:p+m]=np.rint(pcm[p:p+m]*ramp[:,None])
pcm=np.concatenate((pcm[:p],np.rint(amb).astype('<i2'),pcm[p:]))
pcm=np.pad(pcm,((0,max(0,n(len(t)+k)-len(pcm))),(0,0)))[:n(len(t)+k)]
t[a:a]=[[0,'E',[0,6,0,0]] for _ in range(k)]
for j,g in enumerate(np.linspace(1673,1704,10+k)):t[a+j][0]=round(g)
def shift(rows):return [[l+k,h+k,*tail] if l>=a else [l,h,*tail] for l,h,*tail in rows]
ed=shift(ed);subs=shift(subs)
ed.append([a,a+k,'Paus',1673,t[a+k][0]]);ed.sort()
next(row for row in ed if row[2]=='19')[3]=t[a+k][0]
assert len(t)==5523 and len(pcm)==n(len(t)) and ed[-1][1]==len(t) and all(j[1]==l[0]for j,l in zip(ed,ed[1:]))
save('tid',t);save('klipp',ed);save('text',subs);save('captionY',read('captionY'))
wavfile.write(W/'mix.wav',sr,pcm)
def tc(i):
 s,m=divmod(round(i*1000/24),1000)
 return f'00:{s//60:02}:{s%60:02},{m:03}'
(D/'Toalettkon-v11c.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{txt}\n\n'for i,(a,b,txt) in enumerate(subs,1)).rstrip()+'\n')
sp.run(['ffmpeg','-v','error','-y','-i',W/'mix.wav','-b:a','256k',D/'Toalettkon-v11c.mp3'],check=True)
