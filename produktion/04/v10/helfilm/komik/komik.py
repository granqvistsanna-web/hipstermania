"""Bygg en fristående alternativ klippning av V10 Tajt. Tider i rutor vid 24 b/s."""
from pathlib import Path
import json, subprocess as sp, shutil, wave, sys
import numpy as np

D=Path(__file__).resolve().parent
W=D.parents[4]/'renders/komik10'
V=W.parent/'helfilm10'
B=W/'bas'
A=D.parent/'tajt/Toalettkon-v10-tajt-9x16.mp4'
OUT=D/'Toalettkon-komik.mp4'
SR=44100
def n(frame): return round(frame*SR/24)
def read(f): return json.loads(f.read_text())
def ff(*args): sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y',*args],check=True)
def source():
    B.mkdir(parents=True,exist_ok=True)
    for name in ['text.json','tid.json','original.json','mix.wav']:
        shutil.copyfile(V/'tajt'/name,B/name)
    assert len(read(B/'tid.json'))==5377 and read(B/'text.json')[23][:2]==[1705,1761]

# Källans gränser. Vid tillägg anger tredje värdet en bit av V10 eller av klubbens rumston.
edits=[(453,453,'troja',11),(2350,2350,'rum',7),(2898,2903,'',0),
       (4084,4088,'',0),(5072,5081,'',0),(5335,5335,'bord',10)]
def pos(f):
    return f+sum(size-(min(f,b)-a) for a,b,_,size in edits if a<=f)
total=pos(5377)
def tc(f):
    s,ms=divmod(round(f*1000/24),1000)
    return f'00:{s//60:02}:{s%60:02},{ms:03}'
def subs():
    cues=[]
    for i,(a,b,txt) in enumerate(read(B/'text.json'),1):
        if i==18:
            cues.extend([(pos(a),pos(1338),'Jag hade 86 likes.'),(pos(1343),pos(b),'Han hade en.')])
        else:
            cues.append((pos(a),pos(b)-(11 if i==4 else 7 if i==34 else 0),txt))
    assert len(cues)==91 and all(a<b<=c for (a,b,_),(c,_,_) in zip(cues,cues[1:]))
    (D/'Toalettkon-komik.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{txt}\n\n' for i,(a,b,txt) in enumerate(cues,1)))
    return cues

def wav(path):
    with wave.open(str(path)) as f:
        assert (f.getframerate(),f.getnchannels(),f.getsampwidth())==(SR,2,2)
        return np.frombuffer(f.readframes(f.getnframes()),'<i2').reshape(-1,2).astype('f')/32768
def mix():
    x,y=wav(B/'mix.wav'),wav(V/'mix.wav')
    assert len(x)==n(5377)
    # Dra undan sorlet i den bild där Emma precis har sagt att det är tyst.
    for a,b,c,d,ratio in [(3943,3949,3964,3971,.065),(4421,4425,4434,4440,.52)]:
        x[n(a):n(d)]*=np.interp(np.arange(n(a),n(d)),[n(f) for f in (a,b,c,d)],[1,ratio,ratio,1])[:,None]
    pieces=[]
    start=0
    for a,b,name,size in edits:
        pieces.append((x,start,a-start))
        if size:
            src,first={'troja':(y,470),'rum':(x,2283),'bord':(y,6167)}[name]
            pieces.append((src,first,size))
        start=b
    pieces.append((x,start,5377-start))
    z=np.zeros((n(total),2),dtype='f')
    at=0
    for src,first,count in pieces:
        lo,hi=n(at),n(at+count)
        l=350 if lo else 0
        r=350 if hi<len(z) else 0
        k=n(first)-l
        chunk=src[k:k+hi-lo+l+r].copy()
        if l: chunk[:2*l]*=np.sin(np.linspace(0,np.pi/2,2*l))[:,None]
        if r: chunk[-2*r:]*=np.cos(np.linspace(0,np.pi/2,2*r))[:,None]
        z[lo-l:hi+r]+=chunk
        at+=count
    assert at==total
    # Korta anslag med olika resonans för glasytan och aluminiumet.
    rng=np.random.default_rng(42)
    def tick(frame,freq,tau,peak,pan):
        t=np.arange(round(SR*.19))/SR
        ring=np.sin(2*np.pi*freq*t)+.47*np.sin(2*np.pi*freq*1.72*t)
        hit=(ring*np.exp(-t/tau)+rng.standard_normal(len(t))*.65*np.exp(-t/.003))
        hit*=np.minimum(1,t/.0007)
        hit*=10**(peak/20)/max(abs(hit))
        for ms,g in [(0,1),(24,.11),(57,.055)]:
            k=n(pos(frame))+round(ms*SR/1000)
            z[k:k+len(t)]+=hit[:,None]*g*np.array([1-pan,1+pan])
    tick(1777,815,.008,-19,0)
    tick(4425,1690,.029,-23,-.12)
    tick(4425.65,2280,.021,-25,.14)
    tick(4739,1690,.018,-28,.11)
    assert abs(z).max()<.99
    with wave.open(str(W/'mix.wav'),'wb') as w:
        w.setparams((2,2,SR,0,'NONE','NONE'))
        w.writeframes(np.rint(z*32768).astype('<i2').tobytes())
    print('Längd',tc(total),total,'rutor. Topp',round(float(abs(z).max()),3),flush=True)

