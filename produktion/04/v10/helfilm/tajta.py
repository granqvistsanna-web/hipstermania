"""Den kortare lyssningsversionen. Alla klipp anges i helfilmens 24 b/s."""
import json, subprocess as sp, wave
import numpy as np
import klipp as k
from roller import lagg_roster
D=k.D/'tajt'
W=k.W/'tajt'
W.mkdir(exist_ok=True)
n=k.n
assert len(k.rows)==6219
# [in, ut) ur grundversionen. Klipp tystnad och byt bild på reaktionen.
cuts=[
 (313,317),(333,346),(470,481),
 (505,521),(656,676),(831,844),(964,974),(1040,1073),
 (1111,1118),(1247,1261),(1303,1316),(1333,1339),
 (1524,1535),(1612,1624),(1814,1820),(1950,1966),
 (2156,2162),(2195,2202),(2623,2631),
 # Men blä! / Har den varit låst hela tiden?
 (2706,2815),(2946,2967),(3166,3177),(3265,3271),
 (3344,3366),(3385,3390),(3417,3423),(3525,3531),(3603,3610),
 # Efter förbandet direkt till handtaget.
 (3715,3859),(3890,3902),(3947,3958),(4210,4217),
 (4366,4394),(4433,4481),(4541,4551),(4569,4579),
 # Kortare upptakt till ett och två. Vakten avbryter direkt efter två.
 (4701,4711),(4738,4747),(4905,4912),(4947,4967),(5173,5201),
 (5286,5299),(5394,5406),(5440,5448),(5559,5568),
 (6007,6021),(6097,6110),(6167,6177)]
# Utgå från råtagningarna i stället för att ändra uppspelningshastigheten.
z=k.z.copy()
frames=k.rows.copy()
def replace(first,end,voice,words,steps,quiet=False):
 count=end-first
 length=n(end)-n(first)
 assert len(voice)<=length+1  # 1837,5 sampel per bildruta
 speech=k.fade(voice,190)
 speech*=min(.098/np.sqrt(np.mean(speech**2)),.82/np.max(abs(speech)))
 x=k.pad(speech,length)
 bed=np.arange(n(first),n(end))
 mix=np.stack([k.room[bed%len(k.room)]+.24*k.room[(bed+44100*d)%len(k.room)] for d in (7,13)],axis=1)
 mix+=(.18 if quiet else .69)*k.bass[bed%k.loop,None]+x
 for ms,g in [(29,.052),(51,.044),(85,.026),(131,.017)]:
  j=round(ms*44.1)
  mix[j:]+=g*x[:-j]
 for a,b,at in steps:
  chunk=k.fade(k.z[n(a):n(b)],860)
  mix[n(at):n(at)+len(chunk)]+=.74*chunk
 return k.fade(mix),k.lips(k.pad(x,n(count)),words,count) if words else None
mansplaining=lagg_roster(k,z,replace)
mask=np.ones(len(frames),dtype=bool)
last=0
for a,b in cuts:
 assert last<a<b
 mask[a:b]=False
 last=b
order=np.flatnonzero(mask)
def pos(i):return int(order.searchsorted(i))
# Varje replik behåller sina källrutor. Korta korsfadingar i rumsljudet.
mix=np.zeros((n(len(order)),2))
parts=[]
for a,b in zip([0]+[j for i,j in cuts],[i for i,j in cuts]+[len(frames)]):
 i,j=pos(a),pos(b)
 lo,hi=n(i),n(j)
 r=790 if a else 0
 s=790 if b<len(frames) else 0
 x=k.pad(z[n(a)-r:n(b)+s+1],hi-lo+r+s)
 if r:x[:2*r]*=np.sin(np.linspace(0,np.pi/2,2*r))[:,None]
 if s:x[-2*s:]*=np.cos(np.linspace(0,np.pi/2,2*s))[:,None]
 mix[lo-r:hi+s]+=x
 parts.append([i,j,'V10',a,b])
def dub(a,b,voice,words,num,steps=()):
 i,j=pos(a),pos(b)
 x,mouths=replace(i,j,voice,words,steps)
 if num==46: # Röstbytet följer tagningens käkrörelser bildruta för bildruta.
  ref=next(o for o in k.read(k.G/'Ingrid-klipp.json') if o['fil'].endswith('46-Ingrid.wav'))
  _,mouths=replace(i,j,k.src(k.G/ref['fil'])[n(2):],ref['manus'],[])
 mix[n(i):n(j)]=x
 for t,idx in enumerate(order[i:j]):
  frames[idx]=[frames[idx][0],frames[idx][1],dict(id=num,who='I',mouth=mouths[t],t=round(t/(j-i-1),4))]
dub(4481,4541,mansplaining,'Du behöver inte din mansplaining nu.',46)
dub(4660,4796,k.src(D/'Nedrakning-Emma2.wav'),'Okej. Vi sparkar in den på tre. Ett. Två.',471,[(4731,4749,46),(4761,4780,73)])
changes={3611:'Kändes som att det var väldigt mycket ångest',4480:'Du behöver inte din mansplaining nu.',2682:'Men blä!',2799:'Har den varit låst hela tiden?',4663:'Okej. Vi sparkar in den på tre.',4749:'Ett…',4781:'Två…'}
subs=[]
for a,b,t in k.subs:
 i,j=pos(a),pos(b)
 if i==j or a==4710:continue
 if a==4663:i,j=pos(4660)+1,pos(4660)+51
 if a==4749:i,j=pos(4660)+58,pos(4660)+79
 if a==4781:i,j=pos(4660)+91,pos(4796)
 subs.append([i,j,changes.get(a,t)])
assert len(subs)==90 and all(a[1]<=b[0] for a,b in zip(subs,subs[1:]))
assert not any('mer uppåt' in t or 'sluta' in t or 'knacka två' in t or 'inte arga' in t for _,_,t in subs)
for name,x in [('tid',[frames[i] for i in order]),('text',subs),('klipp',parts),('original',order.tolist())]:
 (W/(name+'.json')).write_text(json.dumps(x,ensure_ascii=False))
(D/'Toalettkon-v10-tajt.srt').write_text(''.join(f'{i}\n{k.tc(a)} --> {k.tc(b)}\n{txt}\n\n'for i,(a,b,txt) in enumerate(subs,1)).rstrip()+'\n')
print('Längd',k.tc(len(order)),len(order),'rutor',len(subs),'texter. Topp',abs(mix).max())
mix*=min(1,.91/abs(mix).max())
with wave.open(str(W/'mix.wav'),'wb') as f:
 f.setparams((2,2,44100,len(mix),'NONE','NONE'))
 f.writeframes(np.rint(mix*32767).astype('<i2').tobytes())
mp3=W/'Alla-repliker-v10-tajt.mp3'
sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y','-i',W/'mix.wav','-c:a','libmp3lame','-b:a','320k','-metadata','title=Toalettkön och Sejdeln • V10 • Tajt klippning','-metadata','album=Hipstermania',mp3],check=True)
decoded=k.src(mp3,2)
assert len(decoded)==len(mix)
for a,b,_ in subs:
 for ch in range(2):
  assert np.corrcoef(decoded[n(a):n(b),ch],mix[n(a):n(b),ch])[0,1]>.99
mp3.replace(D/mp3.name)
