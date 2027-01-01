"""Nya bildlager till 001, räknade på klockan i Tempo 9."""
from functools import lru_cache
from pathlib import Path
import cv2 as cv
import numpy as np

HERE = Path(__file__).resolve().parent

@lru_cache(1)
def back():
    return cv.resize(cv.imread(str(HERE/'Vakten-rygg.png')), (720,1280), interpolation=cv.INTER_AREA)

def toast(z,t):
    # Ta bort tecknade streck ovanför locken i T45. Hela greppet följer med till anslaget.
    if not 46 <= t <= 66:
        return z
    z=z.copy()
    green=z[0,0].copy()
    z[185:252,575:709]=green
    z[248:262,631:648]=green
    if t==50:
        for i in range(2):
            x=644 if i==0 else 645
            d=3 if not i else -3
            # Förskjut bara upp till tre källpixlar, noll i axeln.
            l,r=(345,x) if not i else (x,927)
            yy,xx=np.mgrid[208:451,l:r].astype('f')
            a=np.clip((185-abs(xx-644))/90,0,1)
            u=xx-d*a
            part=cv.remap(z,u,yy,cv.INTER_LINEAR)
            z[208:451,l:r]=part
    return z

def install():
    import look,labels
    f=look.f
    f.revision10=look.props.revision10=True
    look.revision5=True
    look.oldfx=lambda im,j:im
    for i,can in enumerate(labels.tracks['T45'][50]):
        can[0]+=3 if i==0 else -3
    # Matcha samma bakgrund, kantljus och blickar efter den tidigare motbilden.
    base_profile=look.profile
    look.profile=lambda j:base_profile(4190 if 4191<=j<4287 else j)
    original=look.expressions.draw
    def draw(img,q,pose,mouth,*args):
        if 3810<=q<3927:
            u=look.expressions.ease(q,3810,3821)
            pose=(pose[0]*(1-u)-.91*u,-.37,max(0,1-abs(q-3861)/3),0)
            mouth=(0,5,0,0)
        if 3627<=q<3675:
            pose=(.94,-.12,pose[2],0)
        return original(img,q,pose,mouth,*args)
    look.expressions.draw=draw

def prepare(d):
    import json,subprocess as sp,shutil
    rig=HERE.parent/'Regi'
    for name in ('faces.cjs','ingrid.js'):
        shutil.copyfile(rig/'tempo'/name,d/name)
    rows=json.loads((rig/'tempo/faces.json').read_text())
    for j in range(2245,2258):
        rows[j]['smallTongue']=True
    for j in range(4168,4287):
        u=min(1,(j-4168)/10)
        rows[j].update(look=.91,down=-.55,smile=0,blink=max(0,1-abs(j-4242)/3),
                       eyes=.26+.35*u, mouth=[0,6,0,0],brow=-2.6)
    # Reaktionsbild efter att kortet vikt sig. Spegelvänd rigg på T33.
    for n in range(54):
        u=np.clip((n-10)/7,0,1)
        p=rows[4054].copy()
        p.update(look=-.84+1.79*u,down=.77-.95*u,blink=max(0,1-abs(n-13)/3),
                 mouth=[0,6,0,0],brow=-2.2,eyes=.23+.17*u)
        rows.append(p)
    (d/'faces.json').write_text(json.dumps(rows))
    sp.run(['node','faces.cjs','--closed-smiles','--v10'],cwd=d,check=True)
    sp.run(['clang++','-O3','-ffast-math','-std=c++17','-dynamiclib',
            HERE.parent/'Ljus-v3/lighting.cpp','-o',d/'light.dylib'],check=True)
