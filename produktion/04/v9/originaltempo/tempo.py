"""Alla röster spelas med en ljudsekund per filmsekund. Flytta bild och text vid klipp."""
from pathlib import Path
import numpy as np
import sys, json, re, wave
D=Path(__file__).resolve().parent
A=D.parent/'arbetskopia'
sys.path.insert(0,str(A))
import klipp as k
W=k.R/'renders/tempo04'
W.mkdir(parents=True,exist_ok=True)
n=k.n
source=k.read(k.W/'mix.wav')
timeline=json.loads((k.W/'hela.json').read_text())
assert len(timeline)==5926 and len(source)==n(5926)
assert np.max(np.abs(source-np.clip(np.concatenate(k.mix),-.997,.997)))<.00015
# A room tone bridge and eye movement fill each restored pause.
edits=[];takes=[];cutaways=[];mix=[];cues=[];target=cursor=0
def splice(a,b,rows,snd):
 global target,cursor
 assert cursor<=a<=b and len(snd)<=n(len(rows))+1
 copylen=a-cursor
 mix.append(k.fit(source[n(cursor):n(a)],n(target+copylen)-n(target)))
 target+=copylen
 seg=k.fit(snd,n(target+len(rows))-n(target))
 mix.append(seg)
 edits.append([a,b,len(cutaways),len(cutaways)+len(rows)])
 cutaways.extend(rows)
 target+=len(rows)
 cursor=b
def pause(at,count,look,src=None):
 f,(meta)=timeline[at-1] if src==None else timeline[src]
 assert meta['mouth'][0]<.4,(at,meta)
 addition=[[f,dict(meta,rest=look,phase=(i+1)/(count+1),mouth=[0,6,0,0])] for i in range(count)]
 start=n(at)%len(k.room)
 bridge=k.room[start:start+n(count)]*1.14
 splice(at,at,addition,k.fade(bridge))
def pickup(a,b,role,sound,text,pre,post):
 # Never shorten a take to fit animation. Allocate enough frames, then pad with ambience.
 count=pre+int(np.ceil(len(sound)*24/44100))+post
 f0=timeline[a][0];f1=timeline[b-1][0]
 frames=np.linspace(f0,f1,count).round().astype(int)
 speech=np.zeros(n(count),dtype='f')
 speech[n(pre):n(pre)+len(sound)]=sound
 shapes=k.lip(speech,text)
 rows=[[int(f),dict(id=timeline[a][1]['id'],who=role,mouth=shapes[i],t=i/(count-1))] for i,f in enumerate(frames)]
 start=n(a)%len(k.room)
 ambient=k.room[start:start+len(speech)]*1.18
 y=ambient+speech
 for ms,g in [(29,.052),(51,.044),(85,.026),(131,.017)]:
  delay=round(ms*44.1)
  y[delay:]+=g*speech[:-delay]
 takes.append((target+a-cursor+pre,sound))
 splice(a,b,rows,k.fade(y))
pause(474,7,'sweater')
pause(1039,27,'wait')
pickup(1226,1265,'I',k.fade(k.read(D.parents[1]/'v5/repliker/09-Ingrid.wav')[:int(1.915*44100)]),'Jag gillade ju båda dina.',2,3)
pause(1483,9,'count')
pause(1825,14,'phone')
pause(1887,7,'look')
pickup(2528,2633,'E',k.read(D.parents[1]/'v5/repliker/16-Emma.wav'),'Ja, det värsta är att de ligger säkert jättebra med varandra. Det är så jävla sjukt.',3,5)
pause(3985,7,'turn')
pause(4264,5,'call')
total=target+len(timeline)-cursor
mix.append(k.fit(source[n(cursor):],n(total)-n(target)))
master=np.concatenate(mix)
assert len(master)==n(total)
for start,sound in takes:
 aligned=master[n(start):n(start)+len(sound)]
 print('Tagning',start,len(sound),np.corrcoef(aligned,sound)[0,1])
 assert np.corrcoef(aligned,sound)[0,1]>.95
with wave.open(str(W/'dialog.wav'),'wb') as w:
 w.setparams((1,2,44100,len(master),'NONE','NONE'))
 w.writeframes((np.clip(master,-.999,.999)*32768).astype('<i2').tobytes())
(W/'tider.json').write_text(json.dumps(cutaways))
(W/'klipp.json').write_text(json.dumps(edits))
def move(f,atstart=True):
 shift=0
 for a,b,i,j in edits:
  if a==b==f and not atstart:break
  if f>=b:shift+=j-i-b+a
  elif f>a:return a+shift+round((f-a)*(j-i)/(b-a))
 return f+shift
def tc(f):
 s,ms=divmod(round(f*1000/24),1000)
 return '00:%02d:%02d,%03d'%(s//60,s%60,ms)
for i,(a,b,t) in enumerate(k.subs,1):
 x,y=move(a),move(b,False)
 if i in (8,9,10,11):
  x,y,t={8:(793,840,'Majas kille.'),9:(840,953,'När jag skrev på eventet att dom hade bokat fyra indieband och inte en enda tjej,'),10:(953,1039,'då skrev han ”Tråkigt att du känner så”.'),11:(1039,1081,'Och så lajkade du det.')}[i]
  x,y=move(x),move(y,False)
 if i==33:y=x+69;t='Ja, det värsta är att dom ligger säkert jättebra med varandra.'
 if i==34:x=move(2528)+69;t='Det är så jävla sjukt.'
 assert y>x and (not cues or x>=cues[-1][1]),(i,x,y,cues[-1])
 if len(t)>39:
  cut=min([j for j,c in enumerate(t) if c==' '],key=lambda j:abs(j-len(t)/2)-(4 if t[j-1] in '.,?!' else 0))
  t=t[:cut]+'\n'+t[cut+1:]
 cues.append((x,y,t))
(D/'Toalettkon-04-originaltempo.srt').write_text(''.join(f'{i}\n{tc(x)} --> {tc(y)}\n{t}\n\n' for i,(x,y,t) in enumerate(cues,1)))
print('Extra bilder',len(cutaways),'Totalt',total,edits)
