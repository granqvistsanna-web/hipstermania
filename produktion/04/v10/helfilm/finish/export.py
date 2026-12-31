"""Mux och kontroll av bild, ljud, text och svarta rutor. Behåll föregående film tills alla prov passerat."""
import json
from pathlib import Path
import subprocess as sp
import sys
import motion
import numpy as np
from PIL import Image,ImageDraw

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
sys.argv.append('--tajt')
import export as v10

work=here.parents[4]/'renders/finish10'
work.mkdir(exist_ok=True,parents=True)
name='Toalettkon-Finish-9x16.mp4'
title='Finish'
N=5377
sample=[944,953,1437,1441,1445,1450,1631,1984,2976,2996,2999,3017,3191,4087,5280,5281,28,80,120,181,244,245,283,305,329,390,508,544,615,713,861,863,899,900,904,913,964,977,978,
        991,1224,1285,1286,1380,1420,1466,1512,1615,1665,1755,1766,1772,1779,1789,1989,2013,2084,
        2198,2290,2340,2417,2495,2555,2633,2832,2971,2989,3010,3048,3218,3296,3415,3499,
        3624,3670,3733,3739,3798,3849,3884,3942,3991,4004,4007,4024,4036,4048,4065,4077,4086,4096,
        4106,4202,4238,4284,4419,4422,4434,4438,4445,4524,4630,4711,4724,4733,4749,4759,4884,5033,
        5081,5099,5101,5104,5114,5119,5120,5134,5180,5240,5254,5255,5294,5332,5352,5364]
def stamp(f):
    m,ms=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{ms//1000:02},{ms%1000:03}'

def check_video(path,cues):
    # Kontrollera varje textruta där den ska ligga, även när scenen byts mitt i meningen.
    y=np.zeros(N,dtype=int)
    for a,b,_,pos in cues:
        assert 0<=a<b<=N and not y[a:b].any()
        y[a:b]=round(pos/6)
    w,h=180,320
    samples=sorted(set(sample+[(a+b)//2 for a,b,_,_ in cues]))
    black,missing,still=[],[],[]
    gallery=Image.new('RGB',(8*w,5*(h+20)))
    draw=ImageDraw.Draw(gallery)
    last=None
    diffs=np.zeros(N)
    with sp.Popen(['ffmpeg','-nostdin','-v','error','-xerror','-threads','4','-i',path,
                   '-an','-vf',f'scale={w}:{h}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
        for i in range(N):
            px=np.frombuffer(p.stdout.read(w*h*3),np.uint8).reshape(h,w,3)
            if px.max()<20:black.append(i)
            if y[i]:
                crop=px[max(0,y[i]-22):y[i]+22,8:-8]
                if (crop[:,:,1]>167).sum()<9:missing.append(i)
            if last is not None:
                if np.array_equal(last,px):still.append(i)
                d=np.abs(px[:,:,1].astype('int16')-last[:,:,1])
                for center in y[i-1:i+1]:
                    if center:d[center-22:center+22]=0
                diffs[i]=np.maximum(d-8,0).mean()
            last=px
            if i in samples:
                j=samples.index(i)%40
                if j==0:gallery.paste('black',(0,0,*gallery.size))
                x=j%8*w;top=j//8*(h+20)
                gallery.paste(Image.fromarray(px),(x,top))
                draw.text((x+5,top+h+3),f'{i}    {stamp(i)[3:8]}',fill='#fdf0e2')
                if j==39 or i==samples[-1]:
                    gallery.save(work/f'qa-{samples.index(i)//40}.jpg',quality=92)
        assert not p.stdout.read(1) and p.wait()==0
    motion.report(path,diffs)
    print('Svart',black,'saknad text',missing,'exakta upprepningar',still,flush=True)
    assert not missing and black==list(range(5365,N))

def build():
    cues=json.loads(sp.check_output(['node',here/'kontroll.cjs']))
    video=work/('revised.mp4' if '--retake' in sys.argv else 'film-0-5377.mp4')
    temp=work/name
    v10.validate(video)
    # Behåll bildtiderna och provlyssna på samma AAC-kodning som hamnar i filmen.
    sp.run(['ffmpeg','-v','error','-xerror','-y','-i',work/'mix.wav','-c:a','aac','-b:a','288k',work/'mix.m4a'],check=True)
    sp.run(['ffmpeg','-v','error','-xerror','-y','-i',video,'-i',work/'mix.m4a','-map','0:v:0','-map','1:a:0',
            '-c','copy','-movflags','+faststart','-movie_timescale','352800','-metadata:s:a:0','language=swe',
            '-metadata',f'title=Hipstermania • Toalettkön och Sejdeln • {title}',temp],check=True)
    v10.validate(temp)
    (work/'klipp.json').write_bytes((v10.W/'klipp.json').read_bytes())
    v10.W=work
    v10.soundcheck(temp)
    check_video(temp,cues)
    text=''.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{line}\n\n' for i,(a,b,line,_) in enumerate(cues,1))
    (here/name.replace('-9x16.mp4','.srt')).write_text(text)
    temp.replace(here/name)
    print(name,len(cues),'texter',N,'rutor')

if __name__=='__main__':
    build()
