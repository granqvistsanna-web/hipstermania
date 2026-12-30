"""Klipp V11 mot Duos bildrutor. Samtliga röster behåller originaltempo."""
import json,re,math,subprocess as sp
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,find_peaks
D=Path(__file__).resolve().parent
R=D.parents[2]
W=R/'renders/v11'
W.mkdir(exist_ok=True,parents=True)
base=D.parent/'v10/helfilm'
sr=44100
def n(frame):return round(frame*sr/24)
def read(f):return json.loads(f.read_text())
from functools import lru_cache
@lru_cache(maxsize=10)
def sound(p,ch=1):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-ar','44100','-ac',str(ch),'-f','f32le','-']),'<f4').copy().reshape(-1,ch)
def fade(x,k):
 x=x.copy()
 w=np.sin(np.linspace(0,np.pi/2,min(k,len(x)//2)))[:,None]**2
 x[:len(w)]*=w;x[-len(w):]*=w[::-1]
 return x
def addlevel(x,db):return x*(10**(db/20)/max(x.std(),.00001))
def tc(f):
 s,ms=divmod(round(f*1000/24),1000)
 return f'00:{s//60:02}:{s%60:02},{ms:03}'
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
lines={e['fil'].split('/')[1].split('-')[0]:e for role in ['Emma','Ingrid','Kalle'] for e in read(D/(role+'-klipp.json'))}
assert len(lines)==66
duo=sound(R/'renders/duo10/mix.wav',2)
old=read(R/'renders/helfilm10/tajt/text.json')
frames=[];subs=[];audio=[];edit=[]
def keep(a,b):
 y=len(frames)
 for i in range(a,b):frames.append([i,None,None])
 for i,j,text in old:
  if a<=i<b:
   assert j<=b,(a,b,text)
   subs.append([y+i-a,y+j-a,text])
 audio.append((y,fade(duo[n(a):n(b)],360),'duo'))
 edit.append([y,len(frames),'Duo',a,b])
def take(id,a,b,text=None,extra=0,quiet=0):
 id=str(id).zfill(2);line=lines[id]
 role=line['rost'][0]
 x=wavfile.read(D/line['fil'])[1].astype('f')/32768
 level=np.std(x[abs(x)>.008])
 x*=min((.107 if role=='E' else .112)*10**(-quiet/20)/max(level,.001),.74/abs(x).max())
 y=len(frames);count=math.ceil(len(x)*24/sr);total=count+extra
 x=np.pad(x,(0,n(total)-len(x)))
 words=text if text is not None else line.get('omtag',line['manus'])
 parts=words.split('|')
 split=[0]+[round(count*sum(map(len,parts[:i]))/sum(map(len,parts))) for i in range(1,len(parts))]+[count]
 for i,j,txt in zip(split,split[1:],parts):
  if txt:subs.append([y+i,y+j,txt])
 for g,m in zip(np.linspace(a,b-1,total),lips(x,words,total)):
  if id=='41' and len(frames)-y<8:m=[0,6,0,0]
  frames.append([int(round(g)),role,m])
 audio.append((y,x[:,None],role));edit.append([y,len(frames),id,a,b])
keep(0,179)
take(1,179,233,'Vi kan väl köpa ölen i baren?')
take(2,233,329)
take(3,329,414)
take(4,414,453)
take(5,453,477,extra=5)
keep(477,614)
take(6,614,712,'Hallå, var du tvungen att gilla|hans svar på min kommentar?')
take(7,712,736)
take(8,736,953,'Majas kille. Jag skrev ju på eventet|att dom hade bokat fyra indieband|och inte en enda tjej.|Och då svarar han ”Tråkigt att du känner så”.')
take(9,953,991)
take(10,991,1077,'Jaha, men det var mer en sån ironisk lajk.')
take(11,1077,1120,'Ja, men hur ska folk veta det?')
take(12,1120,1162)
take(13,1162,1179)
take(14,1179,1288,'Till och med den där jättelånga|om att du saknade en intersektionell analys.')
take(15,1288,1367)
take(16,1367,1477,'Och den var från dig, min bästa kompis.|Är inte det lite weird?')
take(17,1477,1524,'Ja, jag kan ta bort den.')
take(18,1524,1673,'Nej, men gud, jag ska inte stå här|och bestämma vad du får gilla på Facebook.')
take(19,1673,1705,extra=6)
take(20,1705,1761)
keep(1761,1792)
take(21,1792,1864)
take(22,1864,1923,extra=3)
take('22a',1923,1951,'',extra=8)
take(23,1951,2084,'Aha… Och Maja som röstade på Fi i EU-valet.')
take(24,2084,2188,'Alltså, hur fan får man upp den|när en kille precis har sagt ”jag är socialliberal”?')
take(25,2188,2269,'Jag tror att dom har jättebra sex.|Har du sett hur dom hånglar?')
keep(2269,2302)
take(26,2302,2351)
take(27,2456,2480,'Nämen blä.')
take(28,2351,2405,'Alltså, som en krydda typ.')
take(29,2456,2480,'Usch, sluta.',extra=4)
take(30,2480,2526,'Du, har den varit låst hela tiden?')
keep(2526,2554)
take(31,2554,2611)
keep(2611,2626)
take(32,2574,2626)
take(33,2626,2693,'Alltså, hur lång tid tar det att dra en lina?')
take(34,2693,2810,'Hallå?! Vissa av oss känner faktiskt|basisten i bandet som ska spela nu.')
take(35,2810,2851)
take(36,2851,2898,'Han har sovit hos mig typ tre gånger.')
take(37,2898,2938)
keep(2938,2976)
take(38,2976,3066,quiet=2)
keep(3066,3072)
take(39,3072,3103,'Oh shit.',quiet=2)
# Pausen i Duo innehåller en ansats från gamla tagningen. Behåll blicken.
frames.extend([[i,'E',[0,6,0,0]] for i in range(3103,3120)])
audio.append((len(frames)-17,np.zeros((n(17),1),'f'),'room'))
edit.append([len(frames)-17,len(frames),'room',3103,3120])
take(40,3120,3296,'Tänk om det är en överdos?|Eller en panikattack?|Var det inte väldigt mycket ångest|i luften under förbandet?',quiet=1)
take(41,3773,3812,quiet=1)
take(42,3296,3327,extra=5,quiet=2)
take(43,3327,3372)
take(44,3372,3478,'Eh… Jag har en halv påse mandlar|och Försvarets läppbalsam.')
take(45,3478,3557)
keep(3557,3624)
take(47,3624,3723,'Genialt. Emma, håll min öl.|Och lyssna efter andetag.')
keep(3723,3773)
take(48,3773,3812)
take(49,3812,3872,'Tack, men vi klarar oss galant.')
take(50,3872,3890,quiet=1)
take(51,3890,3947,quiet=2)
keep(3947,3971)
take(52,3971,4029,quiet=1)
take(53,4029,4062,extra=8)
take(54,4062,4088)
keep(4088,4247)
take(57,4247,4317,'Vi… vi trodde att nån hade kollapsat.')
keep(4317,4523)
take(60,4523,4556)
keep(4556,4618)
take(62,4618,4649)
keep(4649,4693)
take(64,4693,4718,extra=3)
take(65,4718,4744,extra=4)
keep(4744,4800)
take(67,4800,4849)
keep(4849,4873)
take(69,4873,4958,'Alltså, det hade faktiskt kunnat|ligga en död människa där inne.')
keep(4958,4994)
take(71,4994,5074)
keep(5074,5161)
take(73,5161,5200)
keep(5200,5212)
take(74,5212,5255,'Jag går hellre hem än att gå till Sejdeln.')
keep(5255,5284)
take(75,5284,5328)
keep(5328,5342)
take(76,5342,5356,quiet=4)
keep(5356,5377)
assert sorted(lines)==sorted(q[2] for q in edit if q[2] not in ('Duo','room'))
# Släpp skylten i bildklippet, före ändringen av kamerans texthöjd.
for sub in subs:
 if sub[0]==2924:sub[1]=3003
 if sub[0]==3101:sub[1]=3128
 if sub[2]=="Okej. Vi sparkar in den. På tre.":sub[1]-=6
 if sub[2]=='Den är ur funktion.':sub[0]+=1
assert all(x[1]<=y[0] for x,y in zip(subs,subs[1:]))
N=n(len(frames))
mix=np.zeros((N,2),'f')
room=addlevel(sound(R/'scenes/film/korridor.wav')[:,0],-40)
music=sound(next((D.parent/'v9/regi').glob('music-*.wav')))[:,0]
bass=addlevel(sosfilt(butter(3,[38,195],fs=sr,btype='bandpass',output='sos'),music),-35)
t=np.linspace(0,np.pi/2,sr)
bass[:sr]=bass[:sr]*np.sin(t)+bass[-sr:]*np.cos(t)
pub=sound(base/'tajt/roster/Sejdeln-miljo.flac',2)
# Crossfades in the room bed. Keep the original foley during the camera inserts.
for (start,x,role),(_,end,id,a,b) in zip(audio,edit):
 lo,hi=n(start),n(end);size=hi-lo
 if role=='duo':
  mix[lo:lo+min(size,len(x))]+=x[:size]
  continue
 if a>=5120:
  origin=n(a-5120+(13 if a>=5284 else 0))
  bed=pub[origin:origin+size]
  bed=np.pad(bed,((0,size-len(bed)),(0,0)))
 else:
  j=np.arange(lo,hi)
  bed=np.stack([room[(j+sr*d)%len(room)] for d in (0,11)],axis=1)
  bed+=bass[j%(len(bass)-sr),None]*(.25 if 2976<=a<3372 or 3971<=a<4088 else .8)
 mix[lo:hi]+=fade(bed,580)
 for ch in [0,1]:
  for ms,g in [(0,1),(24+ch*6,.071),(52-6*ch,.046),(111,.021)]:
   i=lo+round(ms*sr/1000);mix[i:i+len(x),ch]+=g*x[:,0]
def cue(file,sec,frame,db,speed=1):
 src=sound(file)[:,0]
 start,end,_,a,b=next(q for q in edit if q[3]<=frame<q[4])
 point=n(start+(frame-a)*(end-start)/(b-a))
 t=np.arange(-n(2),n(7))
 x=fade(np.interp(sec*sr+speed*t,np.arange(len(src)),src)[:,None],750)
 mix[point+t]+=x*10**(db/20)/max(abs(x).max(),1e-6)
for s,f in [(1.415,3897),(1.415,3660),(.58,3851)]:cue(base/'acting/music-5s-4b78dde1b6ba.wav',s,f,-25)
for s,f in [(1.145,4033),(.18,4039),(3.915,4045),(2.825,4051),(1.145,4067),(.18,4082)]:cue(base/'acting/music-5s-bf130d886ca9.wav',s,f,-20)
for s,f in [(3.126,252),(3.126,3669)]:cue(base/'finish/music-5s-f6faf4944077.wav',s,f,-23)
for f in (2551,2556,2698,2708,2949,2959):
 if any(a<=f<b and tag!='Duo' for _,_,tag,a,b in edit):cue(base/'finish/music-5s-06adaf4d3c14.wav',.598,f,-24)
mix=fade(mix,1450)
peak=abs(mix).max(axis=1);hot=peak>.72
mix[hot]*=((.72+.1*np.tanh((peak[hot]-.72)/.1))/peak[hot])[:,None]
assert np.isfinite(mix).all()
wavfile.write(W/'mix.wav',sr,np.rint(mix*32767).astype('<i2'))
for name,data in [('tid',frames),('text',subs),('klipp',edit)]:
 (W/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False))
(D/'Toalettkon-v11.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{txt}\n\n'for i,(a,b,txt) in enumerate(subs,1)).rstrip()+'\n')
sp.run(['ffmpeg','-v','error','-y','-i',W/'mix.wav','-b:a','256k','-metadata','title=Toalettkön och Sejdeln • V11',D/'Toalettkon-v11.mp3'],check=True)
print(len(frames),tc(len(frames)),len(subs))
