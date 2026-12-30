"""Ljudläggning från V11c:s egna tagningar, rum och effekter, 44,1 kHz stereo."""
import math, json, re, subprocess as sp
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter,sosfilt,lfilter
from edit import HERE,FILM,ROOT,SRC,WORK,RATE,FPS,CUTS,source,from_source,END,master,sample,at,frames,read,file

def db(n):return 10**(n/20)
def level(x):return 20*np.log10(1.e-9+np.abs(x))
def read_pcm(path):
    sr,x=wavfile.read(path)
    assert sr==RATE and x.dtype==np.int16
    return x.astype('f')/32768
def decode(path,ch=1):
    raw=sp.check_output(['ffmpeg','-v','error','-i',path,'-ac',str(ch),'-ar',str(RATE),'-f','f32le','-'])
    return np.frombuffer(raw,'<f4').copy().reshape(-1,ch).squeeze()
def band(x,lo,hi=None):
    spec=lo if hi is None else [lo,hi]
    return sosfilt(butter(2,spec,btype='highpass' if hi is None else 'bandpass',fs=RATE,output='sos'),x,axis=0).astype('f')
def edge(x,attack,release):
    # Halva cosinusfönster lämnar själva transienten på ursprunglig ruta.
    for arr,n in ((x,attack),(x[::-1],release)):
        n=min(n,len(arr))
        if n:arr[:n]*=np.sin(np.linspace(0,np.pi/2,n,dtype='f')).reshape((n,)+(1,)*(x.ndim-1))**2
    return x
def power(x,window):
    return np.sqrt(np.maximum(1e-10,uniform_filter1d(x*x,window,axis=0)))
def norm(x,target):return x*(db(target)/max(x.std(),.000001))
def envelope(length,points):
    return np.interp(np.arange(length,dtype='f'),[x for x,v in points],[v for x,v in points]).astype('f')
def loop(x,count,phase,overlap):
    y=x.copy()
    t=np.linspace(0,np.pi/2,overlap,dtype='f')
    y[:overlap]=np.sin(t)*x[:overlap]+np.cos(t)*x[-overlap:]
    return np.resize(np.roll(y[:-overlap],-phase),count)

# Behåll orden och tempot, jämna ut nivåskillnader mellan olika inspelningstillfällen.
def dry_voice(tag):
    for folder in ('mesh/repliker','spel/repliker','repliker'):
        path=next((HERE.parent/folder).glob(tag+'-*.wav'),None)
        if path:return read_pcm(path),path
    raise FileNotFoundError(tag)
def dialogue(y,gain,tag):
    voice=band(y*gain,69 if tag in ('41','48') else 81)
    # Jämna bara ut de starkaste s-ljuden. Behåll konsonanterna i telefonhögtalare.
    hiss=band(voice,5300)
    s=power(hiss,400)
    ratio=s/(power(voice,640)+.0001)
    reduce=uniform_filter1d(np.clip((s-.023)*5.8,0,.28)*np.clip((ratio-.26)*2,0,1),410)
    voice-=hiss*reduce
    env=power(voice,round(RATE*.078))
    gain=np.clip((.118/np.maximum(env,.006))**.21,.72,1.035)
    return edge(voice*uniform_filter1d(gain,1410),145,165)
def lay(stem,clip,pos,pan=0,wet=.92):
    assert clip.ndim==1
    dull=band(clip,135,5350)
    for ch,side in enumerate((-1,1)):
        for ms,g in ((0,1),(24+3*side,.066),(49-4*side,.043),(81+6*side,.024),(137-9*side,.013)):
            offset=pos+round(RATE*ms/1000)
            z=(clip*(1+pan*side) if ms==0 else dull*wet*(1-pan*side))
            stop=min(len(z),len(stem)-offset)
            if stop>0:stem[offset:offset+stop,ch]+=g*z[:stop]

