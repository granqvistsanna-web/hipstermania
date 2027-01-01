"""Lågmälda andetag i sittande poser i Lista. Använd filmens klocka även över klipp."""
from pathlib import Path
import sys
import cv2 as cv
import numpy as np
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor

out=Path(__file__).resolve().parent
src=out.parent/'Finjustering'
sys.path.insert(0,str(src))
from bygg_film import film, f, b
import leverans
leverans.out=film.out=out

# Inandningens topp ligger vid replikens ansats eller i en lyssnarpaus.
# Tjejerna hämtar andan på olika ställen. Kortare inandning under eget tal.
peaks=(
    [0,2.98,5.48,8.94,11.38,14.25,17.21,21.08,24.08,26.59,30.79,34.4,37.31,
     40.28,42.49,45.37,48.26,52.92,55.13,59.7,63.67,67.18,69.84,73.85,
     76.68,79.31,82.08,84.92,88.36,91.85,93.94,97.75,99.02,102.49,105.62,
     108.85,112.69,115.30,118.19,120.59,124.02,127.13,131.5,135.52],
    [.34,4.35,8.69,11.83,14.63,18.48,21.38,24.4,27.56,30.06,33.29,36.46,
     39.19,42.23,45.21,48.55,51.58,55.15,58.74,62.94,65.53,67.54,71.51,
     75.21,78.91,82.29,86.25,89.41,91.39,94.26,97.51,100.95,104.64,108.02,
     111.05,113.78,115.32,118.19,121.42,123.22,126.73,128.95,131.79,135.76])
def ease(x):
    u=np.clip(x,0,1)
    return u*u*(3-2*u)

def rhythm(j):
    t=np.arange(3242)/24
    p=np.asarray(peaks[j])
    result=np.zeros_like(t)
    for i,peak in enumerate(p):
        start=peak-min(1.34,.34*(peak-p[i-1])) if i else peak-1
        end=peak+.63*(p[i+1]-peak) if i+1<len(p) else peak+2
        amount=.84+.115*np.sin(1.84*i+.7*j)+.045*np.sin(3.14*i+j)
        if end-peak<1.38: amount*=.66
        result+=amount*ease((t-start)/(peak-start))*ease((end-t)/(end-peak))
    return result
levels=[rhythm(j) for j in (0,1)]

# Kroppens eget koordinatsystem, före slutkorn, text och närbildsbeskärning.
top,bottom=565,925
y,x=np.mgrid[top:bottom,:648].astype('f')
@lru_cache(None)
def motion(j,palm,phone):
    if j:
        # Låt slagen följa bröstkorgen. Håll hårslingor, hals och telefon fria.
        outside=np.maximum(ease((249-x)/66),ease((x-355)/53))
        upper=ease((y-587)/51)
        chest=ease((y-705)/60)
        shape=upper*(outside+.53*(1-outside)*chest)
        if phone:
            shape*=np.maximum(ease((x-372)/45),ease((165-x)/55)*ease((754-y)/90))
        center=307
    elif palm:
        # Armen som bär kinden ligger kvar. Den fria axeln drar tröjan utåt.
        left=ease((308-x)/77)*ease((836-y)/109)
        right=ease((x-393)/47) if not phone else 0
        shoulder=ease((y-635+17*ease((184-x)/41))/40)
        shape=shoulder*np.maximum(left,right)
        center=324
    else:
        shoulder=np.maximum(ease((289-x)/65),ease((x-380)/62))
        shape=shoulder*ease((y-594)/41)+.68*(1-shoulder)*ease((y-620)/62)
        center=326
    shape*=ease((897-y)/150)
    dx=np.clip((x-center)/176,-1,1)*shape
    return np.float32(dx*1.12),np.float32(shape*(2.94 if j else 3.08))

picture=b.picture
def timed(n):
    b.state.tick=int(b.pos[n])
    return picture(n)
b.picture=timed
paint=f.painted
def breathing(fn,*args):
    rgb,alpha=paint(fn,*args)
    tick=b.state.tick
    j=int(fn==b.cast and args[0])
    if (j and b.state.movement) or 2958<=tick<3047:
        return rgb,alpha
    palm=fn==f.relaxed
    phone=bool(args[-1] if palm else args[1])
    amount=levels[j][tick]
    if amount<.003:return rgb,alpha
    dx,dy=motion(j,palm,phone)
    u=x-dx*np.float32(amount)
    v=y+dy*np.float32(amount)
    # Samma provpunkter för färg och täckning. Inget ackumulerat bildfel.
    maps=cv.convertMaps(u,v,cv.CV_16SC2)
    image=rgb.copy()
    mask=alpha.copy()
    image[top:bottom]=cv.remap(rgb,*maps,cv.INTER_CUBIC)
    mask[top:bottom]=cv.remap(alpha,*maps,cv.INTER_LINEAR)
    return image,mask
f.painted=breathing
# Även när två ansiktsbilder sammanfaller har bröstkorgen en egen tid.
film.ex.token=lambda n:n

if __name__=='__main__':
    args=film.args
    if 'join' not in args:
        shots=list(map(int,args)) if args else list(range(len(f.shots)))
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(film.build,shots))
    if not args or 'join' in args:leverans.export(film)
