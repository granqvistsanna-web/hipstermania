"""Revised dialogue clock R. K remains the reference for acting and short-cut sound."""
import json
import numpy as np
from pathlib import Path

here = Path(__file__).resolve().parent
cut = here.parent/'v4/kort'
# R and K at every change of pace. Unchanged sections play at 24 fps.
MAP = [(380,380),(464,436),(483,459),(570,492),(762,684),(860,714),(926,777)]

def revised(k):
    for (r0,k0),(r1,k1) in zip(MAP,MAP[1:]):
        if k0<=k<k1:
            return r0+round((k-k0)*(r1-r0)/(k1-k0))
    return k+149 if k>=777 else k

def dialogue(end,read,sample):
    source = read(cut/'mix.wav')
    wav = np.zeros(sample(revised(end)-380))
    cues = json.loads((cut/'tider.json').read_text())['subs']
    # Match the underlying corridor recording across both punch-ins.
    import wave
    with wave.open(str(here.parents[2]/'scenes/film/korridor.wav')) as w:
        hall=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).mean(axis=1)
    hall=np.interp(np.arange(0,len(hall),48000/44100),np.arange(len(hall)),hall)
    hall*=32768*.012/np.sqrt(np.mean(hall**2))
    def at(r):return sample(r-380)
    def bed(a,b,ka,kb):
        size=at(b)-at(a)
        overlap=sample(16)
        split=(size-overlap)//2
        u=np.linspace(0,np.pi/2,overlap)
        section=wav[at(a):at(b)]
        section[:split+overlap]=hall[sample(ka):sample(ka)+split+overlap]
        section[split:split+overlap]*=np.cos(u)
        tail=hall[sample(kb)-(size-split):sample(kb)].copy()
        tail[:overlap]*=np.sin(u)
        section[split:]+=tail
    bed(380,570,380,492)
    wav[at(570):at(762)]=source[sample(492):sample(684)]
    bed(762,926,684,777)
    wav[at(926):]=source[sample(777):sample(end)]
    subs=[[revised(a),revised(b),text] for a,b,text in cues if 777<=a<end or 531<=a<684]
    subs.append([572,609,'På eventet.'])
    lines={}
    for n,start in enumerate([380,464,483,762,860],5):
        path=here/'roster'/f'{n:02}'
        x=read(path.with_suffix('.wav')).astype(float)
        text=''.join(json.loads(path.with_suffix('.json').read_text())['characters'])
        lines[n]=text
        x*=min(27852/max(abs(x)),3440/np.sqrt(np.mean(x*x)))
        ramp=np.linspace(0,1,145)
        x[:145]*=ramp
        x[-145:]*=ramp[::-1]
        for delay,gain in [(0,1),(.031,.055),(.055,.032),(.077,.021),(.111,.012)]:
            i=at(start)+round(44100*delay)
            wav[i:i+len(x)]+=x*gain
        stop=start+round(len(x)*24/44100)
        if n==8:
            first,second=text.split('. ',1)
            subs.extend([[start,812,first+'.'],[812,stop,second]])
        else:subs.append([start,min(stop,463) if n==5 else stop,text])
    script=(cut/'manus.txt').read_text()
    old=json.loads((cut.parent/'repliker.json').read_text())
    lines[7]+=' '+old[6]['text'].split('. ',1)[1]
    for n,line in lines.items():
        script=script.replace(old[n-1]['text'],line,1)
    (here/'manus.txt').write_text(script.replace('två burkar Mariestads','två burkar SLOTS Pilsner').replace('En Mariestads i varje hand.', 'En SLOTS i varje hand.'))
    return np.rint(wav).clip(-32768,32767).astype('<i2'),sorted(subs)
