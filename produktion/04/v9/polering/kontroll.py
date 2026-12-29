"""Leta efter omotiverade hopp och tomma rutor i båda klippningarna."""
from export import original, film, total, W, check
import json
import subprocess as sp
import sys
import numpy as np

def measure(source):
    check(source,total)
    width,height=320,180
    frame=width*height
    decoder=['ffmpeg','-nostdin','-v','error','-xerror','-threads','3','-i',source,
             '-map','0:v','-filter_threads','2','-vf',f'scale={width}:{height}:flags=area,format=gray',
             '-f','rawvideo','-']
    prev=None
    data=[]
    with sp.Popen(decoder,stdout=sp.PIPE) as proc:
        for i in range(total):
            buf=proc.stdout.read(frame)
            assert len(buf)==frame,(i,len(buf))
            row=np.frombuffer(buf,np.uint8).astype('int16')
            if prev is None:prev=row
            diff=np.abs(row-prev)
            data.append([round(float(row.mean()),4),round(float(row.std()),4),
                         round(float(diff.mean()),4),int((diff>=14).sum())])
            prev=row
        assert not proc.stdout.read(1) and proc.wait()==0
    return data

def verify(data):
    luma,contrast,diff,moved=np.asarray(data).T
    assert (contrast[:6127]>5).all(),np.where(contrast[:6127]<=5)
    assert luma[6127:].max()<2
    print('Synliga rutor',len(luma[:6127]),'svartsvans',len(luma[6127:]))
    print('Största bildbyten',list(map(int,np.argsort(-diff)[:12])))
    print('Liten förändring inom dialogen',int((moved[96:2722]<12).sum()))

if __name__=='__main__':
    base=W/'fore.json'
    if 'fore' in sys.argv or not base.exists():
        ref=measure(original)
        verify(ref)
        base.write_text(json.dumps(ref))
    if 'fore' not in sys.argv:
        new=measure(film)
        verify(new)
        (W/'efter.json').write_text(json.dumps(new))
        old=np.array(json.loads(base.read_text()))
        # Större bildbyten utanför Regi-versionens klipp granskas för hand.
        diff=np.array(new)[:,2]
        cuts=old[:,2]>6
        extra=np.where((diff>6)&~(cuts|np.roll(cuts,1)|np.roll(cuts,-1)))[0]
        print('Granska',[(int(i),round(float(diff[i]),2)) for i in extra])
