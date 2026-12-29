"""V10. Talets längd styr kameran. Alla tider nedan är bildrutor vid 24 b/s."""
import json,re,wave,gzip,subprocess as sp,math
from pathlib import Path
import numpy as np
from scipy import signal
D=Path(__file__).resolve().parent
R=D.parents[3];W=R/'renders/helfilm10';W.mkdir(exist_ok=True,parents=True)
G=D.parents[1]/'v9';P=D.parents[1]/'4g'
SR=44100
def n(i):return round(i*SR/24)
def src(f,c=1):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac',str(c),'-f','f32le','-']),'<f4').copy().reshape(-1,c)
def pad(a,L):return np.pad(a[:L],((0,max(0,L-len(a))),(0,0)))
def norm(a,db):return a*(10**(db/20)/max(1e-7,np.mean(a*a)**.5))
def fade(a,k=340):
 a=a.copy();z=np.linspace(0,1,min(k,len(a)//2))[:,None]
 a[:len(z)]*=z;a[-len(z):]*=z[::-1];return a
def read(p):return json.loads(Path(p).read_text())
def tc(f):
 s,ms=divmod(round(f*1000/24),1000)
 return f'00:{s//60:02}:{s%60:02},{ms:03}'
def frame(t):
 h,m,s,ms=map(int,re.split('[:,]',t))
 return round((h*3600+m*60+s+ms/1000)*24)
def lips(x,t,count):
 env=np.array([np.sqrt(np.mean(x[n(i):n(i+1)]**2))for i in range(count)])
 top=max(.03,np.percentile(env,92))
 vowels=re.findall('[aeiouyåäö]',t.lower())or'a'
 peaks=signal.find_peaks(env,height=.014,distance=2)[0]
 out=[]
 for i,h in enumerate(env):
  if h<.006 or not len(peaks):out.append([0,6,0,0]);continue
  j=np.argmin(abs(peaks-i))
  v=vowels[min(len(vowels)-1,int((j+.5)*len(vowels)/len(peaks)))]
  tall,w,teeth,tongue=(5.4,4.9,0,0)if v in 'oyuåö' else (4.65,8.9,.6,0)if v in 'ei' else (6.2,7.3,.19,.44)
  out.append([round(float(tall*min(1,(h/top)**.7)),2),w,teeth,tongue])
 return out
orig=json.loads(gzip.decompress((D/'underlag/regi.json.gz').read_bytes()))
sound=src(D/'underlag/regi.flac',2)
assert len(orig)==6147 and len(sound)==n(len(orig))
cues=[]
for chunk in (G/'regi/Toalettkon-regi.srt').read_text().strip().split('\n\n'):
 _,stamp,*txt=chunk.splitlines()
 a,b=map(frame,stamp.split(' --> '));cues.append((a,b,' '.join(txt)))
files={int(Path(o['fil']).stem[:2]):o for q in ['Emma1-klipp.json','prov/Ingrid-klipp.json'] for o in read(D.parent/q)}
room=src(R/'scenes/film/korridor.wav')
# Använd klubbens befintliga dämpade bas och rumsljud i nya klipp.
music=src(next((G/'regi').glob('music-*.wav')))
bass=norm(signal.sosfilt(signal.butter(3,[38,195],fs=SR,btype='bandpass',output='sos'),music[:,0]),-33.5)
loop=len(bass)-SR
bass[:SR]=bass[:SR]*np.sin(np.linspace(0,np.pi/2,SR))+bass[-SR:]*np.cos(np.linspace(0,np.pi/2,SR))
room=norm(room[:,0],-39)
rows=[];subs=[];audio=[];spans=[]
def keep(a,b):
 y=len(rows)
 for i in range(a,b):rows.append([i,orig[i][1],orig[i][2] if len(orig[i])>2 else None])
 for i,j,text in cues:
  if a<=i<b:
   assert j<=b,(text,i,j,b)
   subs.append((y+i-a,y+j-a,text))
  else:assert not i<a<j
 x=pad(sound[n(a):n(b)],n(len(rows))-n(y))
 audio.append(fade(x,240));spans.append([y,len(rows),'regi',a,b])
def take(id,a,b,parts=(),extra=0,quiet=0,act=None,cam=''):
 line=files.get(id)
 y=len(rows)
 if line:
  x=src(D.parent/line['fil'])
  raw=len(x)
  count=math.ceil(len(x)*24/SR)+extra
  text=line['manus']
  role='I' if 'Ingrid' in line['fil'] else 'E'
  x=fade(norm(x,-20.9 if role=='I' else -21.2),180)
 else:
  count=extra;role='';text='';x=np.zeros((1,1));raw=0
 L=n(y+count)-n(y);assert raw<=L
 x=pad(x,L)
 mouths=lips(pad(x,n(count)),text,count)
 if id==20:
  fx=src(G/'socialliberal/Klojning.wav')
  x[n(67):n(67)+len(fx)]+=fx
 for i in range(count):
  pos=i/max(1,count-1)
  g=round(np.interp(i,*zip(*act))) if act else round(a+(b-1-a)*pos)
  rows.append([g,orig[g][1],dict(id=1000+id,who=role,mouth=mouths[i],t=round(pos,4),take=id,local=i,cam=cam)])
 # Låt den sista konsonanten ligga kvar under klippet.
 bed=np.arange(n(y),n(y+count))
 mix=np.stack([room[bed%len(room)]+.24*room[(bed+SR*d)%len(room)]for d in (7,13)],axis=1)
 mix+=bass[bed%loop,None]*(.19 if quiet else .94)
 mix+=x
 for ms,g in [(29,.052),(51,.044),(85,.026),(131,.017)]:
  k=round(ms*44.1);mix[k:]+=g*x[:-k]
 mix=np.sign(mix)*np.where(abs(mix)<.73,abs(mix),.73+.16*np.tanh((abs(mix)-.73)/.16))
 audio.append(fade(mix,195))
 if line:
  if not parts:parts=[(0,count-extra,text)]
  for i,j,words in parts:
   assert 0<=i<j<=count,(id,j,count)
   subs.append((y+i,y+j,words))
 spans.append([y,len(rows),id,a,b])
keep(0,1963)
take(0,1963,1997,extra=34)
take(19,1997,2117,cam='emma')
take(20,2117,2218,extra=34,act=[(0,2117),(58,2184),(67,2191),(91,2217)],cam='gag')
take(21,2218,2410,[(0,40,'Aha…'),(43,95,'Och Maja som röstade ändå'),(95,139,'på Fi i EU-valet.')],cam='maja')
take(22,2441,2604,[(0,60,'Hur fan får man upp den när en kille precis har sagt'),(61,104,'”jag är socialliberal”?')],cam='ingrid')
take(23,2604,2667,[(0,41,'Jag tror dom har jättebra sex.'),(42,81,'Har du sett hur dom hånglar?')],cam='sex')
take(1,2667,2695,extra=32,cam='sip')
take(24,2255,2398,[(0,48,'Han säger det säkert i sängen också.'),(49,103,'Som en krydda, typ.')],extra=7,cam='krydda')
take(25,2670,2722,cam='sjukt')
take(26,2470,2541,cam='sluta')
keep(2722,2789)
take(27,2789,2851)
keep(2851,3504)
take(36,3504,3689,[(18,55,'Tänk om det är en överdos?'),(57,92,'Eller en panikattack?'),(97,151,'Det kändes som att det var väldigt mycket ångest'),(151,200,'i luften under förbandet, eller?')],quiet=1)
take(37,3691,3803,[(0,62,'Hej. Vi är inte arga längre.'),(64,123,'Kan du knacka två gånger om du lever?')],extra=21,quiet=1,cam='two')
keep(4081,6147)
start=len(rows)
timing=read(P/'tider.json')
rows.extend([[-1,-1,None,j] for j in range(timing['total'])])
subs.extend((a+start,b+start,text)for a,b,text in timing['subs'])
audio.append(pad(src(P/'mix.wav').repeat(2,axis=1),n(len(rows))-n(start)))
spans.append([start,len(rows),'Sejdeln'])
assert all(a[1]<=b[0]for a,b in zip(subs,subs[1:]))
assert not any('standby' in x or 'sjuksköterske' in x or 'Folkpartiet' in x or 'vad händer?' in x for a,b,x in subs)
assert set(files)=={s[2] for s in spans if s[2] in files}
for name,x in [('tid',rows),('text',subs),('klipp',spans)]:
 (W/(name+'.json')).write_text(json.dumps(x,ensure_ascii=False))
(D/'Toalettkon-v10.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{txt}\n\n'for i,(a,b,txt) in enumerate(subs,1)).rstrip()+'\n')
z=np.vstack(audio)
assert len(z)==n(len(rows))
with wave.open(str(W/'mix.wav'),'wb') as f:
 f.setparams((2,2,SR,len(z),'NONE','NONE'))
 f.writeframes(np.rint(z*32767).clip(-32767,32767).astype('<i2').tobytes())
print(spans,tc(len(rows)),len(subs),'textbilder')
