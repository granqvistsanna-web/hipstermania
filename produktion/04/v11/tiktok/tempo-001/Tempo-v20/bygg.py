"""Bygg 001 Tempo 20: liv i tvåbilden vid dörren och en putsad gatubild utanför Pustervik.

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
TEMPO18=<kopia av Tempo 18:s färdiga arbetsmapp> python3 -B Tempo-v20/bygg.py [--prov | --publish]

Tempo 19 med fyra stycken ombyggda. Ljudet kopieras orört.
* 2:32. Tvåbilden stod stilla i 54 rutor. Kameran glider nu ut den sista biten och Emma ser först på låset.
* 3:21. Bakgrunden hoppade från närbild till helbild efter tolv rutor. Nu backar kameran mjukt ut ur närbilden.
* 3:21 till 3:25. Ingrids ansikte sitter högre på huvudet.
"""
import importlib.util
import os
import shutil
import subprocess as sp
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
prod = here.parents[4]
v19 = prod / '001-TikTok-Tempo-v19-polerad.mp4'
target = prod / '001-TikTok-Tempo-v20-polerad.mp4'
spec = importlib.util.spec_from_file_location('bygg18', here.parent / 'Tempo-v18' / 'bygg.py')
t18 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t18)
d, INSERT, EXTRA = t18.d, t18.INSERT, t18.EXTRA
GONE = 42                                   # rutor som Tempo 16 klippte bort före båda styckena
STREET, WIDE = 4816, 4828                   # scenrutor: gatubilden börjar, helbildens bakgrund börjar
PULL, FADE = 36, 22                         # så många rutor tar kameran på sig att backa ut, och närbildens ljus på sig att tona bort
UP = 8                                      # Ingrids ansikte, i tagningens pixlar
GOPS = [(4870, 4918), (4918, 4966), (4966, 4972)]      # gatubilden på Tempo 15:s klocka, mellan nyckelbilder
DRIFT, CENTRE = .035, (460, 990)            # tvåbilden: så mycket närmare börjar kameran, och kring vilken punkt
new = [False]                               # av när rutor ritas "som förut" för nivåmätningen
smooth = lambda t: t * t * t * (t * (6 * t - 15) + 10)


def street(look):
    """Kameran backar ut ur närbilden i stället för att bakgrunden byts. Ingrids ansikte flyttas upp."""
    import cv2 as cv
    import numpy as np
    f = look.f
    H, W = f.plate(5208).shape[:2]
    grey = lambda i: cv.cvtColor(f.plate(i), cv.COLOR_BGR2GRAY)
    # Närbilden och helbilden visar samma hus. Hitta skalan och läget mellan dem i husets detaljer.
    cv.setRNGSeed(0)
    orb = cv.ORB_create(6000)
    (ka, da), (kb, db) = (orb.detectAndCompute(cv.createCLAHE(3).apply(grey(i)), None) for i in (5179, 5208))
    pairs = cv.BFMatcher(cv.NORM_HAMMING, crossCheck=True).match(db, da)
    A, ok = cv.estimateAffinePartial2D(np.float32([kb[m.queryIdx].pt for m in pairs]),
                                       np.float32([ka[m.trainIdx].pt for m in pairs]), ransacReprojThreshold=2)
    s = float(np.hypot(A[0, 0], A[1, 0]))
    assert ok.sum() > 30 and 1.1 < s < 1.4 and abs(A[1, 0]) < .01, (ok.sum(), A)
    A = np.float32([[s, 0, A[0, 2]], [0, s, A[1, 2]]])
    tiny = lambda i: np.float32(cv.resize(grey(i), (135, 240), interpolation=cv.INTER_AREA))      # kornet stör i full storlek
    pan = W / 135 * np.mean([cv.phaseCorrelate(tiny(i), tiny(i + 1))[0][0] for i in range(5208, 5232)])
    A[0, 2] += s * pan                      # närbildens sista ruta ligger en ruta före helbildens första
    edge = np.zeros((H, W), 'f4')
    edge[1:-1, 1:-1] = 1
    edge = np.clip(cv.distanceTransform((edge > 0).astype('u1'), cv.DIST_L2, 3) / (.09 * W), 0, 1)
    old = f.getbg

    def getbg(i):
        q = STREET + i - 5168 if i < 5180 else WIDE + i - 5208
        if not new[0] or not STREET <= q < STREET + PULL or i != int(i):
            return old(i)
        z = s ** (1 - smooth((q - STREET) / PULL))
        k = (z - 1) / (s - 1)
        M = np.float32([[z, 0, A[0, 2] * k], [0, z, A[1, 2] * k]])
        wide, back = (old(i), 0) if q >= WIDE else (f.plate(5208), pan * (WIDE - q))
        out = cv.warpAffine(wide, M @ np.float32([[1, 0, -back], [0, 1, 0], [0, 0, 1]]), (W, H),
                            flags=cv.INTER_CUBIC, borderMode=cv.BORDER_REPLICATE)
        fade = 1 - smooth(min(1, (q - STREET) / FADE))        # närbildens varma ljus tonar bort medan den krymper
        if fade > 0:
            T = M @ np.vstack([cv.invertAffineTransform(A), [0, 0, 1]])
            near = cv.warpAffine(f.plate(5168 + q - STREET), T, (W, H), flags=cv.INTER_AREA)      # närbilden fortsätter i sin egen tagning
            mask = (cv.warpAffine(edge, T, (W, H)) * fade)[:, :, None]
            out = np.uint8(np.rint(out * (1 - mask) + near * mask))
        return out
    f.getbg = getbg
    paste = look.ingrid
    look.ingrid = lambda bg, j, x, y, z, *rest: paste(bg, j, x, y - (UP * z if new[0] and 5180 <= j < 5324 else 0), z, *rest)
    return round(s, 3), round(float(pan), 2), int(ok.sum())


