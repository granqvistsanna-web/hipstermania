"""Bygg 001 Tempo 21: Emmas hakskugga i gatubilden ritad som Ingrids.

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
TEMPO18=<kopia av Tempo 18:s färdiga arbetsmapp> python3 -B Tempo-v21/bygg.py [--publish]

Tempo 20 med gatubilden utanför Pustervik (3:21 till 3:25) ombyggd. Ljudet kopieras orört.
Ingrid har ett skarpt, platt skuggband under hakan. Emma hade bara en svag toning. Nu får Emma
samma band: käklinjen mäts i varje ruta, och bandet under den fylls med Ingrids skuggton.
Ljussteget i produktion/ljus lägger ingen andra skugga där, eftersom det hoppar över målad hud.
"""
import importlib.util
import shutil
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
prod = here.parents[4]
v20 = prod / '001-TikTok-Tempo-v20-polerad.mp4'
target = prod / '001-TikTok-Tempo-v21-polerad.mp4'
spec = importlib.util.spec_from_file_location('bygg20', here.parent / 'Tempo-v20' / 'bygg.py')
t20 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t20)
d, t18, GOPS, GONE, EXTRA = t20.d, t20.t18, t20.GOPS, t20.GONE, t20.EXTRA

# Skuggtonen i BGR. Ingrids band är (84, 108, 205). Samma kontrast mot Emmas mörkare hals ger (72, 99, 197). Mitt emellan.
TONE = (78, 104, 201)
DEPTH, NEAR = 8.5, 3                        # bandets höjd i ansiktsenheter, grannrutor åt varje håll


def skin(im):
    b, g, r = [im[:, :, k].astype('f') for k in range(3)]
    return (r > 185) & (g > 95) & (g < 182) & (r - g > 45) & (b < 165)


def jaw(im, x, y, z):
    """Käklinjens punkter (u, v) i ansiktsenheter, den längsta sammanhängande biten."""
    import cv2 as cv
    import numpy as np
    c0, c1, r0, r1 = int(x - 50 * z), int(x + 32 * z), int(y + 50 * z), int(y + 72 * z)
    roi = im[r0:r1, c0:c1]
    g = cv.blur(roi[:, :, 1].astype('f'), (5, 1))
    s = skin(roi)
    step = np.where(s[:-7] & s[7:], (g[4:] - g[:-4])[2:-1], 0)     # rad r+2 mot r-2, hud tre rader över och fyra under
    cols = np.flatnonzero(step.min(0) < -12)
    u, v = (cols + c0 - x) / z, (step.argmin(0)[cols] + 3 + r0 - y) / z
    for _ in range(3):
        keep = np.abs(np.polyval(np.polyfit(u, v, 2), u) - v) < 1
        u, v = u[keep], v[keep]
    run = max(np.split(np.arange(len(u)), np.flatnonzero(np.diff(u) > 4 / z) + 1), key=len)
    assert len(run) >= 15, 'ingen käklinje'
    return u[run], v[run]


def curves(points):
    """En kurva per ruta. Där huvudet är stilla delar grannrutorna på mätningen, så att kanten inte darrar."""
    import numpy as np
    out = []
    for n, (u, v) in enumerate(points):
        near = points[max(0, n - NEAR):n + NEAR + 1]
        k = np.polyfit(np.concatenate([p[0] for p in near]), np.concatenate([p[1] for p in near]), 2)
        if np.median(np.abs(np.polyval(k, u) - v)) > .4:   # huvudet vrids: lita på rutans egen linje
            k = np.polyfit(u, v, 2)
        left, right = np.median([[p[0].min(), p[0].max()] for p in near], 0)
        out.append((k, max(left, u.min()), min(right, u.max())))
    return out


def shade(im, x, y, z, k, left, right):
    """Fyll bandet under käklinjen med skuggtonen. Ger antalet skuggade pixlar."""
    import cv2 as cv
    import numpy as np
    h, w = im.shape[:2]
    cols = np.arange(max(0, int(x + (left - 16) * z)), min(w, int(x + (right + 3) * z)))
    u = (cols - x) / z
    inside = np.clip(u, left, right)
    top = y + z * (np.polyval(k, inside) + np.polyval(np.polyder(k), inside) * (u - inside)) + 2.5     # strax under linjen, rak förlängning utanför
    s = skin(im)
    rows = np.clip(top.astype(int), 6, h - 8)
    neck = s[rows - 4, cols] & s[rows + 6, cols]           # hud både över och under: kinden går över i halsen
    on = (u >= left) & (u <= right)
    a, b = np.flatnonzero(on)[[0, -1]]
    for c in range(a - 1, -1, -1):
        on[c] = on[c + 1] and neck[c]
    for c in range(b + 1, len(cols)):
        on[c] = on[c - 1] and neck[c]
    r0, r1 = max(0, int(top.min() - 2)), min(h, int(top.max() + DEPTH * z + 3))
    rr = np.arange(r0, r1)[:, None].astype('f')
    alpha = np.clip(rr - top + .5, 0, 1) * np.clip(top + DEPTH * z - rr + .5, 0, 1) * on
    alpha *= cv.blur(s[r0:r1, cols[0]:cols[-1] + 1].astype('f'), (3, 3))
    patch = im[r0:r1, cols[0]:cols[-1] + 1].astype('f')
    tone = np.minimum(patch, np.float32(TONE))
    im[r0:r1, cols[0]:cols[-1] + 1] = np.rint(patch + (tone - patch) * alpha[:, :, None])
    return int((alpha > .5).sum())


