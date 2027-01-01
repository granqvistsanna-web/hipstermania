"""003 Lista från High-five-bred. Kör med en separat arbetsmapp som första argument."""
from pathlib import Path
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
import sys
import cv2 as cv
import numpy as np

out = Path(__file__).resolve().parent
sys.path.insert(0, str(out.parent / 'High-five-bred/Kod'))
import final as film
from final import b, f, ingrid, gata

film.out = out
# Mannen följer tagningen. Hon stannar efter den första lilla lutningen.
street = film.street
def breath(tick):
    phase = np.interp(tick, [0, 21, 56], [0., np.pi, 2*np.pi])
    return .5 - .5*np.cos(phase)

if 'stillare' in film.args:
    film.args.remove('stillare')
    gata.profile = film.profile
    film.street = lambda tick: street(0, detail_frame=tick)
elif 'killen' in film.args:
    film.args.remove('killen')
    film.street = lambda tick: street(tick, woman_stop=0)
elif 'andetag' in film.args:
    film.args.remove('andetag')
    film.street = lambda tick: street(tick, woman_stop=0, breath=breath(tick))
else:
    film.street = lambda tick: street(tick, woman_stop=7)
f.passing = lambda room, t: None

# Flytta originalriggens drag i huvudets koordinater före lutning och ljus.
expression = f.expression
@lru_cache(None)
def face(j, gaze, brow, mouth):
    part = expression(j, gaze, brow, mouth)
    if not j:
        return part
    return cv.copyMakeBorder(part, 0, 0, 6, 0, cv.BORDER_CONSTANT, value=(0,0,0,0))
f.expression = face

# Håll knutens höjd och kragens läge. Förstora hela ansiktet, inklusive
# kontur, örhängen och de främre hårslingorna, före miljökorn och utsnitt.
def ease(t):
    t = np.clip(t, 0, 1)
    return t*t*(3-2*t)

y, x = np.mgrid[:680, :648].astype('f')
weight = ease((598-y)/104)
# Längre övergång vid slingan gör att den följer kinden i en jämn båge.
side = ease((598-y)/(104+78*ease((x-252)/96)))
# Flytta även slingan framför kinden så att ögat får samma spelrum.
# Låt förskjutningen avta innan de yttersta hårtopparna.
mx = x + ((265-x)*(1-1/1.15)-10/1.15)*side*ease((y-76)/210)*ease((527-x)/130)
my = y + (478-y)*(1-1/1.10)*weight*ease((y-146)/168)
coords = cv.convertMaps(mx, my, cv.CV_16SC2)

def enlarge(v, alpha):
    rgb, matte = v.copy(), alpha.copy()
    rgb[:680] = cv.remap(v, *coords, cv.INTER_CUBIC)
    matte[:680] = cv.remap(alpha, *coords, cv.INTER_LINEAR)
    return rgb, matte

painted = film.painted
@lru_cache(80)
def layers(pose, fn, *args):
    pair = painted(pose, fn, *args)
    if fn == b.cast and args[0]:
        return enlarge(*pair)
    return pair

film.painted = layers
# Båda gesttagningarna har sin egen spårade rigg. Den sittande posen
# används även vid övergången till high five.
sitting, shrug = ingrid.sitting, ingrid.shrug
ingrid.sitting = lambda *args: enlarge(*sitting(*args))
ingrid.shrug = lambda *args: enlarge(*shrug(*args))

if __name__ == '__main__':
    if 'join' not in film.args:
        shots = list(map(int, film.args)) if film.args else range(len(f.shots))
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(film.build, shots))
    if not film.args or 'join' in film.args:
        film.join()
