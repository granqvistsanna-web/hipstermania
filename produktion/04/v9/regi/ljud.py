from plan import *
from scipy import signal
rng=np.random.default_rng(411)
def level(x,db):
 return x*(10**(db/20)/max(1e-8,np.mean(x*x)**.5))
def filt(x,low,high):
 return signal.sosfilt(signal.butter(3,[low,high],btype='bandpass',fs=sr,output='sos'),x).astype('f')
def envelope(length,pts):
 return np.interp(np.arange(length),[n(f) for f,v in pts],[v for f,v in pts]).astype('f')
def loop(x,size,over):
 y=np.zeros(size,dtype='f')
 for t in range(0,size,len(x)-over):
  a=x[:size-t].copy();k=min(len(a),over)
  if t:a[:k]*=np.sin(np.linspace(0,np.pi/2,k))
  if len(a)==len(x):a[-k:]*=np.cos(np.linspace(0,np.pi/2,k))
  y[t:t+len(a)]+=a
 return y
N=n(6147)
room=read(R/'scenes/film/korridor.wav')
src=read(W.parent/'tempo04/dialog.wav')
assert len(src)==n(6027)
bridge=level(room[sr:6*sr],-39)
for first,role,x in lines():
 y=level(fade(x,240),{'V':-21.7,'E':-22,'I':-21.5}[role])
 for ms,weight in [(0,1),(24,.09),(52,.052),(111,.024)]:
  start=n(first)+round(ms*.001*sr)
  bridge[start:start+len(y)]+=y*weight
dx=np.r_[fade(src[:n(at)],420),fade(bridge,420),fade(src[n(at):],420)]
assert len(dx)==N
# The last step is followed by a near-silent pocket. Preserve the full 'två'.
dx*=envelope(N,[(0,1),(3319,1),(3326,1),(3334,.45),(3356,.45),(3360,1),(4982,1),(4989,.2),(5003,.18),(5006,1),(5014,1),(5016,.08),(5020,.08),(5021,1),(6147,1)])
mix=np.column_stack([dx,dx])
# Continuous side reflections give the murmuring queue width without moving dialogue off centre.
space=envelope(N,[(0,0),(70,0),(108,.8),(520,.8),(561,.4),(648,.9),(2155,.8),(2190,.45),(2248,1),(3300,.8),(3322,.72),(3335,.15),(3560,.32),(3710,.25),(3936,.7),(4316,1.26),(4422,.8),(4543,.36),(4864,.38),(4928,.65),(4978,.12),(4987,0),(5022,0),(5068,.39),(5170,.79),(5664,.72),(5710,.36),(5786,.31),(5810,.75),(6102,.62),(6130,0)])
for c,start in enumerate([8,19]):
 rr=loop(np.roll(filt(room,180,4300),sr*start),N,sr)
 mix[:,c]+=level(rr,-43)*space
bass=loop(filt(read(next(D.glob('music-*.wav'))),38,195),N,round(1.05*sr))
bass=level(bass,-32.8)
bass*=envelope(N,[(0,.02),(38,.14),(67,.24),(78,1.28),(113,.9),(543,.83),(572,.48),(626,.52),(678,.89),(1510,.76),(1920,.7),(2100,.85),(2160,.7),(2197,.41),(2250,.83),(2722,1),(2880,.68),(3110,.8),(3300,.8),(3334,.09),(3450,.17),(3525,.37),(3680,.28),(3810,.1),(3872,.56),(4310,.93),(4475,.46),(4538,.22),(4625,.6),(4740,.4),(4845,.2),(4928,.6),(4964,.69),(4992,0),(5035,0),(5122,.62),(5420,.82),(5545,.72),(5655,.58),(5702,.37),(5753,.18),(5791,.26),(5810,.68),(6055,.53),(6100,.41),(6126,0)])
mix+=bass[:,None]
def add(f,x,vol,pan=0):
 # mono-compatible first wall reflections
 x=level(x,vol)
 for c in range(2):
  for dt,g in [(0,1),(23+7*c,.115),(64-11*c,.068),(105,.039)]:
   k=n(f)+round(sr*.001*dt);mix[k:k+len(x),c]+=x*g*(1+(2*c-1)*pan)
def noise(sec,lo,hi):
 return filt(rng.normal(size=round(sec*sr)),lo,hi)
def ring(hz,sec,tau):
 t=np.arange(round(sec*sr))/sr
 return np.sin(2*np.pi*t*hz)*np.exp(-t/tau)
# Short aluminium resonance, then a different fizz for each can.
for f,hz,pan in [(586,2675,-.31),(599,3100,.29)]:
 add(f,ring(hz,.105,.024)+.57*ring(hz*.63,.105,.016),-34,pan)
 x=noise(.59,4300,11500);t=np.arange(len(x))/sr
 add(f+.36,fade(x*np.exp(-t/.19),220),-39,pan)
# Harder strikes excite the whole hollow door panel.
for f,vol,hz in [(2868,-36,213),(2873,-37,202),(3027,-31,125),(3036,-30,132),(3313,-29,113),(3323,-28,109)]:
 x=ring(hz,.24,.046)+.43*ring(hz*1.72,.24,.064)+.26*ring(348,.24,.028)
 add(f,x,vol,.31)
# A card edge travelling over laminate, the latch springing back, then the corner folding.
def scrape(f,frames,gain):
 x=noise(frames/24,990,5600);t=np.linspace(0,1,len(x))
 add(f,fade(x*np.sin(np.pi*t)**.66*(1+.5*np.cos(123*t*t)),90),gain-5,.24)
def snap(f,hz,gain):
 x=noise(.094,1530,7100);t=np.arange(len(x))/sr
 add(f,.54*x*np.exp(-t/.008)+ring(hz,.094,.026)+.62*ring(2.42*hz,.094,.012),gain,.3)
scrape(4541,7,-39);snap(4549,1450,-32);scrape(4550,3,-34)
scrape(4559,6,-41);snap(4567,1140,-30);snap(4568.1,807,-34)
snap(4582,1640,-33);scrape(4582,4,-35)
for k in [4591,4596,4602,4606,4611]:scrape(k,3.8,-39)
scrape(4772,10,-40);scrape(4843,6,-39);snap(4850,786,-34);scrape(4851,4,-42)
# Shoe scuff and the tiny can movement just before their shared look.
scrape(4985,5,-46);add(5757,ring(1375,.08,.019),-44,.06)
mix*=1.025
mix*=envelope(N,[(0,1),(6126,1),(6135,0)])[:,None]
mix=np.sign(mix)*np.where(abs(mix)<.73,abs(mix),.73+.119*np.tanh((abs(mix)-.73)/.119))
save(W/'mix.wav',mix)
print('Samples',len(mix),'peak',abs(mix).max())
