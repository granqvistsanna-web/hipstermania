"""Bygg 001 Tempo 10 utan att skriva i tidigare versioner."""
import sys,os,subprocess as sp,shutil,tempfile,concurrent.futures as cf
from pathlib import Path
import cv2 as cv
import numpy as np
import regi10

here=Path(__file__).resolve().parent
rig=here.parent/'Regi'
pub=here.parents[1]/'flow-001/Sejdeln'
prod=here.parents[4]
v9=prod/'001-TikTok-Tempo-v9-polerad.mp4'
v3=prod/'001-TikTok-Tempo-v3-polerad.mp4'
target=prod/'001-TikTok-Tempo-v10-polerad.mp4'
sys.path[:0]=[str(here),str(here.parent/'Ljus-v3'),str(pub)]
cv.setNumThreads(1)
d=Path(os.environ.get('TEMPO10') or tempfile.mkdtemp(prefix='hip001v10-')).resolve()
os.environ.update(TEMPO10=str(d),V3DIR=str(d),V4DIR=str(d),CHARACTER_LOOK='polished')
# Halvöppna intervall på klockan i v9. Klipp vid nyckelbilder.
shots=[(327,362),(390,430),(1997,2056),(2201,2273),(2273,2316),
       (2373,2439),(3248,3297),(3627,3675),(3698,3761),(3792,3840),(3840,3888),(3888,3927)]
clean=[(639,707),(769,803),(851,889),(1084,1152),(3297,3341),(2825,2921),(4146,4162)]
insert=3698
extra=54

def ff(*args):
    sp.run(['ffmpeg','-v','error','-y',*args],check=True)
def stage():
    import look
    if not look.f.revision10:regi10.install()
    return look

def part(pair):
    import render
    stage()
    render.part(pair)

def shoot():
    with cf.ProcessPoolExecutor(4) as pool:
        list(pool.map(part,shots))

def prepare():
    regi10.prepare(d)
    folder=d/'pub'
    folder.mkdir(exist_ok=True)
    subprocess=[sys.executable,'-B','-c',"import slut,sys;from pathlib import Path;slut.faces(Path(sys.argv[1]))",folder]
    sp.run(subprocess,cwd=pub,check=True)
    sp.run(['node',pub/'still.cjs','--sequence',folder,'--street'],check=True)
    sp.run([sys.executable,'-B','mix.py','--v10'],cwd=here.parent/'Effekter-v4',check=True)

if __name__=='__main__' and 'shoot' in sys.argv:
    shoot()

def encode(name,frames):
    cmd='ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 3 -crf 13 -preset veryfast -tune animation -g 48 -video_track_timescale 24000'.split()
    with sp.Popen(cmd+[d/name],stdin=sp.PIPE) as p:
        for im in frames:
            assert im.shape==(1920,1080,3)
            p.stdin.write(memoryview(im))
        p.stdin.close()
        assert p.wait()==0

def dialogue():
    l=stage()
    import json
    last=len(json.loads((d/'faces.json').read_text()))-extra
    f=l.f
    orig=l.ingrid
    idx=round(f.C[4054][0],4)
    start=l.typ.timeline[2634]
    # Första repliken använder originalets fonem. Tillfällig munserie till fyra korta ord.
    heights=[1.8,4,4.2,1.3,0,5,7,5,1.2,.3,2,4.4,2,3.8,4.6,2.1,1.1,4,5,4.3,3,1,0]
    for n in range(extra):
        l.ingrid=lambda im,j,*rest:orig(im,last+n,*rest)
        mouth=(0,5,0,0)
        if 1<=n<=16:
            mouth=f.f.lips[round(f.C[start+n-1][0],4)][1] or mouth
        if 24<=n<24+len(heights):
            t=n-24
            mouth=(heights[t],6 if t>=16 else 8.8,.56 if t<3 or 8<=t<15 else 0,.22)
        f.f.lips[idx]=('E',mouth)
        f.f.poses[idx,'E'][9:13]=[.99,-.48,max(0,1-abs(n-20)/2.5),-.7]
        z=l.frame(insert)
        if n<17:l.typ.cue[insert]=(111,'Ingrid.')
        elif 23<=n<51:l.typ.cue[insert]=(112,'Vi måste in nu.')
        if insert in l.typ.cue:
            l.typ.title(z,insert)
            del l.typ.cue[insert]
        yield z
    l.ingrid=orig

