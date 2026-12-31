"""Ljud till Finish. Behåll originaltagningarna i 44,1 kHz utan tidsändring."""
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
WORK = ROOT / 'renders/finish10'
WORK.mkdir(exist_ok=True)
SR = 44100
def at(frame):
    return round(frame*SR/24)

def mono(path, lo=50, hi=12500):
    rate, pcm = wavfile.read(path)
    assert rate == 48000 and pcm.dtype == np.int16
    x = resample_poly(pcm.mean(axis=1)/32768, 147, 160)
    return sosfilt(butter(2, [lo, hi], btype='bandpass', fs=SR, output='sos'), x)

def gain(db):
    return 10**(db/20)

def edge(x, left, right):
    x[:left] *= np.sin(np.linspace(0,np.pi/2,left))**2
    x[-right:] *= np.cos(np.linspace(0,np.pi/2,right))**2
    return x

def level(a,b,db,fade=3):
    i,j = at(a),at(b)
    env = edge(np.ones(j-i), at(fade), at(fade))
    mix[i:j] *= (1+(gain(db)-1)*env[:,None])

rate, pcm = wavfile.read(ROOT/'renders/helfilm10/tajt/mix.wav')
assert rate==SR and pcm.shape==(at(5377),2)
mix=pcm.astype('float32')/32768
del pcm
# Matcha de lågmälda omtagningarna. Bevara pauserna och Ingrids sista lilla mm.
for change in [(2187,2268,1.8),(2301,2406,2.1),(2406,2455,.8),
               (4088,4152,-2.1),(4152,4201,1.4),(4690,4716,2.7),
               (5160,5201,.8),(5340,5360,1.6)]:
    level(*change)
# Korta reflexer på mitten av de torra tagningarna. Ingen förskjutning av direktljudet.
for a,b in [(2188,2269),(2302,2456),(3812,3872),(3971,4088),(4088,4153),(4656,4715),(5255,5365)]:
    x=mix[at(a):at(b)].mean(axis=1)
    x=edge(sosfilt(butter(2,[280,4900],btype='bandpass',fs=SR,output='sos'),x),500,600)
    for channel,times in enumerate(((17,41,74),(23,37,83))):
        for t,amp in zip(times,(.057,.032,.018)):
            i=at(a)+round(t*SR/1000)
            mix[i:i+len(x),channel]+=x*amp

# Korridorens eget rumsljud under avbrottet, slutblicken och fönsterbordet.
room=mono(ROOT/'scenes/film/korridor.wav',130,4600)
def air(start,end,offset,db,attack,release):
    a,b=at(start),at(end)
    for ch in range(2):
        i=(offset+ch*11)*SR
        x=room[i:i+b-a].copy()
        x*=gain(db)/x.std()
        mix[a:b,ch]+=edge(x,at(attack),at(release))
air(4078,4137,2,-39,10,26)
air(5080,5136,6,-39,15,14)
air(5255,5375,13,-46,5,21)

metal=mono(HERE/'music-5s-f6faf4944077.wav',260)
steps=mono(HERE/'music-6s-a927aba67f80.wav',65,8400)
door=mono(HERE/'music-5s-06adaf4d3c14.wav',55,7200)

def cue(src, strike, frame, peak, pan=0, pre=.067, post=.23, speed=1):
    """Placera transienten på kontaktrutan, med förljudet kvar."""
    k=round(pre*SR/speed)
    t=np.arange(-k, round(post*SR/speed))
    x=np.interp(strike*SR+speed*t,np.arange(len(src)),src)
    x=edge(x,min(k,550),min(len(x)//4,1800))
    x*=gain(peak)/np.max(np.abs(x))
    for ch,side in enumerate((-1,1)):
        for delay,amp in [(0,1),(24+side*5,.135),(63-side*6,.055),(108+side*7,.025)]:
            j=at(frame)-k+round(delay*SR/1000)
            mix[j:j+len(x),ch]+=amp*(1+pan*side)*x

# Kassen, överlämningen och mobilens dämpade glaskontakt.
cue(metal,3.126,252,-22,-.12,post=.65)
cue(metal,.315,504,-23,.1,speed=.89)
cue(metal,3.545,1772,-19,-.12,pre=.04,post=.11,speed=1.48)
cue(door,.598,3302,-21,.26,post=.16,speed=1.2)
cue(metal,3.126,3669,-22,-.08,speed=.93)
# Ingrid leder, Emma kommer efter. Ingen spark när vakten avbryter.
for tick,frame,db,pan,speed in [(.775,4036,-23,.24,1.14),(2.304,4039,-24,-.24,.91),
                                   (3.566,4048,-22,.2,1.05),(4.016,4053,-21,-.19,.96),
                                   (2.304,4080,-20,.23,1.02),(.775,4083,-19,-.2,.89)]:
    cue(steps,tick,frame,db+3,pan,pre=.11,post=.19,speed=speed)
cue(steps,5.357,4088,-25,.13,pre=.15,post=.31)
# Två burkar i närbild. Lägg tillbaka vikten på Ingrid när hon tar sin.
cue(metal,.315,4425,-17,-.04,post=.38,speed=.84)
cue(metal,3.545,4746,-20,.1,speed=1.05)
# Låset slår igen 14 rutor in i gatubilden. Synka med det befintliga dörrljudet.
level(5132,5143,-3,1)
cue(door,1.017,5134,-18,-.16,pre=.51,post=.69,speed=.96)
# Länkad mjuk toppbegränsning på de få starkaste konsonanterna.
peak=np.abs(mix).max(axis=1)
idx=peak>.68
mix[idx]*=((.68+.12*np.tanh((peak[idx]-.68)/.12))/peak[idx])[:,None]
assert np.isfinite(mix).all() and np.abs(mix).max()<.81
wavfile.write(WORK/'mix.wav',SR,np.rint(mix*32767).astype('<i2'))
print(len(mix),'stereosampel, topp',round(20*np.log10(abs(mix).max()),2))
