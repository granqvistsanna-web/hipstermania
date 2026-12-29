"""K is the short cut clock. Endpoints in PASSES are inclusive."""
from pathlib import Path
import json
import wave
import numpy as np
from dialog import MAP, dialogue, revised

here = Path(__file__).resolve().parent
cut = here.parent/'v4/kort'
PASSES = [('4B-01', 'Vadå?', 380, 458), ('4B-02', 'På eventet', 459, 683),
          ('4B-03', 'Ironiskt', 684, 776), ('4B-04', 'Det jättelånga', 777, 908),
          ('4B-05', 'Han hade en', 909, 1067), ('4B-06', 'Mobilen och Folkpartiet', 1068, 1232),
          ('4B-07', 'Socialliberal', 1233, 1413), ('4B-08', 'Skolan och ärmen', 1414, 1695),
          ('4B-09', 'Hur ligger dom ens?', 1696, 1904), ('4B-10', 'Centralen', 1905, 2087),
          ('4B-11', 'Där stod han', 2088, 2256), ('4B-12', 'I augusti', 2257, 2481),
          ('4B-13', 'Du följde ju med in', 2482, 2665),
          ('4B-14', 'Kön tar ett steg', 2666, 2717), ('4C-01', 'Hjärtat', 2718, 2784)]
rate = 44100
def sample(f):
    return round(f*rate/24)

def read(file):
    with wave.open(str(file)) as w:
        assert w.getsampwidth() == 2 and w.getframerate() == rate and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), '<i2')

def stamp(f):
    seconds, ms = divmod(round(f*1000/24), 1000)
    return f'00:{seconds//60:02}:{seconds%60:02},{ms:03}'

def assemble(passes):
    first, end = passes[0][2], passes[-1][3]+1
    assert first == 380 and all(a[3]+1 == b[2] for a,b in zip(passes,passes[1:]))
    start = first-12
    # Carry the last half second of the toast under the blend. The old
    # opening's can effects run to K379.44. Use clean hall sound instead.
    lead = read(here.parent/'4a/mix.wav')[sample(502):sample(514)]
    voice, cues = dialogue(min(end,2718),read,sample)
    with wave.open(str(here.parents[2]/'scenes/film/korridor.wav')) as w:
        assert w.getframerate() == 48000 and w.getnchannels() == 2
        room = np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).mean(axis=1)
    room = np.interp(np.arange(0,len(room),48000/rate),np.arange(len(room)),room)
    room *= 32768*.012/np.sqrt(np.mean(room**2))
    t = np.linspace(0,1,len(lead))
    angle = np.clip((t-.18)/.5,0,1)*np.pi/2
    tail = np.cos(angle)*lead + np.sin(angle)*room[sample(start):sample(first)]
    mix = np.concatenate([np.rint(tail).astype('<i2'), voice])
    # The 52-frame step uses the first 52 of v5's 67 pause frames.
    # Preserve the whole hesitation, then cut five frames before knock one.
    clock = list(MAP)
    def position(k):
        return revised(k)-start if k<=2718 else revised(2718)-start+round((k-2718)*89/67)
    if end>2718:
        assert end==2785
        v5=here.parent/'v5'
        before,line,reply=json.loads((v5/'tider.json').read_text())['lines'][15:18]
        a,b=before['end']+52,reply['f']-11-5
        assert (a,line['f'],line['end'],b)==(2357,2372,2430,2446)
        clock.extend([(position(k)+start,k) for k in (2718,end)])
        offset=position(2718)+start-a
        cues.append([line['f']+offset,line['end']+offset,line['text']])
        audio=read(v5/'mix.wav')[sample(b)-(sample(position(end))-len(mix)):sample(b)].copy()
        # The old room fades over 400 samples at the short edit.
        audio[:400]=np.rint(audio[:400]*np.linspace(0,1,400))
        mix=np.concatenate([mix,audio])
    assert len(mix) == sample(position(end))
    with wave.open(str(here/'mix.wav'),'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(mix.tobytes())
    # The original take contains a silent lead-in. Do not reveal
    # Ingrid's reply before the audible n at K2409.
    subs = [[(revised(2409) if a==revised(2386) and text=='Nej.' else a)-start,
             b-start,text] for a,b,text in cues]
    assert all(0<=a<b<=position(end) for a,b,_ in subs)
    clips = [['Med skarven från skålen',0,position(end)]]+[
        [ident+' · '+name,position(a),position(b+1)] for ident,name,a,b in passes]
    data = dict(exportName='Toalettkon-'+passes[-1][0]+'.mp4', total=position(end), sourceStart=start, retime=clock, voices=[], subs=subs, passes=clips)
    (here/'tider.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    (here/'Toalettkon.srt').write_text('\n'.join(
        f'{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n' for i,(a,b,text) in enumerate(subs,1)))

if __name__ == '__main__':
    assemble(PASSES)
