"""003 Lista. Rörelse i öl och fönster, tre reaktioner i ansiktsriggarna."""
from pathlib import Path
import sys
import cv2 as cv
import numpy as np
from concurrent.futures import ThreadPoolExecutor

out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'Andning'))
from andning import film, f, b, leverans, ease
film.out=leverans.out=out

# Tid i den klippta filmen. Samma stråk genom alla utsnitt.
# Mitt, varaktighet, höjd, riktning, ljus i BGR.
cars=[
    (4.11,2.52,428,-1,(32,47,63)),
    (34.17,2.93,614,1,(32,28,21)),
    (65.02,2.35,402,-1,(29,43,56)),
    (89.99,1.81,655,1,(20,25,39)),
    (110.74,1.62,443,-1,(27,39,49))]
def light(image,t):
    for mid,seconds,height,sign,tint in cars:
        u=(t-mid)/seconds
        if abs(u)>=.5:continue
        # Fönstrets två rutor. Behåll karmen och de mörka spröjsarna.
        a,z=height-200,height+201
        y,x=np.ogrid[a:z,898:1080]
        pane=ease((x-907)/15)*ease((abs(x-1001)-4)/12)*ease((abs(y-521)-3)/15)
        pane*=ease((.5-abs(u))/.16)
        cx=998+sign*u*432
        dx=x-cx
        dy=y-height+sign*dx*.065+u*12
        def glow(s,rx,ry):
            return np.exp(-((dx+s)/rx)**2-(dy/ry)**2)
        # Två defokuserade lyktor med en svag, utdragen spegling.
        glowmap=(.61*glow(23,21,19)+.49*glow(-23,23,20)
                 +.30*glow(0,66,33)+.13*glow(-6,54,93))
        patch=image[a:z,898:]
        patch[:]=cv.add(patch,np.float32((glowmap*pane)[:,:,None]*tint),dtype=cv.CV_8U)

def streams(j):
    rng=np.random.default_rng(1225+j)
    # Små serier släpper från olika punkter i glaset. Stegen följer filmklockan.
    for i,base in enumerate(([-27,-10,8,26],[-25,-5,13,28])[j]):
        t=-4.+rng.random()
        while t<136:
            duration=rng.uniform(1.48,2.32)*(1-.14*j)
            radius=rng.uniform(1.35,2.25)
            phase=rng.uniform(0,6.28)
            for k in range(rng.integers(2,5)):
                yield t,duration+rng.uniform(-.11,.11),base+rng.uniform(-2,2),radius*rng.uniform(.73,1.20),phase
                t+=rng.uniform(.127,.29)
            t+=rng.uniform(.45,1.37)
trails=[list(streams(j)) for j in (0,1)]
def sparkle(image,t):
    # Ljus topp, skuggad underkant och gradvis upplösning under skummet.
    for j,(cx,top,bottom) in enumerate([(126,1408,1549),(937,1453,1568)]):
        h=bottom-top
        ink=np.zeros((h,88),'uint8')
        shadow=np.zeros_like(ink)
        for start,duration,base,radius,phase in trails[j]:
            if not start<t<start+duration:continue
            u=(t-start)/duration
            x=44+base+2.55*np.sin(phase+u*5.7)+.62*np.sin(u*11+2*phase)
            y=h*(1-.82*u-.18*u*u)
            alpha=float(ease(min(u/.135,(1-u)/.11)))
            r=radius*(.73+.39*u)
            def disk(layer,dx,dy,size,amount):
                cv.circle(layer,(round((x+dx)*16),round((y+dy)*16)),round(16*size),
                    round(alpha*amount),-1,cv.LINE_AA,4)
            disk(shadow,0,.62,r+.37,83)
            disk(ink,0,0,r,124)
            disk(ink,-.31*r,-.4*r,.59*r,226)
        part=image[top:bottom,cx-44:cx+44]
        for mask,color in ((shadow,(9,57,134)),(ink,(176,239,255))):
            a=mask.astype('f')/255
            part[:]=cv.blendLinear(part,np.full_like(part,color),1-a,a)

# f.render anropar fizz efter att bordsbilden kopierats, före figurerna.
# Behåll det målade glaset. Ersätt den gamla regelbundna bubbelrörelsen.
def pub(image,t,toast=False):
    sec=b.state.tick/24
    sparkle(image,sec)
    light(image,sec)
f.fizz=pub
interior=f.interior
def room(hand,solo,lit,il):
    img=interior(hand,solo,lit,il)
    # Bara Ingrids närbilder har både fönster och solofigur.
    # Även new_desk hämtar en bas med solo=2. Låt dess cache vara orörd.
    if solo==2 and f.shots[np.searchsorted(b.pos[f.starts],b.state.tick,side='right')-1] in ('Ingrid','I','Fia'):
        t=b.state.tick/24
        if any(abs(t-mid)<duration/2 for mid,duration,*_ in cars):
            img=img.copy()
            light(img,t)
    return img
f.interior=room

act=f.act
def reaction(n,j):
    g,h,m=act(n,j)
    k=b.pos[n]
    # Ingrid ställer motfrågan om Djungeltrumman med ett höjt bryn.
    if j and 213<k<238:
        h+=.51*film.beat(k,213,220,227,238)
    # Emma drar ihop brynen när Ingrid frågar om dejten.
    if not j and 2206<k<2246:
        h-=.64*film.beat(k,2206,2215,2234,2246)
    # Långsam blinkning i den tysta sekunden efter ”fyra gånger”.
    if j and 2820<=k<2826:
        g=(('shut','side'),'blink','blink','blink',('lift','side'),('open','side'))[k-2820]
    return g,round(h,2),m
f.act=film.ex.act=reaction

if __name__=='__main__':
    args=film.args
    if 'join' not in args:
        shots=list(map(int,args)) if args else list(range(len(f.shots)))
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(film.build,shots))
    if not args or 'join' in args:
        from smakprov import sample
        leverans.export(film)
        sample(film.work)
