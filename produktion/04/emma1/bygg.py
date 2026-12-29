"""Rebuild the Emma 1 cut from the supplied recording and the current 4B edit."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import wave
import numpy as np

here = Path(__file__).resolve().parent
opening, part = here.parent/'4a', here.parent/'fortsattning'
sys.path.insert(0, str(part))
from klipp import read, rate, sample, stamp
from dialog import room_tone

# Each source interval is in seconds. The first three destinations are on
# the indoor 4A clock, the rest on the real-time R clock of the new dialogue.
# Poses mark vowel nuclei, lip contacts and rests in the original performance.
poses = dict(m=[0,6,0,0], i=[3.35,9.3,.91,0], e=[4,8.5,.62,.19],
             a=[5.3,8.5,.05,.69], A=[6.1,9,.12,.8], o=[4.7,5.5,.04,.16],
             u=[3.9,5.1,0,0], s=[1.65,8.2,.96,0], t=[2,7.4,.51,0],
             l=[2.6,7.6,.27,.54], n=[2.4,7.5,.4,.11], h=[2,6,0,0],
             v=[1.65,7.4,.74,0], g=[4.2,7.3,0,.37])
takes = [
    ('4a',121,0,2.01,.094,'0m 2s 4e 6s 8t 9v 11u 13t 14a 16n 18o 20u 22o 24t 26o 28n 30i 32n 34t 36i 38i 40t 43m'),
    ('4a',248,2.60,4.063,.107,'0m 2a 4m 6e 7n 9e 11v 13A 15e 17n 19i 21v 23e 25s 27t 29e 31i 33n 35m'),
    ('4a',302,4.063,5.76,.097,'0m 2t 4e 6h 8A 11a 13e 15n 17e 19n 20m 21m 23t 25i 27s 29i 31i 33m 36m 37h 39m'),
    ('4b',369,6.55,10.48,.105,'0m 8h 13h 17m 19a 22s 24s 26o 29o 31v 33a 35t 37u 39t 40v 42u 44n 46e 48n 49a 50t 52i 54l 56a 58n 60s 62v 64a 66a 67m 69o 70m 72i 73n 74t 76o 79m 81e 82n 83t 85A 87a 89n 92m'),
    ('4b',484,11.60,14.96,.104,'0m 2n 4e 5m 7e 8n 10e 12m 14A 16i 18a 19s 21t 23i 25l 26e 28s 30t 32e 34v 35a 37t 39o 41u 43i 45t 47a 49t 51u 53t 55e 58n 60e 62s 64s 66o 69o 72u 75t 77m'),
    ('4b',571,15.38,16.56,.102,'0m 2m 4o 6e 7v 9e 11n 13t 15e 17t 19e 21t 23m'),
    ('4b',626,16.95,22.17,.102,'0m 3n 5e 7a 9s 11t 13e 15v 16a 18t 19e 21v 23a 25m 27o 29m 31e 33m 35A 37t 38i 40s 42t 44a 46t 48s 50o 51m 53a 55e 56m 58u 60t 62a 63t 65v 67u 69u 71a 73i 75n 77t 79i 81m 83a 85n 87t 89o 91i 93n 95t 97e 99n 101e 103n 105a 107s 109s 111e 113e 115i 118m'),
    ('4b',870,23.15,24.535,.055,'0m 2h 4g 7a 10g 14g 17o 20u 24h 28h 32m'),
]
intro = 96
scene = json.loads((opening/'tider.json').read_text())
edit = json.loads((part/'tider.json').read_text())
lead = scene['total']-12
R = intro + lead - edit['sourceStart']
assert R == 230
offset = {'4a':intro,'4b':R}
source = np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',here/'Emma-1.mp3',
                       '-ar',str(rate),'-ac','1','-f','f32le','-']),'<f4').astype(float)
# Keep all sound outside the replacement windows sample-identical.
mix = np.concatenate([read(opening/'mix-pustervik.wav')[:sample(intro+lead)],read(part/'mix.wav')]).astype(float)
with tempfile.TemporaryDirectory() as work:
    dry = Path(work)/'utan-emma.wav'
    subprocess.run([sys.executable,opening/'klipp.py','--without-emma',dry],check=True)
    bed = read(dry)
for a,b in [(119,172),(244,345)]:
    mix[sample(intro+a):sample(intro+b)] = bed[sample(a):sample(b)]
room_tone(mix[sample(R+380):sample(R+906)],sample)
echoes = [(0,1),(.031,.055),(.055,.032),(.077,.021),(.111,.012)]

def insert(x, frame, reflections, ramp=145):
    gain = np.linspace(0,1,ramp)
    x[:ramp] *= gain
    x[-ramp:] *= gain[::-1]
    for delay,level in reflections:
        i = sample(frame)+round(rate*delay)
        mix[i:i+len(x)] += level*x

# Reuse both Ingrid performances with the original level and reflections.
for n,start in [('06',464),('08',762)]:
    x = read(part/'roster'/f'{n}.wav').astype(float)
    x *= min(27852/max(abs(x)),3440/np.sqrt(np.mean(x*x)))
    insert(x,R+start,echoes)

mouth = {'4a':[], '4b':[]}
for section,start,a,b,target,keys in takes:
    x = source[round(a*rate):round(b*rate)].copy()
    assert len(x) == round(b*rate)-round(a*rate)
    x *= 32768*min(.83/max(abs(x)),target/np.sqrt(np.mean(x*x)))
    reflections = [(0,1),(.8/24,.062),(1.4/24,.039),(1.98/24,.024)] if section=='4a' else echoes
    insert(x,offset[section]+start,reflections)
    mouth[section].extend([start+int(key[:-1]),*poses[key[-1]]] for key in keys.split())
for rows in mouth.values():
    assert all(a[0]<b[0] for a,b in zip(rows,rows[1:]))

cues = [(intro+a,intro+b,t) for a,b,t in scene['subs'] if a in (86,173)]
cues += [(intro+a,intro+b,t) for a,b,t in [
    (122,165,'Sextiofyra kronor, Ingrid.'),
    (249,285,'Ja, men det var en investering.'),
    (303,341,'Det här är en princip.')]]
cues += [(R+a,R+b,t) for a,b,t in [
    (388,426,'Asså, var du tvungen att gilla'),
    (426,463,'hans svar på min kommentar?'),
    (486,518,'Nä, men när Majas kille skrev'),
    (518,561,'”Vad tråkigt att du känner så”.'),
    (573,602,'På eventet.'),
    (629,668,'När jag skrev att det var problematiskt'),
    (668,713,'att dom hade bokat fyra indieband'),
    (713,748,'och inte en enda tjej.')]]
cues += [(intro+lead+a,intro+lead+b,t) for a,b,t in edit['subs']
         if a+edit['sourceStart']==464 or a+edit['sourceStart']>=762]
cues.sort()
assert all(x[0]<x[1]<=y[0] for x,y in zip(cues,cues[1:]))
srt = '\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{t}\n' for i,(a,b,t) in enumerate(cues,1))
(here/'Pustervik.srt').write_text(srt)
script=(part/'manus.txt').read_text()
script=script.replace('Det var en investering.', 'Ja, men det var en investering.',1)
script=script.replace('När Majas kille skrev ”Tråkigt','Nä, men när Majas kille skrev ”Vad tråkigt',1)
(here/'manus.txt').write_text(script)
data = dict(edit, lead=lead, total=lead+edit['total'], exportName='Pustervik-Emma-1.mp4',
            voices=[v for v in scene['voices'] if v['who']=='I'], emmaMouth=mouth,
            subs=[[a-intro,b-intro,t] for a,b,t in cues])
(here/'tider.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
assert abs(len(mix)-sample(intro+data['total']))<=1
print('Peak',max(abs(mix))/32768)
assert np.max(np.abs(mix))<32767
with wave.open(str(here/'mix-pustervik.wav'),'wb') as w:
    w.setparams((1,2,rate,0,'NONE','NONE'))
    w.writeframes(np.rint(mix).astype('<i2').tobytes())