if __name__=='__main__' and 'bas' in sys.argv:
    source()
    sys.exit()

def times(movie):
    info=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags:stream=width,height,avg_frame_rate','-of','json',movie]))
    video=info['streams'][0]
    assert (video['width'],video['height'],video['avg_frame_rate'])==(1080,1920,'24/1')
    packets=sorted((float(p['pts_time']),'K' in p['flags']) for p in info['packets'])
    assert all(abs(t-i/24)<.00001 for i,(t,_) in enumerate(packets)),movie
    return [i for i,(_,key) in enumerate(packets) if key]+[len(packets)]

def parts(src):
    # Bevara originalets kodade bildgrupper där ingen ändring gjorts.
    keys=times(src)
    ff('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_time','0.1',
       '-reset_timestamps','1',W/'bit%04d.mp4')
    def portion(a,b):
        assert 0<=a<=b<=keys[-1]
        for j,(lo,hi) in enumerate(zip(keys,keys[1:])):
            u,v=max(a,lo),min(b,hi)
            if u>=v:continue
            chunk=W/f'bit{j:04}.mp4'
            if (lo,hi)==(u,v):
                yield chunk
            else:
                dst=W/f'snitt{u}-{v}.mp4'
                ff('-i',chunk,'-vf',f'trim=start_frame={u-lo}:end_frame={v-lo},setpts=PTS-STARTPTS',
                   '-c:v','libx264','-preset','veryfast','-crf','15','-g','48','-threads','4',dst)
                assert times(dst)[-1]==v-u
                yield dst
    return portion

def build():
    source=V/'tajt/film-0-5377.mp4'
    if not source.exists(): source=A
    if source.exists():
        assert times(source)[-1]==5377
        return parts(source)
    # Mellanrenderingen fick en extra paus på nio rutor vid Facebook.
    old=parts(V/'tajt/film-0-5368.mp4')
    patch=V/'tajt/film-1619-1750.mp4'
    assert times(patch)[-1]==131
    def portion(a,b):
        if b<=1619:yield from old(a,b)
        elif a>=1750:yield from old(a-9,b-9)
        else:
            assert a<=1619 and b>=1750
            yield from old(a,1619)
            yield patch
            yield from old(1741,b-9)
    return portion

def assemble(portion):
    shots=[(453,477,'troja',35),(1288,1364,'likes',76),(2350,2405,'krydda',62),
           (2898,2903,'',0),(4084,4088,'',0),(4422,4438,'burkar',16),
           (5072,5081,'',0),(5335,5335,'bord',10)]
    files=[]
    start=0
    for a,b,name,size in shots:
        files.extend(portion(start,a))
        if name:
            file=W/(name+'.mp4')
            assert times(file)[-1]==size,(file,size)
            files.append(file)
        start=b
    files.extend(portion(start,5377))
    (W/'lista.txt').write_text(''.join(f"file '{f}'\n" for f in files))
    mux()

def mux():
    # Den två rutor långa skarven saknar B-bilder. Håll samma avkodningsfördröjning
    # som resten av x264-materialet och lämna presentationstiderna orörda.
    ff('-f','concat','-safe','0','-i',W/'lista.txt','-i',W/'mix.wav','-map','0:v','-map','1:a',
       '-c:v','copy','-bsf:v','setts=pts=PTS:dts=(N-2)*512:duration=512','-c:a','aac','-b:a','256k','-movie_timescale','352800','-metadata:s:a:0',
       'language=swe','-metadata','title=Toalettkön och Sejdeln • Komikprov','-movflags','+faststart',W/'komik.mp4')
    assert times(W/'komik.mp4')[-1]==total
    (W/'komik.mp4').replace(OUT)
    print(OUT.name,total,flush=True)

if __name__=='__main__':
    mix()
    subs()
    assemble(build())
