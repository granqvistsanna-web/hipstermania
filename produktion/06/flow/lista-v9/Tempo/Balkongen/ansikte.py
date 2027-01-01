"""Läs gemensamma Balkongen-riggen och lägg den på originalets spår före ljus och korn."""
from pathlib import Path
import sys, json,subprocess
from functools import lru_cache
import cv2 as cv
import numpy as np
from concurrent.futures import ThreadPoolExecutor
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'Gest'))
from gester import f,b,film,leverans
import version
film.out=leverans.out=out
directory=film.work/'balkongen'
directory.mkdir(exist_ok=True)
poses=list(dict.fromkeys(f.act(int(n),1) for n in np.where(b.keep)[0]))
poses+= [p for p in [('side',0,'flat'),('side',0,'smile')] if p not in poses]
job=directory/'uttryck.json'
job.write_text(json.dumps(dict(w=162,h=190,anchor=[83,42.7],scale=[1.93,2.015],angle=3.0,poses=poses)))
rig=out.parents[5]/'characters/ingrid/balkongen'
subprocess.run(['node',str(rig/'rita.cjs'),str(job)],check=True)
old=f.expression
@lru_cache(None)
def expression(j,g,h,m):
    if not j:return old(j,g,h,m)
    src=cv.imread(str(directory/f'{poses.index((g,h,m))}.png'),-1).astype('f')
    src[:,:,:3]*=src[:,:,3:]/255
    a=cv.resize(src,(162,190),interpolation=cv.INTER_AREA)
    a[:,:,:3]=a[:,:,:3]*255/np.maximum(a[:,:,3:],.001)
    return np.uint8(np.rint(np.clip(a,0,255)))
f.expression=expression

# Utgå från nuvarande fästpunkter. Ta hand om kontur och färg i en och samma
# omsampling så att pappersstruktur, örhängen och hår följer huvudets vinkel.
x,y=version.x,version.y
edge=version.ease((y-205)/194)*version.ease((653-y)/81)
# En lång övergång längs kinden håller käklinjen jämn även i rörelse.
# Samma karta för sittställning, lutning, axelryckning och high five.
shape=version.ease((y-426)/152)*version.ease((671-y)/68)
contour=json.loads((rig/'ansikte.json').read_text())['headContour']
assert list(x.shape[::-1])==contour['mapSize']
u=x+contour['cheekInset']*(x-contour['centerX'])*edge*version.ease((505-x)/99)
v=y-contour['chinDrop']*shape*version.ease((442-x)/118)
def remap(t):
    return cv.remap(t,u.astype('f'),v.astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
maps=cv.convertMaps(remap(version.mx.astype('f')),remap(version.my.astype('f')),cv.CV_16SC2)
def jaw(v,alpha):
    rgb,matte=v.copy(),alpha.copy()
    rgb[:680]=cv.remap(v,*maps,cv.INTER_CUBIC)
    matte[:680]=cv.remap(alpha,*maps,cv.INTER_LINEAR)
    return rgb,matte
base_head=version.enlarge
version.enlarge=jaw
if __name__=='__main__':
    args=film.args
    if 'join' not in args:
        shots=list(map(int,args)) if args else list(range(len(f.shots)))
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(film.build,shots))
    if not args or 'join' in args:
        from prov import clips
        leverans.export(film)
        clips(film.work)
