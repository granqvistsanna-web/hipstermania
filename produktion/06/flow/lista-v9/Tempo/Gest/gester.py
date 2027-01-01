"""003. Följ Emmas handgest och behåll ansiktsriggarna i tvåbilden."""
import sys
from pathlib import Path
from functools import lru_cache
import cv2 as cv
import numpy as np
from scipy.ndimage import gaussian_filter1d
from concurrent.futures import ThreadPoolExecutor
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'Kvallslys'))
from kvall import f, b, film, leverans
film.out=leverans.out=out
@lru_cache(None)
def hairline():
    # Spåra mot första synliga källrutan. Luggens åtta hörn samt
    # hakans underkant ger ett stelt koordinatsystem utan skaländring.
    pts=np.float32([(379,445),(419,439),(423,395),(444,435),(498,426),
                    (498,384),(525,422),(544,420),(475,655)])
    ref=cv.cvtColor(f.flow(3)[8],cv.COLOR_BGR2GRAY)
    track=[]
    for frame in f.flow(3)[8:64]:
        q,status,_=cv.calcOpticalFlowPyrLK(ref,cv.cvtColor(frame,cv.COLOR_BGR2GRAY),pts,None,
                                           winSize=(37,37),maxLevel=2)
        assert status.all()
        p=pts[:8].astype(float)
        v=q[:8].astype(float)
        u,_,vt=np.linalg.svd((p-p.mean(0)).T@(v-v.mean(0)))
        rotation=u@vt
        origin=(np.array([481,521])-p.mean(0))@rotation+v.mean(0)
        jaw=origin+(pts[8]-[481,521])@rotation
        origin[1]+=.28*(q[8,1]-jaw[1])
        track.append([*origin,np.degrees(np.arctan2(rotation[0,1],rotation[0,0]))])
    smooth=gaussian_filter1d(np.array(track),.78,axis=0,mode='nearest')
    smooth[0]=[481,521,0]
    return smooth
place=f.place_face
def register(v,a,n,j,x,y,r,s):
    if j or f.shots[f.shot(n)]!='Hand':
        return place(v,a,n,j,x,y,r,s)
    tick=n-f.starts[f.shot(n)]
    cx,cy,angle=hairline()[tick]
    art=f.expression(0,*f.act(n,0))
    h,w=art.shape[:2]
    # En enda interpolering för bågar, blick, fräknar och mun. Behåll
    # ansiktsplattans befintliga förskjutning och delpixlarna i rörelsen.
    mat=cv.getRotationMatrix2D((w/2,h/2),-angle,s)
    mat[:,2]+=[cx-310-w/2,cy-350-h/2]
    sprite=cv.warpAffine(art,mat,(342,342),flags=cv.INTER_CUBIC)
    b.paste(v,sprite,310,350)
    patch=a[350:692,310:652]
    np.maximum(patch,sprite[:,:,3].astype('f')/255,out=patch)
    return a
f.place_face=register
import fem

if __name__=='__main__':
    args=film.args
    if 'join' not in args:
        shots=list(map(int,args)) if args else list(range(len(f.shots)))
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(film.build,shots))
    if not args or 'join' in args:
        from utdrag_gest import clips
        leverans.export(film)
        clips(film.work)
