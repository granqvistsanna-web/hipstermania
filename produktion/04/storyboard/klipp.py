"""Bygg ljud och klipplista från replikerna. Inga externa anrop."""
from pathlib import Path
import numpy as np, wave,json,os,re,math
os.chdir(Path(__file__).parent)
R=44100
fps=24
cues=json.loads(Path('repliker.json').read_text())
clips=[];subs=[];audio=[];events=[];voices=[]
frame=0
def read(path):
 with wave.open(str(path)) as f:
  x=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('float32')/32768
  x=x.reshape(-1,f.getnchannels()).mean(axis=1)
  if f.getframerate()!=R:x=np.interp(np.arange(0,len(x),f.getframerate()/R),np.arange(len(x)),x)
  return x
def wait(t):
 global frame
 frame+=round(t*fps)
def shot(n):
 clips.append(dict(n=n,f=frame))
def knock(t=0,strong=False):
 events.append((frame/fps+t,strong))
def line(i,gap=.2,rest=0):
 global frame
 q=cues[str(i)]
 txt=q['text']
 start=frame
 file='roster/'+('86b' if i==86 else str(i))
 x=read(file+'.wav')
 fade=np.linspace(0,1,132)
 x[:132]*=fade;x[-132:]*=fade[::-1]
 rms=np.mean(x*x)**.5
 g=min(.84/max(abs(x)),(.084 if i==56 else .118)/rms)
 audio.append((start/fps,x*g))
 frame+=math.ceil(len(x)*fps/R)
 align=json.loads(Path(file+'.json').read_text())
 raw=''.join(align['characters'])
 offset=len(raw)-len(re.sub(r'^\[[^]]+\] *','',raw))
 parts={16:['Men när','för att han'],21:['det är falsk','Jag kände'],23:['Hur ligger'],28:['Med bil.','Han bara'],50:['Och dessutom','Gå in'],54:['Hallå','Vissa'],58:['Det var ju','under förbandet'],69:['Och ingen'],84:['Herregud'],80:['Funkar det?'],86:['Låset','Den är ur']}.get(i,[])
 cuts=[0]+[txt.index(w) for w in parts]+[len(txt)]
 times=[start]+[start+round(align['character_start_times_seconds'][raw.index(w,offset)]*fps) for w in parts]+[frame]
 for a,b,u,v in zip(cuts,cuts[1:],times,times[1:]):
  subs.append([u,v,txt[a:b].strip()])
 chars=[]
 for char,tm in zip(align['characters'][offset:],align['character_start_times_seconds'][offset:]):
  chars.append([round(tm*fps),char.lower()])
 env=[]
 for n in range(frame-start):
  chunk=x[round(n*R/fps):round((n+1)*R/fps)]
  env.append(round(min(1,(np.mean(chunk**2)**.5)/max(.001,rms)*.77),2))
 voices.append(dict(i=i,who={64:'B',80:'K',83:'G'}.get(i,q['role'][0]),f=start,end=frame,chars=chars,env=env))
 wait(gap)
# Dramaturgy on frame boundaries; the 4B insert plays at its native frame rate.
shot(1);wait(1.58);shot(2);wait(1.33);shot(3);wait(.67);line(5);shot(4);line(7,.32);shot(3);line(9,.4)
shot(5);line(11,.7);shot(6);pop=frame/fps;wait(1.84)
shot(7);line(16,.05);shot(8);line(18,.44);shot(9);line(21,.12)
shot(10);line(23,.12);shot(7);line(25,.65);shot(11);line(28,.15)
shot(12);insert=frame;audio.append((frame/fps,read('../../../scenes/4b/ljud/dialog.wav')*.82))
for a,b,i in [(10,58,30),(70,128,32),(139,157,34)]:subs.append([frame+a,frame+b,cues[str(i)]['text']])
frame+=67;shot(13);frame+=64;shot(12);frame+=37
shot(13);line(36,.4);shot(14);line(38,.32);shot(15);wait(2.1)
shot(16);wait(.45);line(43,.18);shot(17);wait(.69);shot(18);knock();knock(.18);wait(.42);line(45,.54)
shot(19);line(48,.17);shot(20);knock();knock(.14);wait(.44);line(50,.16)
knock();knock(.15);wait(.35);line(52,.4);shot(21);wait(1.58);shot(17);wait(1.08);shot(19);wait(.65)
shot(22);knock(2.65,True);knock(2.9,True);line(54,.95)
shot(23);line(56,.24);line(57,.11);line(58,.28);shot(24);line(61,.57)
shot(25);line(64);line(66,.47);shot(26);line(69,.72);line(71,.46);line(73,.24)
shot(27);wait(.44);knock(.08,True);line(76,.15);shot(28);line(78,.65)
shot(29);line(80);line(81,.25);shot(30);line(83);line(84,.04)
shot(31);wait(.7);shot(32);line(86,.96);shot(31);line(88,.12);shot(32);line(90,.35);shot(33);wait(1.7)
turn=frame;line(94,.38);shot(34);wait(.6);line(97,.19);shot(32);line(99,.78)
shot(35);line(102,.5);shot(33);line(105,.14);shot(34);line(107,.15)
shot(36);line(109,.07);shot(35);line(111,.09);shot(36);line(113,.07);shot(34);line(115,.28);shot(36);line(117,1.35)
assert len(subs)>=len(cues)
total=frame
mix=np.zeros(round(total*R/fps),dtype='float32')
def add(t,x):
 k=round(t*R);mix[k:k+len(x)]+=x