def voices(total,ref):
    sound=np.zeros((total,2),'f')
    edits=read('klipp')
    record=[]
    # Elin och vakten finns på stereomaster. Den korta tystnaden i 22a är Ingrids harkling.
    for a,b,tag,*_ in edits:
        offset=sample(from_source(a))
        orig=ref[sample(a):sample(b)]
        if tag=='Duo':
            if a<source(3580)or source(3749)<=a<source(4161)or a>=source(5209):continue
            y=band(orig,68)
            if a==source(5122):y=y[:sample(38)]
            # Låt befintlig rumsreflex klinga ut. Sänk sorlet mellan ord.
            env=power(y.mean(axis=1),2600)
            activity=uniform_filter1d(np.clip((env-.018)*23,0,1),2100)
            y*=((.41+.59*activity)*db(-.55 if a==source(3580)else -.34))[:,None]
            edge(y,360,760)
            sound[offset:offset+len(y)]+=y
            continue
        if not tag[0].isdigit():continue
        raw,path=dry_voice(tag)
        x=orig[:len(raw)].mean(axis=1)
        raw=raw[:len(x)]
        gain=float(np.dot(x,raw)/max(np.dot(raw,raw),1e-5))
        if not .25<gain<5:raise ValueError((path,gain))
        y=dialogue(raw,gain,tag)
        if tag=='52':y[:sample(20)]*=envelope(sample(20),[(0,1.52),(sample(10),1.52),(sample(19),1)])
        # Givna tagningar tillsammans med deras pauser, även det korta "Ja".
        pan=0 if tag in ('41','48') else (-.014 if 'Emma' in path.name else .014)
        lay(sound,y,offset,pan,.41 if a>=source(5168)else 1)
        record.append(dict(id=tag,clip=str(path.relative_to(ROOT)),gain=round(gain,3),start=offset,samples=len(y)))
    assert len(record)==66
    (WORK/'tagningar.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
    return sound

def room(total,ref):
    stem=np.zeros((total,2),'f')
    hall=band(decode(ROOT/'scenes/film/korridor.wav'),132,6100)
    # Samma dova musik som redan ligger genom väggen i V11c.
    muffled=band(decode(next((HERE.parents[1]/'v9/regi').glob('music-*.wav'))),48,181)
    n=at(5184)
    vol=envelope(n,[(at(k),db(v)) for k,v in [
        (0,2.4),(133,2.4),(179,.45),(1500,.45),(1586,1.1),(1620,.45),(2363,0),(2407,-1),(2863,0),(2907,-2.5),(2998,-3.8),(3176,-2.4),
        (3226,-1.7),(3262,-4),(3305,-5.7),(3336,-7.2),(3360,-3),(3509,-.7),
        (3722,-.7),(3754,-3),(3810,-1.3),(3916,-.6),(3970,-3),(4024,-6),(4099,-2),
        (4142,-3.2),(4460,-2.4),(4522,-2.1),(4560,-1),(5158,0),(5184,-26)]])
    bass=loop(norm(muffled,-37.4),n,8271,RATE)
    for ch,phase in enumerate((0,11*RATE)):
        murmur=loop(norm(hall,-39.2),n,phase,RATE)
        stem[:n,ch]=(murmur+bass)*vol
    # Öppningen är en sammanhängande stereoåkning från gatan, in genom
    # dörren. Gör övergången till korridorsljudet först när vi är inne.
    a,b=at(98),at(133)
    u=np.linspace(0,np.pi/2,b-a,dtype='f')[:,None]
    stem[:a]=ref[:a]
    stem[a:b]=np.cos(u)*ref[a:b]+np.sin(u)*stem[a:b]
    # Dörren går igen. Stegen fortsätter ute. Ringningen öppnar sista bilden.
    street=decode(FILM/'tajt/roster/Sejdeln-miljo.flac')
    road=band(decode(FILM/'acting/music-8s-5da38b4dc59f.wav',2),88,7800)
    offset=at(5165)
    y=edge(street[:-round(RATE*.60)].copy(),1350,round(RATE*.51))
    stem[offset:offset+len(y)]+=y[:,None]*db(-2.2)
    a,b=at(5164),at(5312)
    stem[a:b]+=edge(norm(road[:b-a],-38.8),4600,5900)
    # Förläng samma sorl runt den sista blicken.
    pub=street[-RATE*4:-RATE]
    start=offset+len(y)-round(RATE*.51)
    tail=loop(pub,total-start,RATE,6000)
    stem[start:]+=edge(tail,round(RATE*.51),0)[:,None]*db(-2.2)
    return stem

def effects(total,ref):
    stem=np.zeros((total,2),'f')
    # Korta delar av den tidigare stereomixen där originalrekvisitan redan hörs.
    def keep(a,b,dbgain,lo=145,left=1320,right=1660):
        y=band(ref[sample(source(a)):sample(source(b))],lo)
        y=edge(y,left,right)
        j=at(a)
        stem[j:j+len(y)]+=db(dbgain)*y
    keep(470,507,-.8,280)
    keep(535,550,-.7,240)
    keep(1645,1657,.1,360)
    # Bara den mjukare andra knackningen. Knogen landar i bild 2452.
    keep(2451,2457,-4.2,110,1024,1800)
    keep(2878,2901,-3.2,80)
    keep(3750,3798,-.25,220)
    keep(4019,4040,-1.2,240)
    lid=band(decode(FILM/'finish/music-5s-f6faf4944077.wav'),215,11800)
    door=band(decode(FILM/'finish/music-5s-06adaf4d3c14.wav'),78,8400)
    card=band(decode(FILM/'acting/music-5s-4b78dde1b6ba.wav'),240,11400)
    boots=band(decode(FILM/'acting/music-5s-bf130d886ca9.wav'),76,7200)
    def cue(effect,time,frame,peak,pan=0,speed=1,before=.062,after=.192,tick=None):
        p=round(before*RATE)
        t=np.arange(-p,round(after*RATE))
        data=np.interp(RATE*time+t*speed,np.arange(len(effect)),effect).astype('f')
        edge(data,round(p*.68),min(round(after*RATE*.62),2300))
        data*=db(peak)/max(abs(data).max(),1.e-6)
        start=at(frame) if tick is None else sample(tick)
        lay(stem,data,start-p,pan,1.35)
    cue(lid,3.126,233,-25,-.11,1.04)
    cue(lid,.315,444,-24,.06,.94)
    # Små skiftningar i material och styrka mellan slagen på dörren.
    wood=band(ref[sample(source(2880)):sample(source(2899))].mean(axis=1),85,6900)
    cue(wood,.082,2633,-11.2,.15,1.065,after=.212)
    # Ta fram anslaget över sista stavelsen i ”lina” på små högtalare.
    cue(band(wood,180,1850),.082,2633,-12.1,.15,1.065,before=.036,after=.122)
    cue(wood,.50,2641,-12.7,.15,.955,after=.226)
    # Tryck och fjäderretur i den nya halva sekunden.
    for j in (0,9):
        cue(door,.85,None,-20.4+j*.14,.12,1+j*.012,.065,.114,master(3335)+j)
        cue(door,.61,None,-24.3,.12,.95+j*.015,.038,.12,master(3335)+3+j)
    cue(card,1.415,3599,-27,-.11,1.18)
    cue(card,.636,3641,-25,.07,1.21)
    cue(lid,3.126,3689,-23,-.04,.92)
    # Fingrarna tar över vikten, även när de inte skålar.
    cue(lid,.315,4816,-31,-.02,.81,after=.135)
    cue(card,3.71,3937,-21,.16,.87)
    cue(card,1.41,3973,-27,.15,1.03)
    for t,i,v,p,s in [(1.055,4113,-23,.2,1.1),(.18,4119,-18,-.16,.94),
                      (3.90,4125,-19,.14,1.12),(2.82,4131,-16,-.08,.91),
                      (1.055,4146,-24,-.11,.81),(.18,4157,-20,-.17,1.17)]:
        cue(boots,t,i,v,p,s,.121,.24)
    return stem

def loudness(x):
    out=sp.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(RATE),'-ac','2','-i','-',
        '-af','ebur128=peak=true:framelog=verbose','-f','null','-'],input=x.astype('<f4',copy=False).tobytes(),
        stderr=sp.PIPE,check=True)
    s=out.stderr.decode().split('Summary:')[-1]
    return {k:float(re.search(k+r':\s+([-0-9.]+)',s).group(1)) for k in ('I','LRA','Peak')}

