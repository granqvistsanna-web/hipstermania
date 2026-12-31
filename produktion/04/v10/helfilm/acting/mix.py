"""Frame-locked 44.1 kHz stereo mix. Keep the Finish music and voice timing."""
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly
here=Path(__file__).resolve().parent
root=here.parents[4]
work=root/'renders/acting10'
work.mkdir(exist_ok=True,parents=True)
sr=44100
def at(frame):
    return round(frame*sr/24)
def db(value):
    return 10**(value/20)
def fade(n,a,b):
    f=np.ones(n)
    f[:a]=np.sin(np.linspace(0,np.pi/2,a))**2
    f[-b:]=np.cos(np.linspace(0,np.pi/2,b))**2
    return f
def band(x,lo,hi):
    return sosfilt(butter(2,[lo,hi],fs=sr,btype='bandpass',output='sos'),x,axis=0)
def sound(name,lo,hi):
    rate,x=wavfile.read(here/name)
    assert rate==48000
    return band(resample_poly(x.astype(float)/32768,147,160,axis=0),lo,hi)
rate,x=wavfile.read(root/'renders/finish10/mix.wav')
assert rate==sr and x.shape==(at(5377),2)
mix=x.astype('float32')/32768
del x
# The tiled room has tight early reflections. Use a little of the centre
# only, letting the existing crowd and song stay wide.
def tile(a,b,amount):
    i,j=at(a),at(b)
    mid=band(mix[i:j].mean(axis=1),260,4600)
    mid*=fade(len(mid),at(4),at(7))
    for ch,times in enumerate(((13,31,61,97,135,182),(19,39,55,83,127,164))):
        for ms,g in zip(times,(.057,.04,.031,.023,.014,.009)):
            start=i+round(ms*sr/1000)
            mix[start:start+len(mid),ch]+=mid*g*amount
for a,b,strength in [(178,475,.56),(615,1760,.47),(1792,2188,.50),(2475,2970,.92),
                     (2971,3557,.70),(3557,4024,.67),(4024,4202,.62),(4247,5080,.53)]:
    tile(a,b,strength)
def space(a,b,dbs,attack,release):
    i,j=at(a),at(b)
    mix[i:j]*=1+(db(dbs)-1)*fade(j-i,at(attack),at(release))[:,None]
# Let the perspective change in pauses, on the count and on the door cut.
for change in [(475,493,-1.7,5,6),(1761,1792,-1.6,6,6),(2940,2978,-2.5,10,7),
               (3723,3773,-1.9,6,6),(3947,3971,-2,4,5),(4050,4062,-2.4,4,5),
               (4081,4089,-2.4,3,3),(4422,4438,-1.4,4,4),(5117,5135,-1.4,4,4)]:
    space(*change)
card=sound('music-5s-4b78dde1b6ba.wav',190,11500).mean(axis=1)
boots=sound('music-5s-bf130d886ca9.wav',50,8100).mean(axis=1)
def cue(src,sec,frame,peak,pan=0,speed=1,before=.105,after=.23):
    start=round(before*sr/speed)
    t=np.arange(-start,round(after*sr/speed))
    y=np.interp(sec*sr+speed*t,np.arange(len(src)),src)
    y*=fade(len(y),600,1100)
    y*=db(peak)/abs(y).max()
    dull=band(y,135,3800)
    for ch,sign in enumerate((-1,1)):
        k=at(frame)-start
        mix[k:k+len(y),ch]+=y*(1+pan*sign)
        for ms,g in [(16+3*sign,.20),(42-6*sign,.095),(82+7*sign,.067),(131-11*sign,.036)]:
            j=k+round(ms*sr/1000)
            mix[j:j+len(y),ch]+=dull*g*(1-pan*sign)
# Fingers on plastic. Different timbres for the slide, catching and springing back.
for sec,frame,peak,pan,speed in [
 (1.415,3577,-25,-.13,1.22),(.58,3619,-25,.04,1.24),
 (3.775,3729,-17,.15,.86),(.58,3737,-20,.14,.95),
 (1.415,3749,-23,.20,1.1),(2.915,3769,-20,.17,1.16),
 (3.775,3878,-20,.14,.79),(1.415,3897,-25,.12,.87),
 (3.775,3953,-19,.11,1.06),(2.915,3961,-16,.13,.89),
 (.58,3967,-24,.10,1.25),(1.415,4284,-29,.24,.84)]:
    cue(card,sec,frame,peak,pan,speed)
# Step, load, plant, stop. The last sound is a scuff, never a kick.
for sec,frame,peak,pan,speed in [(1.145,4033,-22,.21,1.08),(.18,4039,-17,-.16,.94),
  (3.915,4045,-20,.14,1.14),(2.825,4051,-14,-.07,.91),
  (1.145,4067,-24,-.1,.81),(.18,4082,-18,-.21,1.14),(3.915,4089,-20,.08,.91),
  (2.825,4237,-21,.16,1.2),(.18,4241,-19,-.17,1.09)]:
    cue(boots,sec,frame,peak,pan,speed,before=.158,after=.39)
# One continuous exterior bed. The first trace arrives when the door opens.
road=sound('music-8s-5da38b4dc59f.wav',65,8200)
i,j=at(5117),at(5259)
air=road[at(12):at(12)+j-i].copy()
air*=db(-36.5)/air.std()
pan=np.linspace(-.27,.25,len(air))
mix[i:j]+=air*np.column_stack((1-pan,1+pan))*fade(j-i,at(10),at(9))[:,None]
peak=abs(mix).max(axis=1)
hot=peak>.683
mix[hot]*=((.683+.09*np.tanh((peak[hot]-.683)/.09))/peak[hot])[:,None]
assert np.isfinite(mix).all() and abs(mix).max()<.79
wavfile.write(work/'mix.wav',sr,np.rint(mix*32767).astype('<i2'))
print(len(mix),'stereo samples')