rng=np.random.default_rng(411)
# Light room tone with the two existing can openings and separate knock cues.
room=read('burkar.wav')
hall=read('../../../scenes/film/korridor.wav')
hall=hall*(.012/np.mean(hall**2)**.5)
for at in range(0,len(mix),len(hall)-2*R):
 segment=hall[:len(mix)-at].copy()
 if at:segment[:min(len(segment),R*2)]*=np.linspace(0,1,min(len(segment),2*R))
 if at+len(segment)<len(mix):segment[-2*R:]*=np.linspace(1,0,2*R)
 mix[at:at+len(segment)]+=segment
def hit(n):return next(z['f'] for z in clips if z['n']==n)/fps
def breath(t,d,vol,bw=7):
 u=np.arange(round(R*d))/R
 y=np.convolve(rng.normal(0,1,len(u)),np.ones(bw)/bw**.5,'same')*np.sin(np.pi*u/d)**1.7*vol
 add(t,y)
def click(t,hz,vol,d=.23):
 u=np.arange(round(R*d))/R
 add(t,vol*(np.cos(2*np.pi*hz*u)+.35*np.cos(2*np.pi*hz*2.7*u))*np.exp(-u*30))
for t in [hit(3),hit(27),hit(28)-.25]:
 breath(t,.42,.019);breath(t+.28,.23,.012,13)
for t in [hit(15),hit(25),hit(27)+.49]:
 click(t,650,.10);click(t+.09,137,.16);breath(t,.34,.02,20)
for t in [hit(15)+.25,hit(15)+.58,hit(31)-.6,hit(31)-.21,hit(33)+.45,hit(33)+.91]:
 breath(t,.16,.017,27);click(t+.04,88,.045)
for t in [hit(28)+2,hit(28)+2.12,hit(29)+6.25,hit(34)+.18]:
 click(t,2034,.043);click(t+.02,1214,.04)
for t in [hit(30)+v for v in [.22,.61,1.53,2.52,2.89,3.8,5.51]]:
 breath(t,.115,.016,3);click(t+.07,336,.05)
for t in [hit(19),hit(21)+2.62]:breath(t,.58,.010,9)
for t in [hit(23),hit(24),hit(31),turn/fps]:
 i=round(t*R);mix[i:i+R*2]*=np.linspace(.28,1,R*2)
for t,x in audio:add(t,x)
# Short wall reflections on speech. Leave the pauses clear.
for t,x in audio:
 for delay,gain in [(.031,.073),(.055,.042),(.077,.025),(.111,.016)]:
  add(t+delay,x*gain)
add(pop,room*1.35)
for t,strong in events:
 u=np.arange(round(R*.26))/R
 y=(.11 if strong else .065)*(np.sin(2*np.pi*u*(141 if strong else 236))+np.sin(2*np.pi*385*u)*.55+rng.normal(0,.66,len(u))*np.exp(-u*125))*np.exp(-u*29)
 add(t,y);add(t+.041,.15*y)
mix[-R//3:]*=np.linspace(1,0,R//3)
mix[:R//7]*=np.linspace(0,1,R//7)
print('frames',frame,'seconds',frame/24,'peak',max(abs(mix)),'subs',len(subs),'start insert',insert)
with wave.open('mix.wav','wb') as f:
 f.setparams((1,2,R,0,'NONE','NONE'));f.writeframes((np.clip(mix,-.97,.97)*32767).astype('<i2').tobytes())
def tc(n):
 ms=round(n*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
Path('Toalettkon.srt').write_text(''.join(f'{j+1}\n{tc(a)} --> {tc(b)}\n{txt}\n\n' for j,(a,b,txt) in enumerate(subs)))
Path('tider.json').write_text(json.dumps(dict(total=total,clips=clips,subs=subs,insert=insert,turn=turn,voices=voices,events=events),ensure_ascii=False,default=float))

Path('../../../scenes/film/cuts.js').write_text('const movie='+Path('tider.json').read_text()+';')
