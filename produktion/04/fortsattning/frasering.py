"""Replace individual v4 performances on the original picture clock."""
from pathlib import Path
import json
import numpy as np
import parselmouth
from parselmouth.praat import call

# Time from the audible take in frames, then pitch offset in semitones.
contours = {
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
    21:[0,0,4,-.6,6,1.2,9,-.8,12,.5,15,-.7,18,0],
    # Keep the rise and fall on klev, tåget, där and säger. Leave
    # the last syllables of the admission unaccented.
    26:[0,0,4,.3,7,-.5,10,1.55,13,-.7,17,.4,21,0,24,-.6,27,1.45,31,-.85,
        35,0,46,0,48,-.4,50,1.2,52,-.55,56,.52,59,-.3,64,.1,67,0],
    27:[0,0,4,.75,7,-.5,10,1.45,13,-.65,17,.66,20,-.35,23,.5,26,-.46,
        28,1.06,31,-.65,34,.18,36,1.05,40,-.6,44,.3,47,0,55,0],
    # Pick up speed on "ändå", lean on the second vowel of Nordstan.
    # Let the pitch fall back on "med" rather than finish on a question.
    29:[0,0,3,.6,6,-.6,10,1.1,13,-.6,16,.7,19,-.4,22,1.25,25,-.6,
        28,.4,31,-.5,33,1.2,36,-.75,40,1.15,43,-.2,46,0,49,.7,
        54,-.2,57,.8,60,-.55,63,.7,67,0],
    31:[0,0,4,.85,7,-.5,10,0,12,-.64,15,1.35,18,.48,21,-.74,
        24,.16,29,0,34,.5,37,-.7,40,.8,42,-.3,44,.4,47,-.6,51,0],
    # Light pickup into the stress on köpte, a second rise on the
    # letter names. Leave room for Ingrid's immediate answer.
    33:[0,0,3,.6,5,-.4,8,-.6,10,1.55,12,-.32,16,0,18,.8,21,-.55,
        23,.08,25,1.15,27,-.55,30,-.3,32,1,34,.24,36,0]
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
    out=call(manip,'Get resynthesis (overlap-add)').values[0]*32768
    out=np.pad(out,(0,max(0,len(x)-len(out))))[:len(x)]
    f=np.arange(len(x))*24/44100
    blend=np.minimum(1,np.minimum(f,f[::-1])*4)
    return x+(out-x)*blend

def redirect(source,v4,read,sample):
    """Replace only the dry signal and its four early reflections."""
    lines=json.loads((v4/'repliker.json').read_text())
    voices=json.loads((v4/'tider.json').read_text())['voices']
    result=source.astype(float)
    # The short cut retains the original recording of the corridor, the
    # sneeze and the two breaths. Cancel the old dry voice and its echoes
    # sample for sample, including the half-sample rounding at K1068.
    roster=Path(__file__).parent/'roster'
    for n in (7,14,15,18,19,20,21,23,24,26,27,29,31,33):
        take=lines[n-1]['reuse'] or f'roster/{n:02}'
        x=read((v4/take).with_suffix('.wav')).astype(float)
        active=np.flatnonzero(abs(x)>max(.004*32768,.012*max(abs(x))))
        x=x[max(0,active[0]-round(.052*44100)):active[-1]+round(.089*44100)]
        ramp=np.linspace(0,1,135)
        x[:135]*=ramp
        x[-135:]*=ramp[::-1]
        x*=min(.85*32768/max(abs(x)),(.078 if n in (26,27,33) else .105)*32768/np.sqrt(np.mean(x*x)))
        frame=voices[n-1]['f']
        shift=0 if n==7 else sample(1068)-sample(1113)
        if n in (15,20):
            y=direct(n,x)
            start=sample(frame)+shift
        else:
            key='event' if n==7 else str(n)
            y=read(roster/f'emma2-{key}.wav').astype(float)
            if n in contours:
                y=direct(n,y)
            y*=min(.84*32768/max(abs(y)),{26:.093,27:.078,29:.099,31:.092,33:.083}.get(n,.105)*32768/np.sqrt(np.mean(y*y)))
            # The first half of 07 is now the separate quote on R483.
            start=sample(492) if n==7 else sample(frame)+shift
        for delay,gain in [(0,1),(.031,.055),(.055,.032),(.077,.021),(.111,.012)]:
            old=pos=start+round(delay*44100)
            if n not in (15,20):
                old=shift+round((frame/24+delay)*44100)
            result[old:old+len(x)]-=x*gain
            result[pos:pos+len(y)]+=y*gain
    return result
