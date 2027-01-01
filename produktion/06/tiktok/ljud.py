from pathlib import Path
import numpy as np,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
R,d=wavfile.read('ljud/Publik.wav')
assert R==48000 and len(d)==145*R
def filt(d,hz):return sosfilt(butter(2,hz,fs=R,output='sos'),d,axis=0).astype('f')
bed=d.astype('f')/32768
bed-=filt(bed,115)
bed=filt(bed,8200)*9.1
t=np.arange(len(d))/R
def curve(a):
 return np.interp(t,*zip(*a)).astype('f')[:,None]
closed=curve([(0,1),(2.93,1),(3.48,0),(83,0),(85,.45),(95,.55),(97,.68),(99,0),(133,0),(135,.48),(142,.16),(144,0)])
bed+=(filt(bed,910)*.55-bed)*closed
bed*=curve([(0,0),(.18,.69),(3,.78),(3.46,1),(31,1),(33,.77),(43,.94),(84,1),(94,.81),(96,.6),(101,.99),(114,1),(116,.8),(133,.92),(136,.76),(143,1),(144.1,.98),(144.55,0)])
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
for a in [8.14,13.63,23.62,32.25,41.43]:fx(a,'tap',620,.029,.25)
fx(29.5,'chink',1520,.043,-.45);fx(32.16,'tap',278,.066,-.33);fx(32.16,'chink',1950,.027,-.3)
fx(85.26,'tap',255,.06,-.32)
for a,f,p in [(116.19,166,.38),(122.8,138,-.38),(131.46,138,-.38)]:
 fx(a,'buzz',f,.085,p);fx(a+.305,'buzz',f,.05,p)
for a,p in [(137.19,.44),(137.73,-.44)]:
 fx(a,'tap',202+p*59,.151,p);fx(a+.041,'tap',397,.056,p)
print('mix RMS / peak dB',20*np.log10(np.sqrt(np.mean(bed**2))),20*np.log10(np.max(abs(bed))))
wavfile.write(Path(sys.argv[1])/'mix.wav',R,(np.clip(bed,-.99,.99)*32767).astype('int16'))
