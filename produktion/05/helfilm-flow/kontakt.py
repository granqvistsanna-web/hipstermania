"""Koppla in fyra Flow-utdrag vid befintliga klippgränser, utan omkodning av resten."""
import json, os, subprocess as sp
from pathlib import Path
os.chdir(Path(__file__).parent)
d=Path(os.environ['D']).resolve()
src=Path('emma/Balkongen-Emma-Ingrid.mp4')
dst=Path('kontakt')
dst.mkdir(exist_ok=True)
full=dst/'Balkongen-Gloden.mp4'
short=dst/'Fyra-utdrag.mp4'
shots=[(0,72,1),(1272,1368,10),(2352,2383,16),(3064,3111,23)]
def ff(*args):
    sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)
def count(p):
    return int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',p]))
def concat(parts,id):
    lst=d/(id+'.ffconcat')
    for file,n in parts:
        assert count(file)==n,(file,count(file),n)
    lst.write_text(''.join(f"file '{p}'\nduration {n/24:.9f}\n" for p,n in parts))
    return ['-f','concat','-safe','0','-i',lst]
def check(file):
    audio=sp.check_output(['ffmpeg','-v','error','-i',file,'-map','0:a','-c:a','copy','-f','hash','-'])
    packets=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts,data_hash','-show_data_hash','SHA256','-of','json',file]))['packets']
    frames={int(t['pts']):t['data_hash'] for t in packets}
    assert sorted(frames)==list(range(0,3184*512,512))
    return audio,[frames[k] for k in sorted(frames)]
parts=[];tests=[];fx=[];inputs=[]
for (a,b,n),end in zip(shots,[1272,2352,3064,3184]):
    shot=(d/f'film{n}.mp4',b-a)
    parts.append(shot)
    tests.append(shot)
    old=d/f'keep{b}.mp4'
    ff('-ss',f'{b/24:.6f}','-i',src,'-map','0:v','-frames:v',end-b,'-c:v','copy',old)
    parts.append((old,end-b))
    # Mjuka upp skarvar mellan de fyra fristående ljudutdragen.
    key=f'a{n}'
    fx.append(f'[1:a]atrim=start_sample={a*2000}:end_sample={b*2000},asetpts=PTS-STARTPTS,afade=t=in:d=0.018,afade=t=out:st={(b-a)/24-.035}:d=0.035[{key}]')
    inputs.append(f'[{key}]')
fx.append(''.join(inputs)+'concat=n=4:v=0:a=1[a]')
ff(*concat(tests,'test'),'-i',src,'-filter_complex',';'.join(fx),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',short)
assert count(short)==246
ff(*concat(parts,'film'),'-i',src,'-map','0:v','-map','1:a','-map','1:s','-c','copy','-disposition:s:0',0,'-movflags','+faststart',full)
a,x=check(src)
b,y=check(full)
assert a==b
changed={i for i,(l,r) in enumerate(zip(x,y)) if l!=r}
assert changed=={i for start,end,_ in shots for i in range(start,end)}
print(len(changed),'nya rutor, övriga rutor och ljudet identiska.')
