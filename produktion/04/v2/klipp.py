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
gaps=[0,5,6,9,65, 1,4,0,6,27,3,11,65,2,13,9,20,13,5,8,2,3,21,5,53,4,8,53,
  28,15,47,37,8,14,2,4,18,16,33,35,27,107,13,21,5,4,50,5,58,
  18,7,17,13,41,20,1,1,1,0,23,37]
assert len(gaps)==61
frame=86
for cue in cues:
 n=cue['n']
 source=Path('../storyboard/roster/'+cue['reuse']) if cue['reuse'] else Path('roster/%02d'%n)
 x=read(source.with_suffix('.wav'))
 info=json.loads(source.with_suffix('.json').read_text())
 raw=''.join(info['characters'])
 offset=len(raw)-len(re.sub(r'^\[[^]]+\] *','',raw))
 # Preserve onset breath and the last fricative. Trim extended studio silence.
 z=np.flatnonzero(abs(x)>max(.004,.012*max(abs(x))))
 start=max(0,z[0]-round(.052*R)) if n>4 else 0
 end=min(len(x),z[-1]+round(.089*R)) if n>4 else len(x)
 x=x[start:end].copy()
 fade=np.linspace(0,1,135)
 x[:135]*=fade;x[-135:]*=fade[::-1]
 rms=np.mean(x*x)**.5
 vol=.105
 if n in [16,17,20,22,23,27,31,32,33,37,39,45,47,54]:vol=.078
 if n==40:vol=.133
 if n in [56,58,60]:vol=.094
 x*=min(.85/max(abs(x)),vol/rms)
 count=math.ceil(len(x)*fps/R)
 if n<=4:frame=[0,86,122,178,248][n]
 audio.append((frame/fps,x))
 env=[]
 for j in range(count):
  part=x[round(j*R/fps):round((j+1)*R/fps)]
  env.append(round(min(1,(np.mean(part**2)**.5)/vol*.76),2))
 who={'Basker':'B','Keps':'K','Kille 1':'G'}.get(cue['role'],cue['role'][0])
 chars=[[round((tm-start/R)*fps),char.lower()] for char,tm in zip(info['characters'][offset:],info['character_start_times_seconds'][offset:])]
 voices.append(dict(i=n,who=who,f=frame,end=frame+count,chars=chars,env=env))
 text=cue['text']
 markers={5:['varför'],10:['Jag satt','i en halvtimme'],13:['Hur ligger'],14:['Det är det'],15:['Hon hade','Och så klev'],25:['och säga'],35:['Du som'],36:['Var inte'],44:['Det är låset'],53:['Du får']}.get(n,[])
 cuts=[0]+[text.index(w) for w in markers]+[len(text)]
 times=[frame]+[frame+round((info['character_start_times_seconds'][raw.index(w,offset)]-start/R)*fps) for w in markers]+[frame+count]
 for a,b,u,v in zip(cuts,cuts[1:],times,times[1:]):
  assert v>u
  subs.append([u,v,text[a:b].strip()])
 frame+=count+gaps[n]
 if n==4:frame=381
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
for n in [17,22,27,31,32,33,37,38,39,54,60]:
 lo=A(n)-10;hi=B(n)+6
 s=mix[round(lo*R/24):round(hi*R/24)]
 s*=1-.62*np.minimum(1,np.minimum(np.arange(len(s)),np.arange(len(s))[::-1])/(R*.37))
for f in [71,98,B(12)+31,B(12)+43,B(14),A(17)-12,A(19)+10,A(22)+3,B(46)+3,B(46)+12]:
 breath(f,.32,.012,16)
for f in [B(24)+1,A(34)-8,B(39)+15,B(39)+20]:
 click(f,650,.10);click(f+2,137,.16);breath(f,.28,.018,20)
for f in [B(24)+8,B(24)+17,B(40),B(40)+6,B(40)+11,A(44)-16,A(44)-8,B(48)+10,B(48)+19,B(54)+4]:
 breath(f,.16,.022,27);click(f+1,88,.049)
for f in [B(41)+19,B(53)+19]:
 click(f,2034,.046);click(f+.5,1214,.04)
for f in [A(42)-7,B(42)+3,B(43)+3,B(46)+1,B(46)+29]:
 breath(f,.115,.016,3);click(f+1.6,336,.05)
breath(B(29),.57,.013,9)
breath(B(30)+2,1.72,.026,31);breath(B(30)+1,.42,.019,9);click(B(30)+1,212,.061)
breath(B(12)+1,.18,.047,3);breath(B(12)+5,.14,.026,6)
for i in range(9):click(B(12)+2+i*.64,880+rng.random()*600,.02,.06)
for t,x in audio:
 add(t,x)
 for delay,gain in [(.031,.07),(.055,.042),(.077,.025),(.111,.016)]:add(t+delay,x*gain)
add(337/24,read('../storyboard/burkar.wav')*1.35)
for f in [A(29)-11,A(29)-6]:
 events.append((f/24,False))
 u=np.arange(round(R*.26))/R
 y=.079*(np.sin(2*np.pi*u*236)+np.sin(2*np.pi*385*u)*.55+rng.normal(0,.66,len(u))*np.exp(-u*125))*np.exp(-u*29)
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

