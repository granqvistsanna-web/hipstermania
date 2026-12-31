"""Re-render selected shots, copy untouched H.264 frames and verify their timestamps."""
import subprocess as sp
from pathlib import Path
import os,json,sys
here=Path(__file__).resolve().parent
work=here.parents[4]/'renders/finish10'
base=work/'film-0-5377.mp4'
def packets(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-of','json',
        '-show_entries','packet=pts_time,flags,size',path]))['packets']
def run(*opts):
    sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y',*opts],check=True)
def patch(ranges):
    original=packets(base)
    assert len(original)==5377
    keys=sorted(round(float(p['pts_time'])*24) for p in original if 'K' in p['flags'])+[5377]
    sections=[]
    for a,b in ranges:
        start=max(k for k in keys if k<=a)
        end=min(k for k in keys if k>=b)
        if sections and start<sections[-1][1]:sections[-1][1]=max(end,sections[-1][1])
        else:sections.append([start,end])
    print('Omtag',sections,flush=True)
    env=dict(os.environ,FINISH10='1',GPU='1')
    env.setdefault('PAGES','2')
    if '--assemble' not in sys.argv:
        sp.run(['node',here.parent/'render.cjs','film',*[str(n) for seg in sections for n in seg]],env=env,check=True)
    parts=[]
    def include(f,a,b):
        assert len(packets(f))==b-a,(f,a,b)
        parts.append(f"file '{f.name}'\nduration {(b-a)/24:.10f}\n")
    start=0
    unchanged=[]
    for a,b in sections+[[5377,5377]]:
        if start<a:
            f=work/f'keep-{start}-{a}.mp4'
            run('-ss',f'{start/24:.9f}','-i',base,'-frames:v',str(a-start),'-c:v','copy',f)
            include(f,start,a)
            unchanged.append((start,a))
        if a<b:include(work/f'film-{a}-{b}.mp4',a,b)
        start=b
    (work/'picture.txt').write_text(''.join(parts))
    result=work/'revised.mp4'
    run('-f','concat','-auto_convert','0','-safe','0','-i',work/'picture.txt','-c:v','copy',result)
    final=packets(result)
    def sizes(p):
        return [r['size'] for r in sorted(p,key=lambda q:float(q['pts_time']))]
    assert len(final)==len(original)
    assert all(abs(n/24-t)<.00001 for n,t in enumerate(sorted(float(p['pts_time']) for p in final)))
    x,y=sizes(original),sizes(final)
    for a,b in unchanged:assert x[a:b]==y[a:b],(a,b)
    print('Bildtider och paketstorlekar OK',flush=True)
if __name__=='__main__':
    patch([(598,615),(754,782),(880,898),(944,964),(1421,1460),(1621,1642),(1976,1996),(2971,3064),(3182,3203),(3614,3637),
           (4024,4106),(4120,4202),(4232,4247),(4322,4422),(4438,4523),(4562,4618),
           (4652,4689),(4763,4800),(4848,4873),(4962,4994),(5081,5120),(5255,5377)])
