from pathlib import Path
from tider import *
import numpy as np,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
R,d=wavfile.read(Path(__file__).resolve().parents[2]/'tiktok/ljud/Publik.wav')
assert R==48000 and len(d)==145*R
def filt(d,hz):return sosfilt(butter(2,hz,fs=R,output='sos'),d,axis=0).astype('f')
bed=d.astype('f')/32768
bed-=filt(bed,115)
bed=filt(bed,8200)*5.4
t=np.arange(len(d))/R
def curve(a):
 return np.interp(t,*zip(*a)).astype('f')[:,None]
closed=curve([(0,1),(2.93,1),(3.48,0),(84,0),(87,.25),(89,.55),(91,0),(110,0),(111.38,.46),(112.42,.51),(113,.03),(122,.03),(124,.48),(129,.42),(130,.08),(138.5,.1)])
bed+=(filt(bed,910)*.55-bed)*closed
bed*=curve([(0,0),(.18,.69),(3,.78),(3.46,1),(52,1),(53,.87),(63,1),(84,.96),(89,.76),(92,.93),(110,1),(111.38,.65),(112.4,.64),(113.08,1),(122,.94),(124,.73),(129,.78),(132,.94),(137.99,1),(138.38,0)])
rng=np.random.default_rng(445)
def fx(at,kind,f,vol,pan=0):
 u=np.arange(int(R*.62))/R
 n=rng.normal(size=len(u))
 if kind=='buzz':
  env=np.minimum(1,np.maximum(0,(.119-abs(u-.133))*90))**2
  wave=(np.sin(2*np.pi*f*u)+.43*np.sin(4*np.pi*f*u)+.37*np.sin(6*np.pi*f*u)+.42*filt(n,2800))*env
 elif kind=='chink':
  wave=sum(np.sin(2*np.pi*f*j*u)*np.exp(-u*j*13) for j in [1,1.58,2.4])*.6
 elif kind=='tap':
  wave=(np.sin(2*np.pi*f*u)*np.exp(-45*u)+1.4*filt(n,1650)*np.exp(-62*u)+.6*filt(n,4900)*np.exp(-150*u))
 else:wave=filt(n,1700)*np.sin(np.pi*u/.62)**2
 wave*=np.minimum(1,u*950)
 j=int(at*R)
 bed[j:j+len(u)]+=wave[:,None]*np.array([1-pan,1+pan])*vol
fx(2.94,'air',0,.041)
# Tram heard from one block away. Rolling steel and short paired rail joints.
u=t[:round(3.43*R)]
env=np.sin(np.pi*u/3.43)**1.4
noise=rng.normal(size=len(u))
rail=filt(noise,470)-filt(noise,72)
phase=np.cumsum(2*np.pi*(745-31*u+4*np.sin(21*u))/R)
rail=rail*.152+.006*np.sin(phase)+.0027*np.sin(phase*1.615)
for a in [.19,.33,.79,.927,1.42,1.56,2.1,2.24,2.84,2.98]:
 v=u-a
 rail+=(.029*np.sin(v*913)+.15*filt(noise,1160))*np.exp(-45*abs(v))
bed[:len(u)]+=(rail*env)[:,None]*np.column_stack([1.25-u*.18,.63+u*.16])
for a in [12.95,13.4,29.52,49.57,50.02,52.15,59.2,60.9,69.88,70.23,80.1]:
 fx(a,'tap',620,.024,-.26 if a<36 else .28)
for a,p in [(6.8,-.4),(28.77,.5),(49.74,.35),(77.23,-.52),(94.5,.38),(114.03,-.39)]:fx(a,'chink',1820+a*4,.014,p)
for a in [17.6,49.12,83.1,99.32,131.41]:fx(a,'air',0,.015,-.36)
fx(83.76,'tap',240,.066,.37)
for a,f,p in [(117.28,166,.38),(121.32,138,-.38)]:
 fx(a,'buzz',f,.063,p);fx(a+.305,'buzz',f,.042,p)
# Weak high five, contact frame 10 of shot 45.
u=np.arange(6600)/R
palm=filt(rng.normal(size=len(u)),5250)*.26+np.sin(2*np.pi*(457-800*u)*u)*.052
j=(round(119.87*24)+10)*2000
bed[j:j+len(u)]+=(palm*np.minimum(1,u*1900)*np.exp(-74*u))[:,None]
for a,p in [(133.41,.44),(134.04,-.44)]:
 fx(a,'tap',202+p*59,.09,p);fx(a+.041,'tap',397,.056,p)
# Förläng sorlet mitt i Emma 11 med två korta övertoningar.
join=79*R
fade=R//4
count=extra*2000
pad=bed[60*R:60*R+count+fade].copy()
ramp=np.linspace(0,1,fade)[:,None]
pad[:fade]=bed[join:join+fade]*(1-ramp)+pad[:fade]*ramp
pad[-fade:]=pad[-fade:]*(1-ramp)+bed[join:join+fade]*ramp
bed=np.concatenate((bed[:join],pad,bed[join+fade:]))[:length*2000]
assert len(bed)==length*2000
from roster import dialogue
dialogue(bed,Path(sys.argv[1]))
print('mix RMS / peak dB',20*np.log10(np.sqrt(np.mean(bed**2))),20*np.log10(np.max(abs(bed))))
wavfile.write(Path(sys.argv[1])/'mix.wav',R,(np.clip(bed,-.99,.99)*32767).astype('int16'))
