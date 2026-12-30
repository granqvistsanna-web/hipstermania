"""Utgå från den godkända V11-mixen. Tyst reaktionsbild och förlängd pubscen."""
import json,subprocess as sp
from pathlib import Path
import numpy as np
from scipy.io import wavfile
D=Path(__file__).resolve().parent
R=D.parents[3]
W=R/'renders/spel11'
W.mkdir(exist_ok=True,parents=True)
src=R/'renders/v11'
def read(key):return json.loads((src/(key+'.json')).read_text())
def save(key,x):(W/(key+'.json')).write_text(json.dumps(x,ensure_ascii=False))
t=read('tid')
ed=read('klipp')
subs=read('text')
sr,pcm=wavfile.read(src/'mix.wav')
assert sr==44100 and len(t)==5427 and len(pcm)==round(len(t)*sr/24)
def n(i):return round(i*sr/24)
def bed(file):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',file,'-ac','2','-ar',str(sr),'-f','f32le','-']),'<f4').reshape(-1,2).copy()
room=bed(R/'scenes/film/korridor.wav')
pub=bed(D.parents[1]/'v10/helfilm/tajt/roster/Sejdeln-miljo.flac')
room=room*(.010/room.std())
from omtag import update
def insert(i,rows,tag,bg):
 global ed,subs,t,pcm
 k=len(rows)
 assert k%2==0 and len(bg)==n(k)
 assert all(not a<i<b for a,b,*_ in subs)
 subs=[[a+k,b+k,s] if a>=i else [a,b,s] for a,b,s in subs]
 if ed[-1][0]<i<ed[-1][1]:
  a,b,s,j,l=ed.pop()
  ed.extend([[a,i,s,j,j+i-a],[i,b,s,j+i-a,l]])
 assert all(not a<i<b for a,b,*_ in ed)
 ed=[[a+k,b+k,*r] if a>=i else [a,b,*r] for a,b,*r in ed]
 ed.append([i,i+k,tag,rows[0][0],rows[-1][0]+1]);ed.sort()
 t[i:i]=rows
 # A short equal-power transition on the atmos tracks only.
 p=n(i);m=400
 ramp=np.linspace(0,np.pi/2,m)[:,None]
 audio=bg.astype('f')*32767
 audio[:m]*=np.sin(ramp);audio[-m:]*=np.cos(ramp)
 pcm[p-m:p]=np.rint(pcm[p-m:p]*np.cos(ramp))
 pcm[p:p+m]=np.rint(pcm[p:p+m]*np.sin(ramp))
 pcm=np.concatenate((pcm[:p],np.rint(audio).astype('<i2'),pcm[p:]))
rest=[0,6,0,0]
insert(5415,[[5364,'-',rest,282+j] for j in range(54)],'Efter Mm',pub[n(202):n(256)])
insert(5290,[[5255,None,None] for j in range(14)],'Sejdeln',pub[n(135):n(135)+n(14)])
for j in range(43):
 # Continue to the first syllable in real time, including the moving background.
 t[5290+j]=[5255+round(29*j/43),'-',rest,149+42*j/43]
amb=np.stack([room[(np.arange(n(38))+s*sr)%len(room),0] for s in (2,13)],axis=1)
insert(3258,[[3295,'-',rest] for _ in range(38)],'Blick',amb)
t,ed,subs,pcm=update(D,t,ed,subs,pcm,bed,room)
# The last half sample rounds in the opposite direction after the inserts.
assert abs(len(pcm)-n(len(t)))<=1
pcm=np.pad(pcm,((0,max(0,n(len(t))-len(pcm))),(0,0)))[:n(len(t))]
assert len(pcm)==n(len(t)) and ed[-1][1]==len(t) and all(j[1]==l[0] for j,l in zip(ed,ed[1:]))
save('tid',t);save('klipp',ed);save('text',subs);save('captionY',read('captionY'))
wavfile.write(W/'mix.wav',sr,pcm)
def tc(i):
 s,m=divmod(round(i*1000/24),1000)
 return f'00:{s//60:02}:{s%60:02},{m:03}'
(D/'Toalettkon-v11b.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{txt}\n\n'for i,(a,b,txt) in enumerate(subs,1)).rstrip()+'\n')
sp.run(['ffmpeg','-v','error','-y','-i',W/'mix.wav','-b:a','256k',D/'Toalettkon-v11b.mp3'],check=True)
print(len(t),[r for r in ed if r[2] in ['Blick','Sejdeln','Efter Mm']])