def eyes(k):
    """Emmas blick i tvåbilden: på kortet i låset, över till Ingrid med en blinkning, en blinkning till före "Nu."."""
    import numpy as np
    u = smooth(float(np.clip((k - 5) / 6, 0, 1)))
    blink = max(0, 1 - abs(k - 8) / 2.5, 1 - abs(k - 34) / 2.5)
    return [.8 + .19 * u, .5 - .98 * u, blink, -.7]


def door(look, k, mouth, text, lively=True):
    """Som i Tempo 18, med Emmas blick och en kamera som glider ut den sista biten till bildens eget utsnitt."""
    import cv2 as cv
    import numpy as np
    f = look.f
    rows = len(t18.json.loads((d / 'faces.json').read_text())) - EXTRA
    idx = round(f.C[look.typ.timeline[INSERT]][0], 4)
    keep = look.ingrid, f.f.lips[idx], list(f.f.poses[idx, 'E'][9:13])
    look.ingrid = lambda im, j, *rest: keep[0](im, rows + k, *rest)
    f.f.lips[idx] = ('E', mouth)
    f.f.poses[idx, 'E'][9:13] = eyes(k) if lively else [.99, -.48, max(0, 1 - abs(k - 20) / 2.5), -.7]
    im = look.frame(INSERT).copy()
    look.ingrid, f.f.lips[idx] = keep[:2]
    f.f.poses[idx, 'E'][9:13] = keep[2]
    z = 1 + DRIFT * (1 - np.sin(np.pi / 2 * k / (EXTRA - 1))) if lively else 1
    if z > 1:
        x, y = CENTRE
        im = cv.warpAffine(im, np.float32([[z, 0, x * (1 - z)], [0, z, y * (1 - z)]]), im.shape[1::-1], flags=cv.INTER_LANCZOS4)
    return t18.titled(look, im, INSERT, text)


def shots(look):
    """Rutorna för de fyra styckena, och första rutan ritad som förut."""
    before = t18.door_old(look)
    lips = t18.mouths(t18.placed(t18.DOOR), range(INSERT, INSERT + EXTRA), [m for m in before.values() if m[0] > .5])
    yield INSERT, door(look, 0, lips[INSERT], t18.cue(t18.DOOR, INSERT), lively=False), \
        (door(look, n - INSERT, lips[n], t18.cue(t18.DOOR, n)) for n in range(INSERT, INSERT + EXTRA))

    def drawn(n, on):
        new[0] = on
        im = look.frame(n - EXTRA).copy()
        new[0] = False
        return im
    for a, b in GOPS:
        yield a, drawn(a, False), (drawn(n, True) for n in range(a, b))


