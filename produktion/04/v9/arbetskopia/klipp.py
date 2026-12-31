import re, json, wave, subprocess, textwrap
import numpy as np
from pathlib import Path
D=Path(__file__).resolve().parent
R=D.parents[3]
W=R/'renders/tagning'
W.mkdir(exist_ok=True,parents=True)
base=D.parent.parent/'v6/atelje/balans/Toalettkon-Sejdeln'
def read(p):
 if p.suffix=='.wav':
  with wave.open(str(p)) as f:
   if f.getframerate()==44100 and f.getsampwidth()==2:
    return np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('f').reshape(-1,f.getnchannels()).mean(axis=1)/32768
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ar','44100','-ac','1','-f','f32le','-']),'f')
audio=read(base.with_suffix('.mp4'))
room=read(R/'scenes/film/korridor.wav')
rate=44100
def n(frame):return round(frame*rate/24)
def rms(x):return float((x**2).mean()**.5)
print('Ambience',rms(room),'film',rms(audio))
def fade(x,k=255):
 x=x.copy()
 w=np.linspace(0,1,min(len(x)//2,k))
 x[:len(w)]*=w;x[-len(w):]*=w[::-1]
 return x
def fit(x,size):
 return np.pad(x[:size],(0,max(0,size-len(x))))
old=[]
for b in base.with_suffix('.srt').read_text().strip().split('\n\n'):
 _,stamp,*k=b.splitlines()
 a,z=[round((int(m)*60+int(s)+int(ms)/1000)*24)for m,s,ms in re.findall(r'00:(\d+):(\d+),(\d+)',stamp)]
 old.append((a,z,' '.join(k)))
takes={}
for role in ('Emma1','Ingrid'):
 for row in json.loads((D.parent/(role+'-klipp.json')).read_text()):
  takes[int(row['fil'][9:11])]=row
rows=[];subs=[];mix=[];marks={}
def mark(name):
 marks[name]=len(rows)
 print(name,len(rows))
def keep(a,z,original=True):
 j=len(rows)
 if original:
  for x,y,t in old:
   if min(z,y)-max(x,a)>3:subs.append((j+max(x,a)-a,j+min(y,z)-a,t))
 rows.extend([[i] for i in range(a,z)])
 mix.append(fade(fit(audio[n(a):n(z)],n(len(rows))-n(j))))
def lip(x,t):
 env=np.array([rms(x[n(i):n(i+1)]) for i in range(round(len(x)*24/rate))])
 vowels=re.findall('[aeiouyåäö]',t.lower()) or 'a'
 top=max(.03,np.percentile(env,92))
 peaks=[i for i in range(1,len(env)-1) if env[i]>=env[i-1] and env[i]>env[i+1] and env[i]>.014]
 shapes=[]
 for i,h in enumerate(env):
  if h<.006 or not peaks:shapes.append([0,6,0,0]);continue
  j=min(range(len(peaks)),key=lambda j:abs(peaks[j]-i))
  v=vowels[min(len(vowels)-1,int((j+.5)*len(vowels)/len(peaks)))]
  tall,w,teeth,tongue=(5.4,4.9,0,0) if v in 'oyuåö' else (4.65,8.9,.6,0) if v in 'ei' else (6.2,7.3,.19,.44)
  shapes.append([round(tall*min(1,(h/top)**.7),2),w,teeth,tongue])
 return shapes
def speak(id,frames,x,text,who,extra=None):
 j=len(rows);count=len(frames)
 size=n(j+count)-n(j);x=fade(fit(x,size),330)
 # Lås Ingrids talnivå vid byte av kväljningen i replik 20.
 x*=.97868668 if id==20 else min(3,.096/max(.01,rms(x)),.86/max(.01,np.abs(x).max()))
 mouth=lip(x,text)
 for i,f in enumerate(frames):
  rows.append([int(f),{'id':id,'who':who,'mouth':mouth[i],'t':round(i/(count-1),3)}])
 start=n(j)%len(room)
 sound=np.tile(room,2)[start:start+size]*1.18
 sound+=x
 for ms,g in [(29,.052),(51,.044),(85,.026),(131,.017)]:
  k=round(ms*44.1)
  sound[k:]+=g*x[:-k]
 if extra is not None:sound+=fit(extra,size)
 mix.append(fade(sound))
def line(id,a,b,skip=0,text=None):
 info=takes[id]
 x=read(D.parent/info['fil'])[n(skip):]
 if id==42:x[:n(6)]=0
 count=round(len(x)*24/rate)
 if type(a)==list:
  frames=np.interp(np.linspace(0,1,count),[u for u,f in a],[f for u,f in a]).round().astype(int)
 else:frames=np.linspace(a,b-1,count).round().astype(int)
 t=text or info['manus']
 who=info['fil'][12]
 j=len(rows)
 speak(id,frames,x,t,who)
 pieces={
  8:['Majas kille.', 'När jag skrev på eventet att dom hade bokat fyra indieband', 'och inte en enda tjej, då skrev han ”Tråkigt att du känner så”.','Och så lajkar du det.'],
  13:['Till och med den där jättelånga','om att du saknade en intersektionell analys.'],
  15:['Och den var från dig, min bästa kompis.','Är inte det lite weird?'],
  17:['Nej, gud. Det är ju helt sjukt om jag ska sitta här', 'och bestämma vad du får gilla på Facebook och inte.'],
  19:['Oh my god, hörde du när han sa att han röstade på Folkpartiet','för att han ”gillar satsningen på skolan”?'],
  21:['Och med det skägget också.', 'Alltså, man får inte vara folkpartist och ha sånt skägg.', 'Det är typ CA för vänstern.'],
  22:['Och Maja som röstade på Fi i EU-valet.', 'Asså, hur ligger man ens med varandra efter en sån sak?'],
  23:['Ja, dom ligger säkert jättebra med varandra.', 'Det är det som är så jävla sjukt.']}
 bits=pieces.get(id,[t])
 total=sum(map(len,bits));s=0
 for part in bits:
  start=j+round(count*s/total);s+=len(part)
  subs.append((start,j+round(count*s/total),part))
mark('Start')
keep(0,179)
line(1,179,217,7)
line(2,217,326)
keep(326,413)
line(4,413,462)
line(5,462,503,text='Ja, just det.')
keep(503,676)
mark('Folkpartiet')
line(6,676,799)
line(7,799,825)
line(8,825,1061)
line(9,1061,1127,5)
line(10,1127,1224)
line(11,1261,1308)
line(12,1224,1261)
line(13,1308,1408)
line(14,1408,1481)
line(15,1481,1596)
line(16,1596,1648,text='Ja, men jag kan ta bort den.')
line(17,[(0,1648),(.76,1767),(1,1648)],None)
line(18,1648,1697)
line(19,1697,1800)
mark('Socialliberal')
fx=read(D.parent/'socialliberal/Klojning.wav')
x=fit(read(D.parent/'repliker/20-Ingrid.wav'),n(101))
x[n(74):n(74)+len(fx)]+=fx
speak(20,list(np.linspace(1800,1859,67).round())+list(range(1860,1872))+[1871,1872,1872,1873,1873,1874]+list(range(1874,1890)),x,'Han sa socialliberal också.','I')
subs.append((len(rows)-101,len(rows)-34,'Han sa socialliberal också.'))
line(21,1890,2079)
line(22,2079,2194,text='Och Maja som röstade på Fi i EU-valet. Asså, hur ligger man ens med varandra efter en sån sak?')
line(23,2194,2305)
mark('Dörren')
keep(2305,2750)
line(28,2762,2800)
line(29,2676,2747)
line(30,2800,2848)
mark('Sista bankningen')
# En sista, tätare bild. Längre uppladdning inför första slaget, följt av tystnad.
frames=np.interp(np.arange(48),[0,12,22,32,47],[2595,2610,2619,2630,2669]).round().astype(int)
fx=np.zeros(n(48),dtype='f')
for f,hit in [(2610,12),(2619,22)]:
 sound=fade(audio[n(f-1):n(f+3)],330)
 at=n(hit-1)
 fx[at:at+len(sound)]+=sound*1.05
 fx[at+2880:at+2880+len(sound)]+=sound*.12
speak(301,frames,np.zeros(n(48),dtype='f'),'','I',fx)
keep(2750,3090)
line(34,3090,3209)
keep(3209,3249)
keep(3249,3397)
line(38,3250,3313)
keep(3397,3489,False)
subs.extend([(len(rows)-92,len(rows)-50,'Ja, det är helt låst.'),(len(rows)-50,len(rows)-5,'Har du en hårnål?')])
line(41,3489,3614)
line(42,3250,3313,10)
mark('Kortet')
keep(3614,4107)
mark('Beslut')
# När kortet böjs, kort tystnad. Sedan Ingrids beslut, två steg och vaktens avbrott.
speak(470,range(4123,4147),np.zeros(n(24),dtype='f'),'','I')
mark('På tre')
j=len(rows)
cmd=read(next((D/'ljud').glob('music-30s-*.wav')))[:n(136)]
key=[(0,4147),(17,4159),(49,4174),(63,4184),(91,4211),(106,4216),(117,4224),(126,4234),(136,4247)]
frames=np.interp(np.arange(136),*zip(*key)).round().astype(int)
steps=np.zeros_like(cmd)
for a,b,c in [(4184,4214,63),(4214,4246,104)]:
 steps[n(c):n(c)+n(b)-n(a)]=fade(audio[n(a):n(b)],600)*.91
speak(471,frames,cmd,'Okej. Vi sparkar in den. På tre. Ett. Två.','I',steps)
subs.extend([(j+3,j+50,'Okej. Vi sparkar in den.'),(j+50,j+77,'På tre.'),(j+89,j+113,'Ett…'),(j+121,j+136,'Två…')])
mark('Vakten')
keep(4247,5217)
keep(5217,5236,False)
subs.append((len(rows)-19,len(rows)+7,'Jackorna också.'))
rows.extend([[-1]]*20)
end=fit(room[:n(20)],n(len(rows))-n(len(rows)-20))
mix.append(end*np.linspace(1,0,len(end)))
def export():
 (W/'tider.json').write_text(json.dumps(rows[:3212]+rows[3260:],ensure_ascii=False))
 (W/'hela.json').write_text(json.dumps(rows,ensure_ascii=False))
 (W/'insats.json').write_text(json.dumps(rows[3212:3260],ensure_ascii=False))
 (W/'marks.json').write_text(json.dumps(marks,ensure_ascii=False))
 x=np.concatenate(mix)
 assert len(x)==n(len(rows))
 with wave.open(str(W/'mix.wav'),'wb') as f:
  f.setparams((1,2,rate,len(x),'NONE',''))
  f.writeframes((np.clip(x,-.997,.997)*32767).astype('<i2').tobytes())
 def time(i):
  s,ms=divmod(round(i*1000/24),1000)
  return '00:%02d:%02d,%03d'%(s//60,s%60,ms)
 with (D/'Toalettkon-04.srt').open('w') as f:
  for i,(a,b,t) in enumerate(subs):
   assert a<b and (i==0 or a>=subs[i-1][1])
   z=t
   if len(t)>39:
    choices=[i for i,c in enumerate(t) if c==' ']
    k=min(choices,key=lambda i:abs(len(t)/2-i)-(4 if t[i-1] in '.,?!' else 0))
    z=t[:k]+'\n'+t[k+1:]
   f.write(f'{i+1}\n{time(a)} --> {time(b)}\n{z}\n\n')
 print('Totalt',len(rows),'rutor',len(rows)/24,'sekunder')
if __name__=='__main__':export()
