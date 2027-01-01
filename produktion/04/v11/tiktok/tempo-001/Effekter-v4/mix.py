"""Rebuild from the approved stems. Alter only room tone and foley."""
from frames import *
import subprocess as sp, zipfile, shutil
from scipy import signal
from scipy.io import wavfile
stage=Path('../Regi/tempo').resolve()
with zipfile.ZipFile('../Ljud-Tempo.zip') as z:z.extractall(tmp)
shutil.copy(stage/'001.srt',tmp/'tempo')
sys.path.insert(0,str(stage))
os.chdir(tmp/'tempo')
original=(stage/'sound.py').read_text()
exec(original.split('voice=cut(V)')[0])
voice=cut(V)
bed=cut(B,True)
foley=cut(P)
from scipy.signal import butter,sosfilt
rng=np.random.default_rng(42)
def filt(x,fr,btype='low'):
 return sosfilt(butter(2,fr,fs=R,btype=btype,output='sos'),x,axis=0).astype('f')
def room(a,b,c,d,vol,low):
 l,r=sm(a),sm(d)
 u=np.interp(np.arange(l,r),[l,sm(b),sm(c),r],[0,1,1,0]).astype('f')[:,None]
 seg=bed[l:r]
 seg+=u*(db(vol)*filt(seg,low)-seg)
room(1625,1650,1683,1704,-6,840)
room(1844,1848,1880,1885,-4,1200)
room(2636,2695,2730,2800,-3,950)
room(2968,2990,3016,3040,-10,620)
room(3414,3430,3461,3472,-4,860)
room(3610,3665,3700,3730,-7,700)
room(3740,3768,3812,3814,-5,650)
room(4130,4146,4161,4178,-4,1000)
def sound(q,dur,level,kind,pitch=1,pan=0):
 t=np.arange(int(dur*R))/R
 n=rng.normal(size=len(t))
 if kind=='paper':
  y=filt(n,[1200,6600],'band')*(.25+np.sin(80*t)**4)*np.exp(-22*t)+.41*np.sin(705*t)*np.exp(-60*t)
 if kind=='pop':
  y=np.sin(6.283*pitch*(610*t-970*t*t))*np.exp(-33*t)
 if kind=='tick':
  y=filt(n,[1200,5500],'band')*np.exp(-160*t)+.28*np.sin(6200*pitch*t)*np.exp(-119*t)
 if kind=='air':
  y=filt(n,[300,3100],'band')*np.sin(np.pi*t/dur)**2
 if kind=='spark':
  y=sum(np.sin(6.283*t*2070*pitch*f)*np.exp(-t*9*f) for f in [1,1.51,2.32])
 if kind=='scrape':
  y=filt(n,[600,3700],'band')*np.sin(np.pi*t/dur)**1.5*(.56+.44*np.cos(t*92))
 if kind=='creak':
  y=(.53*filt(n,[380,3800],'band')+np.sin(6.283*(365*t+390*t*t)+.8*np.sin(144*t)))*(.4+.6*np.cos(81*t)**4)*np.sin(np.pi*t/dur)
 if kind=='thud':
  y=(np.sin(6.283*pitch*(58*t+3.1*(1-np.exp(-21*t))))+.64*filt(n,280))*np.exp(-9*t)
 if kind=='glass':
  y=(np.sin(6.283*1240*t*pitch)+.55*np.sin(6.283*2149*t*pitch))*np.exp(-13*t)+5*filt(n,580)*np.exp(-50*t)
 y*=np.minimum(1,t*1100)*np.minimum(1,(dur-t)*160)
 y*=db(level)/np.max(np.abs(y))
 # Ta bort påläggens ljud först efter syntes så att övriga ljud behåller samma slumpföljd.
 if '--v10' in sys.argv and (q<2143 or q in (3299,3303)):return
 foley[sm(q):sm(q)+len(y)]+=y[:,None]*np.array([1-pan,1+pan])
sound(298,.16,-27,'paper')
for i,f in enumerate([639,647,655,670]):sound(f,.16,-24+i*.55,'paper',pan=(-1)**(i+1)*.19)
sound(769,.15,-29,'paper')
sound(783,.14,-24,'pop')
sound(877,.12,-30,'pop',.8)
for i,f in enumerate([1096,1099,1102,1106,1111,1117,1139]):sound(f,.054,-32 if i<6 else -26,'tick',1+.09*i)
sound(1859,.36,-30,'air')
for f in [2088,2095]:sound(f,.115,-26,'scrape')
sound(2145,.4,-34,'scrape')
sound(3100,.29,-28,'paper')
for i in [3105,3108,3112]:sound(i,.08,-28,'tick',.63)
sound(3299,.59,-25,'spark')
sound(3303,.4,-30,'spark',1.45)
sound(3601,.15,-29,'scrape')
sound(3616,.21,-27,'scrape')
sound(3683,.29,-25,'creak')
sound(3690,.13,-26,'tick',.67)
sound(3769,.55,-22,'thud')
sound(3795,.61,-21,'thud',.89)
sound(4920,.42,-23,'glass',.92,-.22)
sound(4923,.38,-26,'glass',1.1,.24)
mix=voice+foley+bed
exec('mix[:1850]'+original.split('mix[:1850]',1)[1])
shutil.copy('tempo.wav',tmp/'mix.wav')
