"""Ersätt replik 13 i manus 6. Alla bildtider är i 24 b/s."""
from pathlib import Path
import json, subprocess, wave
import numpy as np

here = Path(__file__).resolve().parent
root = here.parents[3]
work = root/'renders/ingrid1'
work.mkdir(exist_ok=True, parents=True)
v5 = here.parents[1]/'v5'
rate = 44100
def sample(f):
    return round(f*rate/24)
def read(file):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',file,
        '-ac','1','-ar',str(rate),'-f','f32le','-']),'<f4').astype(float)

source = read(v5/'roster/Ingrid-140802.mp3')
def part(a,b):
    x = source[round(a*rate):round(b*rate)].copy()
    fade = np.sin(np.linspace(0,np.pi/2,360))**2
    x[:360] *= fade
    x[-360:] *= fade[::-1]
    return x

# Skarva efter ”social” före omtaget av ”liberal”. Lämna kvar den betonade upptakten.
line = np.r_[part(27.390,28.985),part(29.405,30.000)]
line *= min(.84/max(abs(line)),.109/np.std(line))
retch = part(31.52,32.04)
retch *= min(.75/max(abs(retch)),.089/np.std(retch))
assert len(line) < sample(60) and 1866+len(retch)*24/rate < 1890

# Samma ljudnivåkurva som i v5, med ljuden placerade på de nya stavelserna.
padded = np.pad(line,(0,sample(60)-len(line)))
amp = np.array([np.std(padded[sample(i):sample(i+1)]) for i in range(60)])
env = np.clip((amp/np.percentile(amp,83))**.61,0,1).round(3)
peaks = [[1,'ɔ'],[4,'k'],[7,'k'],[13,'n'],[14,'æ'],[17,'a'],[19,'k'],[20,'a'],
         [22,'l'],[23,'a'],[24,'s'],[26,'ɛ'],[28,'s'],[30,'u'],[31,'s'],[33,'i'],
         [34,'ɑ'],[37,'l'],[39,'i'],[42,'b'],[43,'e'],[45,'r'],[46,'ɑ'],[49,'l']]
(work/'mun.json').write_text(json.dumps(dict(env=env.tolist(),peaks=peaks)))

# Återskapa den förlustfria v6-mixen enligt helfilm.py, inklusive dörrscenens övertoningar.
mix = read(v5/'mix.wav')
scene = read(root/'renders/dorren/mix.wav')
a,b = sample(3614),sample(4178)
cut = sample(170)
scene[:cut] = mix[a:a+cut]
fade = np.linspace(0,1,2000)
scene[cut:cut+len(fade)] = scene[cut:cut+len(fade)]*fade+mix[a+cut:a+cut+len(fade)]*(1-fade)
tail = sample(6)
scene[-tail:] += mix[b-tail:b]*np.linspace(0,1,tail)
mix = np.r_[mix[:a],scene,mix[b:]]
assert abs(len(mix)-sample(5285))<=1

# Ta bort den gamla tagningen och dess fyra rumsreflexer. Behåll sorlet.
def put(f,x):
    for delay,gain in [(0,1),(.031,.055),(.057,.037),(.081,.022),(.116,.012)]:
        i = sample(f+delay*24)
        mix[i:i+len(x)] += gain*x
put(1800,-read(v5/'repliker/13-Ingrid.wav'))
assert np.std(mix[sample(1800):sample(1860)]) < .02
put(1800,line)
put(1866,retch)
assert max(abs(mix)) < 1
with wave.open(str(work/'mix.wav'),'wb') as out:
    out.setparams((1,2,rate,0,'NONE','NONE'))
    out.writeframes(np.rint(mix*32768).astype('<i2').tobytes())