def end():
    l=stage()
    for q in range(4918,5053):
        yield l.typ.title(cv.imread(str(d/'pub'/f'pair{q-4918}.png')),q)
    for _ in range(12):yield np.zeros((1920,1080,3),np.uint8)

def shine():
    # Spegling på det borstade handtaget, låst till överkanten och den runda rosetten.
    l=stage()
    for q in range(2143,2157):
        z=l.frame(q)
        y,x=np.mgrid[810:1060,0:812].astype('f')
        t=(q-2143)/13
        axis=np.clip(x,86,649)
        edge=np.clip((93-np.hypot(x-axis,y-929))/5,0,1)
        u=x+.34*(y-924)-(-152+1080*t)
        profile=.39+.61*np.exp(-((y-862)/32)**2)
        band=(.35*np.exp(-(u/83)**2)+.18*np.exp(-((u+25)/18)**2)+.10*np.exp(-((u-114)/42)**2))*profile*edge
        ring=np.hypot(x-679,y-929)
        band+=.45*np.exp(-((ring-99)/4)**2)*np.exp(-((u-21)/70)**2)
        part=z[810:1060,:812]
        part[:]=np.clip(part+(np.float32([239,251,255])-part)*band[:,:,None]*np.sin(np.pi*t)**.55,0,255)
        yield z

def gig():
    l=stage()
    a=cv.imread(str(here/'Basisten.png'))
    # En stillbild med samma person som på elvan i 002.
    a=cv.resize(a,(1080,1920),interpolation=cv.INTER_LANCZOS4)
    for q in range(2452,2484):
        yield l.typ.title(a.copy(),q)

def insertions():
    for name,run in [('dialogue',dialogue),('stage',gig),('shine',shine),('pub',end)]:
        encode(name+'.mp4',run())
        print(name,flush=True)

def soundtrack():
    from scipy.io import wavfile
    from scipy.signal import butter,sosfilt
    l=stage()
    sm=l.typ.sm
    rate,y=wavfile.read(d/'mix.wav')
    assert rate==44100 and len(y)==sm(5065)
    v=np.load(d/'tempo/voice.npy',mmap_mode='r')
    bed=np.load(d/'tempo/bed.npy',mmap_mode='r')
    j=l.typ.timeline[insert]
    m=sm(extra)
    # Fortsätt lokalens sorl och tona ihop med exakt samma sampel vid nästa replik.
    a=bed[sm(j):sm(j)+m].copy()
    b=bed[sm(j)-m:sm(j)]
    u=np.clip(np.linspace(-1,2,m),0,1)[:,None]*np.pi/2
    new=(a*np.cos(u)+b*np.sin(u))*.66
    def add(x,offset,peak):
        z=x.astype('float64')
        z*=peak/np.max(np.abs(z))
        ramp=np.linspace(0,1,260)[:,None]
        z[:260]*=ramp
        z[-260:]*=ramp[::-1]
        new[sm(offset):sm(offset)+len(z)]+=z
    start=l.typ.timeline[2634]
    add(v[sm(start):sm(start+16)],1,.31)
    sr,temp=wavfile.read(here/'Emma-provisorisk.wav')
    assert sr==rate and temp.ndim==1
    temp=sosfilt(butter(2,[110,7600],fs=rate,btype='bandpass',output='sos'),temp)
    add(temp[:,None],24,.36)
    assert np.abs(new).max()<.94
    cut=sm(insert)
    result=np.vstack([y[:cut],np.round(new*32767).astype('int16'),y[cut:]])
    wavfile.write(d/'v10.wav',rate,result)
    cues=[(a,b,s) for n,a,b,s in l.typ.cues if b<=insert]
    cues+=[(insert,insert+17,'Ingrid.'),(insert+23,insert+51,'Vi måste in nu.')]
    cues+=[(a+extra,b+extra,s) for n,a,b,s in l.typ.cues if a>=insert]
    ms=l.typ.ms
    assert len(cues)==112 and all(a[1]<=b[0] for a,b in zip(cues,cues[1:]))
    (d/'joined.srt').write_text(''.join(f'{i}\n{ms(a)} --> {ms(b)}\n{s}\n\n' for i,(a,b,s) in enumerate(cues,1)))

def probe(movie,stream,fields):
    return sp.check_output(['ffprobe','-v','error','-select_streams',stream,
         '-show_entries',fields,'-of','csv=p=0',movie]).decode().splitlines()

