"""Accent and emphasis on isolated performances. No time shift in the mix."""
import json
import numpy as np
import parselmouth
from parselmouth.praat import call

# Time from the audible take in frames, then pitch offset in semitones.
contours = {
    9: [0,0,4,-.9,9,2.4,12,1.3,15,-1,19,1.9,23,-1,27,.5,30,-1.7,
        32,3.8,35,1.8,38,-2.1,41,-.8,45,1.2,49,-.7,53,-2,56,-2.5,59,0],
    14:[0,0,3,-.6,6,1.5,9,-.9,14,1.5,18,-1,24,1.6,26,.1,31,-1,
        37,2,40,-.8,46,1.1,50,-.8,54,1.5,57,-.9,61,1.8,64,.1,68,0],
    15:[0,0,5,1.4,8,-.4,14,-.7,18,1.7,22,-.8,28,1.1,33,-.5,
        37,1.3,41,-.8,45,.8,50,-1,56,1.7,60,-.8,63,1.2,68,0],
    18:[0,0,5,-.9,8,1.4,11,-.8,18,1.9,21,-.4,29,-.6,32,1,37,-.7,
        43,1,47,1.5,51,-.8,55,1.1,59,-.6,62,1.7,66,-.9,70,0],
    19:[0,0,4,-1,8,2,11,-1,15,1.1,19,2,23,-1,27,.6,32,-.8,36,1.6,
        39,-.9,43,1.4,46,1.9,48,-.4,53,1.1,56,-.9,60,1.1,63,-.9,66,2,
        70,.1,73,-1,78,0,91,0,94,-.8,98,1.9,102,-1,106,1.3,110,-.5,
        113,1.7,117,-.7,120,.8,124,1.8,127,-1,130,1.6,133,-.6,137,.7,
        142,-1,147,2.1,150,.7,154,-.9,157,1.5,161,-.8,165,0],
    20:[0,0,2,1.1,4,-1.5,6,-.4,9,2.2,12,-.9,15,0],
    21:[0,0,4,-.6,6,1.2,9,-.8,12,.5,15,-.7,18,0]
}

def direct(n,x):
    raw=parselmouth.Sound(x/32768.,sampling_frequency=44100)
    manip=call(raw,'To Manipulation',.005,105,420)
    tier=call(manip,'Extract pitch tier')
    pitch=call('Create PitchTier','accent',0.,raw.duration)
    curve=contours[n]
    for i in range(1,call(tier,'Get number of points')+1):
        t=call(tier,'Get time from index',i)
        step=np.interp(24*t,curve[::2],curve[1::2])
        call(pitch,'Add point',t,call(tier,'Get value at index',i)*2**(step/12))
    call([manip,pitch],'Replace pitch tier')
    if n==9:
        timing=call(manip,'Extract duration tier')
        for f,stretch in [(0,1),(24,1),(28,.87),(31,1),(33,1.28),(36,1),(39,.89),(42,1),(60,1)]:
            call(timing,'Add point',f/24,stretch)
        call([manip,timing],'Replace duration tier')
    out=call(manip,'Get resynthesis (overlap-add)').values[0]*32768
    out=np.pad(out,(0,max(0,len(x)-len(out))))[:len(x)]
    f=np.arange(len(x))*24/44100
    if n==9:
        # Put the stress on "inte", then drop the last syllable abruptly.
        out*=np.interp(f,[0,9,14,19,26,32,35,39,45,54,59],
                         [.94,1.08,.92,1.16,.9,1.34,1.32,.94,1.08,.92,.6])
    blend=np.minimum(1,np.minimum(f,f[::-1])*4)
    return x+(out-x)*blend

def redirect(source,v4,read,sample):
    """Replace only the dry signal and its four early reflections."""
    lines=json.loads((v4/'repliker.json').read_text())
    voices=json.loads((v4/'tider.json').read_text())['voices']
    result=source.astype(float)
    for n in (14,15,18,19,20,21):
        take=lines[n-1]['reuse'] or f'roster/{n:02}'
        x=read((v4/take).with_suffix('.wav')).astype(float)
        active=np.flatnonzero(abs(x)>max(.004*32768,.012*max(abs(x))))
        x=x[max(0,active[0]-round(.052*44100)):active[-1]+round(.089*44100)]
        ramp=np.linspace(0,1,135)
        x[:135]*=ramp
        x[-135:]*=ramp[::-1]
        x*=min(.85*32768/max(abs(x)),.105*32768/np.sqrt(np.mean(x*x)))
        delta=direct(n,x)-x
        start=sample(1068)+sample(voices[n-1]['f'])-sample(1113)
        for delay,gain in [(0,1),(.031,.055),(.055,.032),(.077,.021),(.111,.012)]:
            pos=start+round(delay*44100)
            result[pos:pos+len(delta)]+=delta*gain
    return result
