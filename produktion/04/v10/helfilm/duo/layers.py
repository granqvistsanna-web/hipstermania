"""Flag lost layers even if the captions and foreground remain in the image."""
from pathlib import Path
import numpy as np
import subprocess as sp

def dark_areas(path):
    # Downsample the decoded frame. A missing canvas tile shows up as near-black
    # inside large areas where the previous version had lit skin or scenery.
    w,h=108,192
    areas=[]
    with sp.Popen(['ffmpeg','-nostdin','-xerror','-v','error','-threads','2','-i',path,
                   '-an','-filter_threads','1','-vf',f'scale={w}:{h}:flags=area',
                   '-pix_fmt','gray','-f','rawvideo','-'],stdout=sp.PIPE) as p:
        for i in range(5377):
            px=np.frombuffer(p.stdout.read(w*h),np.uint8).reshape(h,w)
            areas.append(np.count_nonzero(px<17)/(w*h))
        assert not p.stdout.read(1) and p.wait()==0
    return np.array(areas)

def verify(base,film,work):
    reference=work/'dark-ica.npy'
    if not reference.exists() or reference.stat().st_mtime<base.stat().st_mtime:
        np.save(reference,dark_areas(base))
    change=dark_areas(film)-np.load(reference)
    np.savetxt(work/'dark-change.txt',change,fmt='%.5f')
    print('Extra dark area, peak',round(float(change.max()),4),'at',int(change.argmax()),flush=True)
    flagged=np.flatnonzero(change>.005)
    assert not len(flagged),('Check dropped textures',len(flagged),flagged[:20])

if __name__=='__main__':
    from build import base,work,film
    import sys
    verify(base,Path(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1]!='--tajt' else film,work)