def join():
    parts=[(a,b,d/f'p{a}.mp4') for a,b in shots]+[(a,b,v3) for a,b in clean]
    parts.extend([(2143,2157,d/'shine.mp4'),(2452,2484,d/'stage.mp4'),(4918,5065,d/'pub.mp4')])
    keys={int(row.split(',')[0])//1000 for row in probe(v9,'v','packet=pts,flags') if 'K' in row}
    queue=[]
    def cut(src,a,b):
        if a==b:return
        assert a<b
        file=d/f'cut{a}.mp4'
        # Oändrade GOP:er kopieras, också hela bildsekvensen efter vakten.
        if src==v9 and a in keys and b in keys:
            ff('-ss',str(a/24),'-i',src,'-map','0:v','-frames:v',str(b-a),'-c','copy',file)
        else:
            ff('-ss',str(a/24),'-i',src,'-map','0:v','-frames:v',str(b-a),'-c:v','libx264',
               '-preset','veryfast','-crf','12','-tune','animation','-video_track_timescale','24000',file)
        queue.append((file,b-a))
    pos=0
    for a,b,path in sorted(parts):
        cut(v9,pos,a)
        if a==insert:queue.append((d/'dialogue.mp4',extra))
        if path==v3:cut(path,a,b)
        else:queue.append((path,b-a))
        pos=b
    assert pos==5065 and sum(n for _,n in queue)==5119
    for file,n in queue:
        assert int(probe(file,'v','stream=nb_frames')[0])==n,(file,n)
    (d/'join.txt').write_text(''.join(f"file '{file.name}'\nduration {n/24:.9f}\n" for file,n in queue))
    ff('-f','concat','-safe','0','-i',d/'join.txt','-i',d/'v10.wav','-map','0:v','-map','1:a',
       '-c:v','copy','-video_track_timescale','24000','-c:a','aac','-b:a','256k','-movflags','+faststart',d/'joined.mp4')

def verify():
    import re
    from scipy.io import wavfile
    movie=d/'joined.mp4'
    assert sorted(map(int,probe(movie,'v','packet=pts')))==list(range(0,5119000,1000))
    def frame(t):
        h,m,s,ms=map(int,re.split('[:,]',t))
        return round((h*3600+m*60+s+ms/1000)*24)
    cues=[]
    for block in (d/'joined.srt').read_text().strip().split('\n\n'):
        n,t,*rows=block.splitlines()
        a,b=map(frame,t.split(' --> '))
        cues.append((a,b,'\n'.join(rows)))
    assert len(cues)==112
    sm=stage().typ.sm
    pcm=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',movie,'-vn','-f','f32le','-']),np.float32).reshape(-1,2)
    ref=wavfile.read(d/'v10.wav')[1].astype('f')
    assert abs(len(pcm)-len(ref))<1024
    corr=[]
    masks={}
    for i,(a,b,title) in enumerate(cues):
        x,y=pcm[sm(a):sm(b)],ref[sm(a):sm(b)]
        corr.append(float(np.sum(x*y)/np.sqrt(np.sum(x*x)*np.sum(y*y))))
        n=i+1 if i<80 else i-1 if i>=82 else 111+i-80
        l=stage()
        l.typ.cue[a]=(n,title)
        mask=l.typ.title(np.zeros((1920,1080,3),'uint8'),a)
        y,x=np.where(mask[:,:,1]>228)
        assert len(y)>0
        for q in range(a,b):masks[q]=(y,x)
    print('112 cues, minimum audio correlation',min(corr),flush=True)
    assert min(corr)>.94
    cap=cv.VideoCapture(str(movie))
    assert cap.get(3)==1080 and cap.get(4)==1920 and cap.get(5)==24
    low=[]
    for q in range(5119):
        ok,im=cap.read()
        assert ok,q
        if q in masks:
            y,x=masks[q]
            if np.mean(im[y,x,1]>173)<.98:low.append(q)
    assert not cap.read()[0] and not low,low[:10]
    print('5119 frames, 112 captions OK')

if __name__=='__main__' and 'shoot' not in sys.argv:
    print(d,flush=True)
    if '--prepared' not in sys.argv:
        prepare()
        shoot()
        soundtrack()
        insertions()
    join()
    verify()
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt','.mp4'):
            shutil.copyfile(d/('joined'+suffix),target.with_suffix(suffix))
        print(target)
