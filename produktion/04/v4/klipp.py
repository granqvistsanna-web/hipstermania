"""24 fps. Utgå från rösternas hörbara början och slut för att placera svaren."""
from pathlib import Path
import numpy as np, wave,json,os,re,math
os.chdir(Path(__file__).parent)
R=44100
fps=24
cues=json.loads(Path('repliker.json').read_text())
subs=[];audio=[];events=[];voices=[]
def read(path):
 with wave.open(str(path)) as f:
  x=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('float32')/32768
  x=x.reshape(-1,f.getnchannels()).mean(axis=1)
  if f.getframerate()!=R:x=np.interp(np.arange(0,len(x),f.getframerate()/R),np.arange(len(x)),x)
  return x
# Extra frames after the final voiced consonant, including room for acting.
gaps=[0,
 5,7,10,60, # 4A
 4,3,2,2,4,5,41,3,24,1,1,0,6,26,4,11,65,2,11,
 6,10,21,12,4,9,1,3,19,4,53,4,5,4,21,14,7,13,83,
 28,15,62,38,2,7,15,12,14,1,5,12,3,20,39,36,26,114,14,22,6,4,61,5,78,
 19,5,20,16,56,22,1,1,1,1,25,38]
assert len(gaps)==80
frame=86
for cue in cues:
 n=cue['n']
 source=Path(cue['reuse']) if cue['reuse'] else Path('roster/%02d'%n)
 x=read(source.with_suffix('.wav'))
 info=json.loads(source.with_suffix('.json').read_text())
 raw=''.join(info['characters'])
 offset=len(raw)-len(re.sub(r'^\[[^]]+\] *','',raw))
 # Preserve onset breath and the last fricative. Trim extended studio silence.
 z=np.flatnonzero(abs(x)>max(.004,.012*max(abs(x))))
 start=max(0,z[0]-round(.052*R)) if n>2 else 0
 end=min(len(x),z[-1]+round(.089*R)) if n>2 else len(x)
 x=x[start:end].copy()
 fade=np.linspace(0,1,135)
 x[:135]*=fade;x[-135:]*=fade[::-1]
 rms=np.mean(x*x)**.5
 vol=.105
 if n in [12,25,26,27,30,32,33,38,41,42,46,47,49,50,51,55,58,64,66,73]:vol=.078
 if n==59:vol=.133
 if n in [75,77,79]:vol=.094
 x*=min(.85/max(abs(x)),vol/rms)
 count=math.ceil(len(x)*fps/R)
 if n==3:frame=178
 audio.append((frame/fps,x))
 env=[]
 for j in range(count):
  part=x[round(j*R/fps):round((j+1)*R/fps)]
  env.append(round(min(1,(np.mean(part**2)**.5)/vol*.76),2))
 who={'Basker':'B','Keps':'K','Kille 1':'G'}.get(cue['role'],cue['role'][0])
 chars=[[round((tm-start/R)*fps),char.lower()] for char,tm in zip(info['characters'][offset:],info['character_start_times_seconds'][offset:])]
 voices.append(dict(i=n,who=who,f=frame,end=frame+count,chars=chars,env=env))
 text=cue['text']
 markers={7:['När jag skrev','fyra indieband'],10:['Även det','en intersektionell'],11:['Han hade'],19:['Jag hann','i en halvtimme'],22:['Hur ligger'],23:['Det är det'],24:['Hon hade'],35:['på måndag','och väntade'],39:['Och så frågade'],54:['Var inte'],63:['Låset'],65:['Sen dess'],72:['Du får']}.get(n,[])
 cuts=[0]+[text.index(w) for w in markers]+[len(text)]
 times=[frame]+[frame+round((info['character_start_times_seconds'][raw.index(w,offset)]-start/R)*fps) for w in markers]+[frame+count]
 for a,b,u,v in zip(cuts,cuts[1:],times,times[1:]):
  assert v>u
  subs.append([u,v,text[a:b].strip()])
 frame+=count+gaps[n]

def A(i):return voices[i-1]['f']
def B(i):return voices[i-1]['end']
total=frame
mix=np.zeros(round(total*R/fps),dtype='float32')
def add(t,x):
 k=round(t*R);mix[k:k+len(x)]+=x
rng=np.random.default_rng(411)
hall=read('../../../scenes/film/korridor.wav')
hall=hall*(.012/np.mean(hall**2)**.5)
for at in range(0,len(mix),len(hall)-2*R):
 segment=hall[:len(mix)-at].copy()
 if at:segment[:min(len(segment),R*2)]*=np.linspace(0,1,min(len(segment),2*R))
 if at+len(segment)<len(mix):segment[-2*R:]*=np.linspace(1,0,2*R)
 mix[at:at+len(segment)]+=segment