def street(look):
    """Gatubildens rutor med Emmas skuggband, och första rutan i varje stycke ritad som förut."""
    seen, draw = {}, look.f.f.draw

    def face(bg, role, i, x, y, z, *rest):
        seen.update(at=(x, y, z), layer=bg.shape[0])
        return draw(bg, role, i, x, y, z, *rest)
    look.f.f.draw = face

    def drawn(n, on):
        t20.new[0] = on
        im = look.frame(n - EXTRA).copy()
        t20.new[0] = False
        return im
    before = {a: drawn(a, False) for a, _ in GOPS}
    frames, at = {}, {}
    for n in range(GOPS[0][0], GOPS[-1][1]):
        frames[n] = drawn(n, True)
        at[n] = [v * frames[n].shape[0] / seen['layer'] for v in seen['at']]
    fits = curves([jaw(frames[n], *at[n]) for n in frames])
    size = [shade(frames[n], *at[n], *fit) for n, fit in zip(frames, fits)]
    assert min(size) > 600 and max(size) < 6000, (min(size), max(size))        # ett band över halsen, inget annat
    print(f'skuggband i {len(size)} rutor, {min(size)} till {max(size)} pixlar', flush=True)
    return [(a, before[a], (frames[n] for n in range(a, b))) for a, b in GOPS]


def splice(t15):
    import cv2 as cv
    import numpy as np
    pieces = {a - GONE: (b - GONE, d / f'n18-{a}.mp4') for a, b in GOPS}
    cuts = sorted({n for a, (b, _) in pieces.items() for n in (a, b)})
    t15.ff('-i', v20, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', ','.join(map(str, cuts)),
           '-reset_timestamps', '1', '-segment_format', 'mp4', d / 'c21-%03d.mp4')
    queue = [(pieces[a][1] if a in pieces else d / f'c21-{i:03d}.mp4', b - a) for i, (a, b) in enumerate(zip([0, *cuts], [*cuts, 5077]))]
    for file, n in queue:
        assert int(t15.probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join21.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))
    t15.ff('-f', 'concat', '-safe', '0', '-i', d / 'join21.txt', '-i', v20, '-map', '0:v', '-map', '1:a', '-c', 'copy',
           '-video_track_timescale', '24000', '-movflags', '+faststart', d / 'joined21.mp4')
    shutil.copyfile(v20.with_suffix('.srt'), d / 'joined21.srt')
    # Utanför gatubilden är bilden orörd. I gatubilden har bara Emmas hals ändrats.
    old, film, worst, band = cv.VideoCapture(str(v20)), cv.VideoCapture(str(d / 'joined21.mp4')), 0, []
    for n in range(5077):
        (ok, p), (fine, im) = old.read(), film.read()
        assert ok and fine, n
        if not cuts[0] <= n < cuts[-1]:
            assert np.array_equal(p, im), n
            continue
        step = im.astype('int16') - p
        change = np.abs(step).max(2)
        rows, cols = np.nonzero(change > 24)
        neck = (rows > 1150) & (rows < 1450) & (cols < 520)
        assert neck.sum() > 300 and (~neck).sum() < 20, (n, neck.sum(), (~neck).sum())      # enstaka pixlar utanför är kodningsbrus
        worst, band = max(worst, abs(float(step[:1100].mean()))), band + [int(neck.sum())]
    assert not film.read()[0] and worst < .5, worst
    print(f'5077 rutor, bilden utanför gatubilden identisk med Tempo 20, i gatubilden ändras bara Emmas hals '
          f'({min(band)} till {max(band)} pixlar per ruta, resten inom {worst:.2f} nivåer), ljudet kopierat', flush=True)


if __name__ == '__main__':
    print(d, flush=True)
    t15 = t18.load('Tempo-v15')
    look, regi14 = t15.t14.stage()
    regi14.install()
    t20.street(look)
    for a, first, frames in street(look):
        t18.piece(t15, a, first, frames)
    splice(t15)
    if '--publish' in sys.argv:
        for suffix in ('.mp4', '.srt'):
            assert not target.with_suffix(suffix).exists(), 'publicerad fil skrivs inte över'
            shutil.copyfile(d / f'joined21{suffix}', target.with_suffix(suffix))
        print(target, flush=True)