def limit(x):
    # Samma förstärkning i båda kanalerna. Sex millisekunders framförhållning.
    peak=maximum_filter1d(np.max(np.abs(x),axis=1),529)
    # Snabb attack, mjuk utdragning. Ingen normalisering av enskilda ord.
    g=np.minimum(1,db(-1.85)/np.maximum(peak,1.e-6))
    hold=maximum_filter1d(1-g,2049,origin=1024)
    reduction=uniform_filter1d(hold,417)
    return x*(1-reduction[:,None])

def splice(stem,cut,fade):
    parts=[];t=0
    for a,b in CUTS[cut]:
        part=stem[at(a):at(b)].copy()
        size=sample(t+master(b)-master(a))-sample(t)
        if size!=len(part):part=np.pad(part,((0,1),(0,0)))[:size]
        if fade:edge(part,fade,fade)
        parts.append(part)
        t+=master(b)-master(a)
    return np.concatenate(parts)

def mix():
    ref=read_pcm(SRC/'mix.wav')
    assert ref.shape==(sample(5523),2)
    total=at(END)
    direct=voices(total,ref)
    props=effects(total,ref)
    location=room(total,ref)
    del ref
    meter={}
    for cut in CUTS:
        main=splice(direct,cut,145)
        fx=splice(props,cut,830)
        bed=splice(location,cut,0)
        # Fejda mellan två ställen i samma rum utan att dra ned rösten.
        t=0
        for a,b in CUTS[cut][:-1]:
            t+=master(b)-master(a)
            lo=sample(t)-2110;hi=sample(t)+2110
            x=location[at(b)-2110:at(b)+2110]
            c=CUTS[cut][CUTS[cut].index((a,b))+1][0]
            y=location[at(c)-2110:at(c)+2110]
            weights=np.linspace(0,np.pi/2,hi-lo,dtype='f')[:,None]
            bed[lo:hi]=x*np.cos(weights)+y*np.sin(weights)
        x=main+fx+bed
        edge(x,820,32000 if cut=='Helfilm'else 6500)
        del main,fx,bed
        assert x.shape==(sample(frames(cut)),2)and np.isfinite(x).all()
        before=loudness(x)
        gain=-16.1-before['I']
        for repeat in range(3):
            y=limit(x*db(gain))
            after=loudness(y)
            if abs(after['I']+16.1)<=.12:break
            gain+=-16.1-after['I']
        print(cut,before,after,flush=True)
        if after['Peak']>-1.25:raise ValueError(after)
        wavfile.write(WORK/(cut+'.wav'),RATE,np.rint(y*32767).astype('<i2'))
        meter[cut]=dict(foere=before,efter=after,gain=gain)
    (WORK/'mix.json').write_text(json.dumps(meter,indent=2))
if __name__=='__main__':mix()
