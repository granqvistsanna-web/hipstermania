"""Lägg Flow-bilder på 002-tidslinjen. Kopiera originalmix och svensk text."""
import json, os, subprocess as sp
from pathlib import Path
os.chdir(Path(__file__).parent)
d=Path(os.environ['D']).resolve()
src=Path('../../002-Emma-Ingrid.mp4')
dst=Path('skarpt')
dst.mkdir(exist_ok=True)
full=Path('../../002-Balkongen-Flow.mp4')
short=dst/'Nya-tagningar.mp4'
cuts=json.loads(Path('../ljud/emma-002/klipp.json').read_text())['cuts']
def ff(*args):
    sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)
def count(p):
    return int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',p]))
def concat(parts,name):
    lst=d/(name+'.ffconcat')
    for file,n in parts:
        assert count(file)==n,(file,count(file),n)
    lst.write_text(''.join(f"file '{p}'\nduration {n/24:.9f}\n" for p,n in parts))
    return ['-f','concat','-safe','0','-i',lst]
def stream_hash(file,kind):
    return sp.check_output(['ffmpeg','-v','error','-i',file,'-map','0:'+kind,'-c','copy','-f','hash','-'])
def original(a,b):
    p=d/f'keep{a}.mp4'
    ff('-ss',f'{a/24:.6f}','-i',src,'-map','0:v','-frames:v',b-a,'-c:v','copy',p)
    return p,b-a
parts=[]
def render(n,length,sub=''):
    p=d/sub
    info=json.loads((p/f'data{n}.json').read_text())
    assert len(info)==length and all(t['shot']==n for t in info)
    parts.append((p/f'film{n}.mp4',length))
for n,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
    if n in [4,11,19,20]:
        parts.append(original(a,b))
    elif n==22:
        render(22,72)
        render(21,132,'slut')
        render(22,22,'slut')
        parts.append(original(a+226,b))
    else:
        render(n,b-a)
assert sum(n for p,n in parts)==cuts[-1]==count(src)
tmp=d/full.name
ff(*concat(parts,'film'),'-i',src,'-map','0:v','-map','1:a','-map','1:s','-c','copy','-disposition:s:0',0,'-movflags','+faststart',tmp)
for k in ['a','s']:
    assert stream_hash(src,k)==stream_hash(tmp,k),k
pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts','-of','csv=p=0',tmp]).splitlines()
assert sorted(map(int,pts))==list(range(0,cuts[-1]*512,512))
ff('-xerror','-i',tmp,'-map','0:v','-map','0:a','-f','null','-')
tmp.replace(full)
print(full,cuts[-1],'rutor. Identiskt ljud och text.')
# Korta utdrag i ordning. Behåll hela repliker i de valda scenerna.
tests=[];fx=[];inputs=[];now=0
for p,n in parts:
    if now in (0,936,1368,2516,2636,2936,2968,3040,3172,3194,3228,3275):
        tests.append((p,n))
    now+=n
spans=[(0,72),(936,1015),(1368,1464),(2516,2708),(2936,3348)]
for a,b in spans:
    key=f'a{a}'
    fx.append(f'[1:a]atrim=start_sample={a*2000}:end_sample={b*2000},asetpts=PTS-STARTPTS,afade=t=in:d=0.018,afade=t=out:st={(b-a)/24-.035}:d=0.035[{key}]')
    inputs.append(f'[{key}]')
fx.append(''.join(inputs)+f'concat=n={len(inputs)}:v=0:a=1[a]')
ff(*concat(tests,'test'),'-i',src,'-filter_complex',';'.join(fx),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',short)
assert count(short)==sum(b-a for a,b in spans)
print(short,count(short),'rutor')
# Samma beskärning i samma ruta före och efter skärpningen.
before=Path('kontakt/Fyra-utdrag.mp4')
if before.exists():
    ff('-ss',100/24,'-i',before,'-ss',28/24,'-i',d/'film10.mp4','-filter_complex',
       '[0:v]crop=624:520:1140:0[a];[1:v]crop=624:520:1140:0[b];[a][b]hstack',
       '-frames:v',1,dst/'Hander-fore-efter.png')