def splice(t15):
    import cv2 as cv
    import numpy as np
    pieces = {a - GONE: (b - GONE, d / f'n18-{a}.mp4') for a, b in [(INSERT, INSERT + EXTRA), *GOPS]}
    cuts = sorted({n for a, (b, _) in pieces.items() for n in (a, b)})
    t15.ff('-i', v19, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', ','.join(map(str, cuts)),
           '-reset_timestamps', '1', '-segment_format', 'mp4', d / 'c20-%03d.mp4')
    queue = [(pieces[a][1] if a in pieces else d / f'c20-{i:03d}.mp4', b - a) for i, (a, b) in enumerate(zip([0, *cuts], [*cuts, 5077]))]
    for file, n in queue:
        assert int(t15.probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join20.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))
    t15.ff('-f', 'concat', '-safe', '0', '-i', d / 'join20.txt', '-i', v19, '-map', '0:v', '-map', '1:a', '-c', 'copy',
           '-video_track_timescale', '24000', '-movflags', '+faststart', d / 'joined20.mp4')
    shutil.copyfile(v19.with_suffix('.srt'), d / 'joined20.srt')
    # Utanför styckena är bilden orörd. I styckena ligger orörda ytor kvar på samma nivå.
    old, film, drift = cv.VideoCapture(str(v19)), cv.VideoCapture(str(d / 'joined20.mp4')), {}
    for n in range(5077):
        (ok, p), (fine, im) = old.read(), film.read()
        assert ok and fine, n
        a = max((a for a in pieces if a <= n), default=None)
        if a is None or n >= pieces[a][0]:
            assert np.array_equal(p, im), n
        elif n == INSERT + EXTRA - 1 - GONE or n >= GOPS[0][0] - GONE:
            part = (im.astype('int16') - p)[slice(None) if n < 4000 else slice(1500, 1900)]    # kropparna i gatubilden rörs inte
            drift[n] = abs(float(part[abs(part - np.median(part)) <= 2].mean()))
    assert not film.read()[0]
    worst = max(drift, key=drift.get)
    assert drift[worst] < .5, (worst, drift[worst])
    print(f'5077 rutor, bilden utanför de fyra styckena identisk med Tempo 19, {len(drift)} jämförda rutor inom '
          f'{drift[worst]:.2f} nivåer (störst i ruta {worst}), ljudet kopierat', flush=True)


if __name__ == '__main__':
    import cv2 as cv
    import numpy as np
    print(d, flush=True)
    t15 = t18.load('Tempo-v15')
    look, regi14 = t15.t14.stage()
    regi14.install()
    print('närbild mot helbild: skala, panorering per ruta, träffar', street(look), flush=True)
    if '--prov' in sys.argv:
        new[0] = True
        qs = [*range(STREET, STREET + 40, 3), 4856, 4868, 4900]
        small = lambda im: cv.resize(im, (270, 480), interpolation=cv.INTER_AREA)
        cv.imwrite(str(d / 'prov20-gata.jpg'), np.hstack([small(look.frame(q)) for q in qs]), [cv.IMWRITE_JPEG_QUALITY, 85])
        cv.imwrite(str(d / 'prov20-ingrid.jpg'), np.hstack([look.frame(q)[500:1300] for q in (STREET + 8, 4856, 4900)]), [cv.IMWRITE_JPEG_QUALITY, 88])
        new[0] = False
        lips = {n: t18.CLOSED for n in range(INSERT, INSERT + EXTRA)}
        cv.imwrite(str(d / 'prov20-dorr.jpg'), np.hstack([small(door(look, k, t18.CLOSED, None)) for k in (0, 3, 6, 8, 10, 14, 24, 34, 44, 53)]),
                   [cv.IMWRITE_JPEG_QUALITY, 85])
        sys.exit()
    for a, first, frames in shots(look):
        t18.piece(t15, a, first, frames)
    splice(t15)
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined20' + suffix), target.with_suffix(suffix))
        print(target)
