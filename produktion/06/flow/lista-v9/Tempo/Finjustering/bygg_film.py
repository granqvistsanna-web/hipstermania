"""003. Riggar och klippklocka från Lugn-intro. Kör i en egen arbetsmapp."""
from pathlib import Path
import sys
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import cv2 as cv

out = Path(__file__).resolve().parent
src = out.parent/'Lugn-intro'
sys.path.insert(0,str(src))
from version import film, f, b
film.out = out
assert film.characterlook.polish and film.characterlook.neck_style['tracking']=='auto'

# Flytta Emmas hela ansiktsplatta i figurens egna koordinater.
# Ingrids ögon och bryn följer samma förskjutning genom en blinkning.
def lens_light():
    y,x = np.ogrid[:166,:235]
    light = np.zeros((166,235),'f')
    for cx,cy,r in [(66,69,39),(174,62,38)]:
        u,v = x-cx,y-cy
        d = np.hypot(u,v)
        arc = np.exp(-((d-r)/1.9)**2-((u+32)/9)**2-((v+20)/10)**2)
        glint = np.exp(-((u+32)/3.3)**2-((v+17)/3.)**2)
        light += .26*arc + .29*glint
    return light
lens = lens_light()
original = f.expression
@lru_cache(None)
def expression(j, gaze, brow, mouth):
    p = original(j, gaze, brow, mouth)
    if not j:
        p = p.copy()
        # De två små reflexerna från pendeln ligger i glasets eget plan.
        # Undvik pupill, tusch, ögonbryn och bågar.
        rgb = p[:,:,:3]
        mask = lens * np.clip((rgb[:,:,1].astype('f')-87)/45,0,1)
        rgb[:] = cv.blendLinear(rgb, np.full_like(rgb,(205,243,255)), 1-mask, mask)
        return cv.copyMakeBorder(p,0,0,7,0,cv.BORDER_CONSTANT,value=(0,0,0,0))
    a = p.copy()
    # Behåll näsan och fräknarna. Det nedre ögonlocket går längre ned vid läsning.
    g = gaze[1] if isinstance(gaze,tuple) else gaze
    cut = 79 if g == 'down' else 77
    a[:cut] = 0
    a[:cut-5] = p[5:cut]
    return a
f.expression = expression
# I gesterna mäts registreringspunkten från plattans mitt.
place = f.place_face
def register(v, a, n, j, x, y, angle, scale):
    if not j:
        r = np.deg2rad(angle)
        x += 3.5*scale*np.cos(r)
        y += 3.5*scale*np.sin(r)
    return place(v, a, n, j, x, y, angle, scale)
f.place_face = register

# Håll kvar mötet med Ingrid efter blinkningen. Samma tid till svart.
assert f.blink[0][-1] == 129.87
f.blink[0][-1] -= 5/24

# Låt texten på låsskärmen vara ljusast. Samma prickar och spricka.
phone = f.phone
@lru_cache(None)
def screen(show):
    frame = phone(show).copy()
    y,x = np.ogrid[:1920,:1080]
    c,s = np.cos(np.deg2rad(5.3)),np.sin(np.deg2rad(5.3))
    u,v = (x-532)*c+(y-962)*s, (y-962)*c-(x-532)*s
    def ramp(x):
        t = np.clip(x,0,1)
        return t*t*(3-2*t)
    glass = ramp((392-abs(u))/4)*ramp((697-abs(v))/5)
    shade = .42*ramp((v-110)/165) + .18*ramp((-v-210)/120)
    if show:
        ink = np.max(cv.absdiff(phone(False),frame),axis=2)
        shade *= 1-ramp((ink.astype('f')-9)/45)
    frame[:] = np.rint(frame*(1-(shade*glass)[:,:,None]))
    return frame
f.phone = screen

if __name__ == '__main__':
    args=film.args
    if 'join' not in args:
        shots=list(map(int,args)) if args else list(range(len(f.shots)))
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(film.build, shots))
    if not args or 'join' in args:
        from leverans import export
        export(film)
