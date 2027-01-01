"""002 Tempo 8 med Emma 1 och Kalle. Kör med sökvägar till SMS-bygget och ljudmasterns byggmapp."""
import json, os, sys, subprocess as sp, tempfile
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

here = Path(__file__).resolve().parent
tempo = here.parent
sys.path.insert(0, str(tempo.parent/'oppning'))
from fonem import shapes

sms, master = (Path(arg).resolve() for arg in sys.argv[1:])
d = Path(tempfile.mkdtemp(prefix='emma002-'))
print(d, flush=True)
rate, step = 48000, 2000
def load(name):
    return json.loads((sms/name).read_text())
def wav(path):
    r, x = wavfile.read(path)
    assert r == rate and x.dtype == np.int16
    return x.astype(float)/32768
def take(stamp, spans, rms, role='Emma-1'):
    raw = sp.check_output(['ffmpeg','-v','error','-i',here/f'{role}-{stamp}.mp3',
                           '-ar','48000','-ac','1','-f','f32le','-'])
    x = np.frombuffer(raw,'<f4')
    pieces = []
    for a,b in spans:
        line = x[a*step:b*step].copy()
        ramp = np.linspace(0,1,320)
        line[:320] *= ramp
        line[-320:] *= ramp[::-1]
        pieces.append(line)
    x = np.concatenate(pieces)
    return x*min(rms/x.std(),.78/np.max(abs(x)))
def room(x):
    # Samma reflexer som i dialog-v3 och oppning.
    filt = signal.butter(2,[150,5400],fs=rate,btype='bandpass',output='sos')
    echo = signal.sosfilt(filt,x)*.038
    out = np.column_stack([x,x])
    for ch, lag in enumerate([765,1132]):
        out[lag:,ch] += echo[:-lag]
    return out

t = load('tempo.json')
v5 = load('v5.json')
order = t['order']
assert t['parts'][:3] == [[1,1,0,18],[2,2,18,97],[3,3,97,403]]
track = wav(master/'Tempo.wav')
assert len(track)==len(order)*step
old = wav(tempo/'../../ljud/002-v3/Emma-synk.wav')[:1900*step].copy()
ah = wav(master/'Ah.wav')
old[491*step:491*step+len(ah)] += ah
# Ta bara bort Emmas röst. Bevara prasslet, tändningen och regnet i stereomixen.
before = room(old).reshape(-1,step,2)[[v5["rows"][j][0] for j in order[:1639]]]
mouth = t['emma1'] = {}
def replace(a,b,start,x,rounded=False):
    n = (b-a)*step
    dry = np.zeros(n)
    offset = (start-a)*step
    dry[offset:offset+len(x)] = x
    dst = track[a*step:b*step]
    dst += room(dry) - 10**(-.62/20)*before[a:b].reshape(n,2)
    for i, shape in enumerate(shapes(dry),a):
        if rounded:
            h = min(1,shape[0]/5)
            shape = [5.7*h,6.1-1.35*h,.04,.32]
        mouth[order[i]] = shape[:4]

# Klipp bara i tystnad mellan fraser. Låt det sista t:et klinga ut före Ingrids mm.
replace(0,80,16,take('143930',[(26,52),(54,75),(77,94)],.102))
replace(97,231,138,take('144131',[(25,107)],.100))
replace(378,403,378,take('144225',[(5,30)],.111),True)
replace(1293,1330,1293,take('144358',[(25,59)],.105))
replace(1585,1639,1585,take('144456',[(20,34),(37,77)],.108))
# Johan i dörren. Munriggen i balkong.js läser direkt från källrutans fem värden.
mun = load('mun.json')
j0,j1 = 3052,3189
first = v5['rows'][order[j0]][0]
last = first+j1-j0
assert [v5['rows'][i][0] for i in order[j0:j1]] == list(range(first,last))
johan = wav(tempo/'../../ljud/002-v3/Johan-synk.wav')[first*step:last*step]
new = take('144639',[(9,146)],.100,'Kalle')
track[j0*step:j1*step] += room(new-10**(-.62/20)*johan)
mun['J'][first:last] = shapes(new)
(d/'mun.json').write_text(json.dumps(mun))
# Hoppa över den strukna meningen före paketet. Nästa bild börjar med Emmas blick.
cut, resume = 97,137
t['parts'][2][2] = resume
audio = np.concatenate([track[:cut*step],track[resume*step:]])
fade = np.linspace(0,1,384)[:,None]
audio[cut*step-384:cut*step] *= 1-fade
audio[cut*step:cut*step+384] *= fade
assert np.max(abs(audio)) < .9
wavfile.write(d/'Tempo.wav',rate,np.rint(audio*32768).astype('<i2'))
# Text och mun har samma klocka som de ursprungliga bildnumren.
cues = [(18,42,'Om Johan frågar…'),(42,80,'så är ciggen slut.'),
        (141,180,'För sist öppnade du paketet och ba'),(180,197,'”Kolla,'),
        (197,227,'jag har bara två kvar.”'),(1585,1601,'Alltså va?'),
        (1601,1639,'Man ser ju bara en arm på den bilden.')]
v5['subs'] = sorted([s for s in v5['subs'] if s[0] not in (74,186,227,266,1952)] +
                    [[order[a],order[b],s] for a,b,s in cues])
for name, data in [('tempo.json',t),('v5.json',v5)]:
    (d/name).write_text(json.dumps(data,ensure_ascii=False))
for name in ['figurer','lager','tracks.json','bilder.json','gaster.json',
             'hallspar.json','klipp.json','redigering.json']:
    (d/name).symlink_to(sms/name)
with (d/'Tempo.ffconcat').open('w') as f:
    print('ffconcat version 1.0',file=f)
    for k,_,a,b in t['parts']:
        print(f"file 'film{k}.mp4'\nduration {(b-a)/24:.9f}",file=f)
        if k not in (1,2,3,81,12,23):
            for name in [f'film{k}.mp4',f'data{k}.json']:
                (d/name).symlink_to(sms/name)
env = dict(os.environ,D=str(d),SMS_2012='1',DIALOG_002='v3')
sp.run(['node','render.cjs','film','1','2','3','81','12','23'],cwd=tempo,env=env,check=True)
from export_emma import export
export(d)
