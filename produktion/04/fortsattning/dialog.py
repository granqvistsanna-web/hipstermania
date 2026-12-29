"""Revised dialogue clock R. K remains the reference for acting and short-cut sound."""
import json
from frasering import redirect
import numpy as np
from pathlib import Path

here = Path(__file__).resolve().parent
cut = here.parent/'v4/kort'
# R and K at every change of pace. Unchanged sections play at 24 fps.
MAP = [(380,380),(464,436),(483,459),(570,492),(762,684),(860,714),(906,777),
       (1038,909),(1080,963),(1100,980),(1109,985),(1220,989),(1224,991),
       (1465,1232),(1466,1305)]

def revised(k):
    if 1233<=k<1305:return 1466
    for (r0,k0),(r1,k1) in zip(MAP,MAP[1:]):
        if k0<=k<k1:
            return r0+round((k-k0)*(r1-r0)/(k1-k0))
    return k+161 if k>=1305 else k

def room_tone(wav,sample):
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
        section[split:split+overlap]+=tail[:overlap]
        section[split+overlap:]=tail[overlap:]
    bed(380,570,380,492)
    wav[at(570):at(762)]=hall[sample(492):sample(684)]
    bed(762,906,684,777)
    if len(wav)>=at(1224):
        bed(1038,1224,909-792,991-792)
    return hall

def dialogue(end,read,sample):
    source = redirect(read(cut/'mix.wav'),cut.parent,read,sample)
    wav = np.zeros(sample(revised(end)-380))
    cues = json.loads((cut/'tider.json').read_text())['subs']
    hall=room_tone(wav,sample)
    def at(r):return sample(r-380)
    wav[at(570):at(762)]=source[sample(492):sample(684)]
    wav[at(906):at(1038)]=source[sample(777):sample(909)]
    # The source hall loops after 35 seconds with a two-second overlap.
    loop=len(hall)-2*44100
    # Round on the destination clock. A half-sample boundary can change
    # the length by one sample when the new dialogue offsets the cut.
    # K1233–1304 are out. Crossfade the remaining glance through room
    # tone, removing the last reflection of the discarded answer.
    tail=np.concatenate([source[sample(991):sample(1233)],source[sample(1305):sample(end)]])
    edge=sample(1233)-sample(991)
    fade=sample(2)
    room=hall[sample(1231)-loop:sample(1231)-loop+5*fade]
    fadeout=np.interp(np.arange(len(room)),[0,fade,4*fade,5*fade],[0,1,1,0])
    section=tail[edge-fade:edge-fade+len(room)]
    section[:]=section*(1-fadeout)+room*fadeout
    size=len(wav)-at(1224)
    assert abs(size-len(tail))<=1
    wav[at(1224):]=np.pad(tail[:size],(0,max(0,size-len(tail))),mode='edge')
    subs=[[revised(a),revised(b),text] for a,b,text in cues if 777<=a<909 or 991<=a<1233 or 1305<=a<end or 531<=a<684]
    subs.append([572,609,'På eventet.'])
    lines={}
    def mix_take(x,start,gain=1):
        x*=gain*min(27852/max(abs(x)),3440/np.sqrt(np.mean(x*x)))
        ramp=np.linspace(0,1,145)
        x[:145]*=ramp
        x[-145:]*=ramp[::-1]
        for delay,level in [(0,1),(.031,.055),(.055,.032),(.077,.021),(.111,.012)]:
            i=at(start)+round(44100*delay)
            wav[i:i+len(x)]+=x*level

    # Leave room for the look before the sigh. Preserve the same corridor
    # reflections as the spoken takes and let the exhale die away naturally.
    mix_take(read(here/'roster/suck.wav')[:sample(30)].astype(float),870,.37)
    # The gag builds into the tongue contact at K1389–1393.
    mix_take(read(here/'roster/krak.wav').astype(float),revised(1384),.78)
    mix_take(read(here/'roster/emma2-likes.wav').astype(float),1038)
    subs.extend([[1038,1080,'Jag hade 86 likes'],[1080,1110,'och han hade en.'],
                 [1120,1177,'Från dig, min bästa kompis.'],[1186,1224,'Blir inte det weird?']])
    for n,start in enumerate([380,464,483,762],5):
        path=here/'roster'/f'emma2-{n:02}' if n in (5,7) else here/'roster'/f'{n:02}'
        x=read(path.with_suffix('.wav')).astype(float)
        text=''.join(json.loads(path.with_suffix('.json').read_text())['characters'])
        lines[n]=text
        mix_take(x,start)
        stop={5:463,7:567}.get(n,start+round(len(x)*24/44100))
        if n==8:
            first,second=text.split('. ',1)
            subs.extend([[start,812,first+'.'],[812,stop,second]])
        else:subs.append([start,stop,text])
    script=(cut/'manus.txt').read_text()
    old=json.loads((cut.parent/'repliker.json').read_text())
    script=script.replace('EMMA\n\n'+old[8]['text'],'Emma suckar irriterat.',1)
    lines[11]='Jag hade 86 likes och han hade en. Från dig, min bästa kompis. Blir inte det weird?'
    lines[7]+=' '+old[6]['text'].split('. ',1)[1]
    for n,line in lines.items():
        script=script.replace(old[n-1]['text'],line,1)
    script=script.replace('EMMA\n\nExakt så sa han.\n\nINGRID\n\nJag satt ju mellan er.\n\n','')
    (here/'manus.txt').write_text(script.replace('två burkar Mariestads','två burkar SLOTS Pilsner').replace('En Mariestads i varje hand.', 'En SLOTS i varje hand.'))
    return np.rint(wav).clip(-32768,32767).astype('<i2'),sorted(subs)