def breath(f,d=.25,vol=.019,bw=7):
 u=np.arange(round(R*d))/R
 y=np.convolve(rng.normal(0,1,len(u)),np.ones(bw)/bw**.5,'same')*np.sin(np.pi*u/d)**1.7*vol
 add(f/24,y)
def click(f,hz=170,vol=.08,d=.23):
 u=np.arange(round(R*d))/R
 add(f/24,vol*(np.cos(2*np.pi*hz*u)+.35*np.cos(2*np.pi*hz*2.7*u))*np.exp(-u*30))
def hush(lo,hi,amount):
 s=mix[round(lo*R/24):round(hi*R/24)]
 s*=1-amount*np.minimum(1,np.minimum(np.arange(len(s)),np.arange(len(s))[::-1])/(R*.31))
for n in [11,21,26,27,32,38,41,42,46,47,50,51,55,57,58,73,79]:
 hush(A(n)-4,B(n)+min(12,gaps[n]),.43)
hush(B(57)-8,B(58)+27,.72)
hush(B(67)+8,A(68)+6,.48)
for f in [71,98,B(13)+2,B(18),B(21)+31,B(21)+43,B(23),A(27)-12,A(29)+10,A(32)+3,B(38)+6,B(65)+9,B(65)+23,B(67)+34]:
 breath(f,.32,.010,16)
for f in [A(52)-8,B(58)+15,B(58)+20]:
 click(f,650,.072);click(f+2,137,.12);breath(f,.28,.014,20)
click(B(34)+1,86,.18,.35);click(B(34)+2,214,.08);breath(B(34),.28,.031,27)
for f in [B(34)+8,B(34)+17,B(59),B(59)+6,B(59)+11,A(63)-16,A(63)-8,B(67)+6,B(67)+17,B(67)+54,B(73)+4]:
 breath(f,.145,.012,37);click(f+1,88,.045)
for f in [B(60)+19,B(72)+34,B(67)+42]:
 click(f,1764,.027);click(f+.5,1214,.024)
for f in [A(61)-7,B(61)+3,B(62)+3,B(65)+9,B(65)+31]:
 breath(f,.115,.016,3);click(f+1.6,336,.05)
breath(B(44),.57,.013,9)
breath(B(45)+2,1.72,.026,31);breath(B(45)+1,.42,.019,9);click(B(45)+1,212,.061)
breath(B(21)+1,.18,.041,3);breath(B(21)+5,.14,.026,6)
for i in range(9):click(B(21)+2+i*.64,880+rng.random()*600,.02,.06)
for f in [B(11)+20,B(42)+29,B(42)+46]:
 click(f,103,.017);breath(f,.13,.006,44)
for t,x in audio:
 add(t,x)
 for delay,gain in [(.031,.055),(.055,.032),(.077,.021),(.111,.012)]:add(t+delay,x*gain)
add((A(5)-44)/24,read('../storyboard/burkar.wav')*1.35)
for f in [A(44)-11,A(44)-6,B(45)+19,B(45)+26]:
 strong=f>B(45)
 events.append((f/24,strong))
 u=np.arange(round(R*.26))/R
 y=(.134 if strong else .066)*(np.sin(2*np.pi*u*(154 if strong else 236))+np.sin(2*np.pi*385*u)*.55+rng.normal(0,.66,len(u))*np.exp(-u*125))*np.exp(-u*29)
 add(f/24,y);add(f/24+.041,.15*y)
mix[-R//3:]*=np.linspace(1,0,R//3)
mix[:R//7]*=np.linspace(0,1,R//7)
print('frames',frame,'seconds',frame/24,'peak',max(abs(mix)),'subs',len(subs))
with wave.open('mix.wav','wb') as f:
 f.setparams((1,2,R,0,'NONE','NONE'));f.writeframes((np.clip(mix,-.97,.97)*32767).astype('<i2').tobytes())
def tc(n):
 ms=round(n*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
Path('Toalettkon.srt').write_text(''.join(f'{j+1}\n{tc(a)} --> {tc(b)}\n{txt}\n\n' for j,(a,b,txt) in enumerate(subs)))
Path('tider.json').write_text(json.dumps(dict(total=total,subs=subs,voices=voices,events=events),ensure_ascii=False,default=float))

