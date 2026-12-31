"""Stereo, 48 kHz. Källklocka tills all foley ligger på plats."""
from tider import *
from scipy import signal
from scipy.io import wavfile
sr=48000
N=len(voice)
r=np.random.default_rng(535)
def band(x,lo,hi):
 return signal.sosfilt(signal.butter(2,[lo,hi],fs=sr,btype='bandpass',output='sos'),x,axis=0).astype('f')
def level(x,target):return x*(target/x.std())
def fade(t,a,b):
 k=np.clip((t-a)/(b-a),0,1)
 return k*k*(3-2*k)
def window(t,a,b,c,d):return fade(t,a,b)-fade(t,c,d)
t=np.arange(N,dtype='f')[:,None]/2000
room=read('../../../scenes/film/korridor.wav',2)
# Överlappande rumston genom alla klipp.
bed=np.zeros((N,2),'f')
for start in range(0,N,len(room)-sr):
 n=min(N-start,len(room));k=np.arange(n)[:,None]/sr
 bed[start:start+n]+=room[:n]*window(k,0,1,34,35)
door=window(t,2474,2487,2535,2549)+window(t,2805,2824,3027,3046)+.19*window(t,3062,3078,3111,3120)
outdoor=1-.32*window(t,2549,2571,2600,2620)
amb=level(band(bed,150,740),.0032)*outdoor
amb+=level(band(bed,120,3800),.0145)*door*np.array([.78,1.14])
amb+=level(band(r.standard_normal((N,1),dtype='f'),49,188),.0019)*(1+.35*np.sin(t*.027))
for lo,hi,v in [(210,1150,.0013),(1430,8650,.0017)]:
 amb+=level(band(r.standard_normal((N,2),dtype='f'),lo,hi),v)*outdoor*(1+.1*np.sin(t*.041))
fx=np.zeros_like(amb)
def put(f,x,pk,pan=0):
 i=round(f*2000);n=min(len(x),N-i)
 fx[i:i+n]+=x[:n,None]*pk/max(abs(x))*np.array([1-pan,1+pan])
def knock(f,peak,base,pan=.45,wood=False):
 u=np.arange(10000)/sr
 x=band(r.standard_normal(len(u)),150,1800 if wood else 7200)*np.exp(-u/.006)
 for h,k,v in [(1,.04,.5),(2.14,.022,.28),(4.65,.016,.18),(7.16,.009,.12)]:
  x+=v*np.sin(2*np.pi*base*h*u)*np.exp(-u/k)
 put(f,x*fade(u,0,.0007),peak,pan)
def friction(f,d,lo,hi,v,pan=0):
 u=np.arange(round(d*sr))/sr
 x=band(r.standard_normal(len(u)),lo,hi)
 put(f,x*(np.sin(np.pi*u/d)**1.4)*(.83+.17*np.sin(41*u)),v,pan)
for f in r.uniform(.4,3117,850):
 u=np.arange(2000)/sr
 x=np.exp(-u/.006)*(.52*np.sin(6.283*(r.uniform(550,2500)*u+u*u*11045))+.19*r.standard_normal(len(u)))
 put(f,x*fade(u,0,.0007),r.uniform(.001,.007),r.uniform(-.88,.88))
for f,v,b in [(2469,.052,453),(2474,.12,252),(2475,.055,605),(2479,.043,382),(2548.4,.15,88),(2549.1,.125,367),(2549.7,.058,754),(2805,.09,303),(2805.6,.062,620),(2812,.04,393),(3047,.067,130),(3065,.038,414)]:
 knock(f,v,b,.44,b<200)
for f in [2473,2535,2807,3031,3063]:friction(f,.46,100,1220,.03,.43)
for f in [205,307,2759]:
 friction(f-4,.23,850,8600,.038,-.27)
 knock(f,.069,625,-.28);knock(f+.57,.051,1082,-.25)
for f in [26,653,2091]:
 friction(f-1,.37,520,3200,.038,-.15)
 friction(f,.28,2900,9000,.024,-.15)
 for j in range(6):knock(f+r.uniform(0,5),.008,1490+r.uniform(-210,450),-.1)
 friction(f+14,.73,320,3860,.029,-.29)
for f in [1317,1340,2362,2373]:
 u=np.arange(10700)/sr
 x=sum(np.sin(2*np.pi*b*u*r.uniform(.87,1.12))*np.exp(-u/(k*.52)) for b,k in [(478,.055),(1177,.027),(2134,.1),(3603,.024)])
 put(f,x*fade(u,0,.001),.021 if f>2300 else .016,-.08)
 friction(f-1,.12,1600,8200,.024)
 if f>2300:friction(f,.31,3400,8900,.026)
for f,v in [(2390,.04),(2399,.056),(2410,.047),(2418,.034)]:friction(f,.48,290,3800,v,.05)
for f in [40,129,183,318,337,415,531,604,641,781,838,858,879,914,961,1120,1263,1284,1344,1527,1570,1678,1810,1911,2012,2080,2111,2343,2378,2425,2437,2473,2537,2591,2614,2748,2794,2836,2872,2918,2956,2991,3016,3034,3052]:
 friction(f,r.uniform(.22,.53),235,2650,r.uniform(.006,.013),r.uniform(-.36,.41))
knock(416,.023,1385,.14)
u=np.arange(16080)/sr
phase=2*np.pi*np.cumsum(100+49*fade(u,0,.048)-44*fade(u,.19,.322))/sr
buzz=(np.sin(phase)+.63*np.sin(2*phase)+.29*np.sin(3*phase)+.16*np.sin(5*phase)+.23*band(r.standard_normal(len(u)),350,2600))
put(2588,buzz*window(u,0,.023,.206,.318)*(.95+.1*np.sin(u*166)),.096,.055)
# Närdroppar på plåt, glesare under repliker. Egen slumpserie håller övrig foley fast.
weather=np.random.default_rng(815)
pressure=1+.22*np.sin(t*.022)+.13*np.cos(.061*t)
amb+=level(band(weather.standard_normal((N,2),dtype='f'),610,4890),.00172)*pressure*outdoor
for frame in weather.uniform(.5,3115,415):
 start=int(frame*2000)
 quiet=voice[start:start+16000].std()<.021
 u=np.arange(3600)/sr
 rate=weather.uniform(740,1880)
 impact=weather.standard_normal(len(u))*np.exp(-u/.0025)
 ring=np.sin(2*np.pi*rate*(u+u*u*1.35))*np.exp(-u/.009)
 drip=band((.9*impact+.32*ring)*fade(u,0,.00045),490,7350)
 put(frame,drip,weather.uniform(.005,.019)*(.98 if quiet else .47),weather.uniform(-.75,.75))
# Rösterna får en tidig svag reflex från glaset. Håll sista svaret nära.
dry=voice*(1-.18*fade(t,3085,3097))
mix=(amb+fx+dry)
for ch,lag in [(0,765),(1,1132)]:
 mix[lag:,ch]+=band(dry[:-lag,0],150,5400)*.038
mix*=window(t,0,.72,3116.6,3119.98)
if skip:
 i=splice*2000;j=i+skip*2000
 g=fade(np.arange(1440)[:,None],0,1439)
 mix[i-1440:i]=(1-g)*mix[i-1440:i]+g*mix[j-1440:j]
 mix=np.concatenate([mix[:i],mix[j:]])
assert len(mix)==out(3120)*2000 and abs(mix).max()<1
wavfile.write(title+'.wav',sr,np.rint(mix*32767).astype('<i2'))
print(len(mix),abs(mix).max(),mix.std())
