"""Tempo 13. Tredje granskningsrundan: basisten rör sig, blinkar och får hjärtan omkring sig,
och Emmas hår i närbilderna 3:10 till 3:21 får samma korn som i resten av filmen."""
from pathlib import Path

import cv2 as cv
import numpy as np

here = Path(__file__).resolve().parent
# Scenrutor där Emma står ensam i bild ur T39 ruta 95, förstorad tre gånger.
CLOSE = ((4522, 4567), (4591, 4680), (4712, 4781))
# Kornet hämtas ur en vanlig närbild av Emma: scenruta och ett stycke ostört hår i slutbilden. Huvudet är lika stort där.
USUAL = 1060, np.s_[900:1125, 125:315]


STATE = {}


def close(q):
    return any(a <= q < b for a, b in CLOSE)


def hairmask(source):
    """Emmas hår i tagningsrutan, med samma urval som paper.finish_hair gör för T39. Två lager, se slutet."""
    b, g, r = cv.split(source[:255, :622, :3].astype('int16'))
    m = ((r > g + 14) & (r < 109) & (g < 61) & (b < 86) & (r - g < 67)).astype('uint8')
    m = cv.morphologyEx(m, cv.MORPH_CLOSE, np.ones((7, 7), 'uint8'))
    m = cv.morphologyEx(m, cv.MORPH_OPEN, np.ones((5, 5), 'uint8'))
    n, lab, st, _ = cv.connectedComponentsWithStats(m)
    full = np.zeros(source.shape[:2], 'float32')
    full[:255, :622] = lab == 1 + st[1:, 4].argmax()
    # Det röda märket i håret är ett hål i urvalet. Fyll små hål, men aldrig luggens springor mot pannan.
    n, lab, st, _ = cv.connectedComponentsWithStats((full == 0).astype('uint8'), connectivity=4)
    holes = np.isin(lab, [i for i in range(1, n) if st[i, 4] < 300])
    full[holes] = 1
    # Andra lagret är håret utan märket och dess kant. Bara det får ge färg åt den utjämnade ytan.
    return np.dstack([full, full * (1 - cv.dilate(holes.astype('uint8'), np.ones((5, 5), 'uint8')))])


def field(frame):
    """Hårets korn i den vanliga närbilden, som kvot mot sin omgivning, lagt sida vid sida över T39 i tre gånger storlek."""
    g = cv.cvtColor(frame[USUAL[1]], cv.COLOR_BGR2GRAY).astype('float32')
    g /= cv.GaussianBlur(g, (0, 0), 6)
    return np.pad(g, ((0, 255 * 3 - g.shape[0]), (0, 622 * 3 - g.shape[1])), 'symmetric')


def speckle(im, mask, face, scale, grain):
    """Jämna ut hårslingorna och lägg kornet i slutbildens upplösning.

    mask är håret i två lager, face det kodritade ansiktet och grain kornet, alla i slutbildens rutnät.
    scale är tagningens förstoring."""
    mask, pure = mask[:, :, 0], mask[:, :, 1]
    ys, xs = np.nonzero(mask > .01)
    box = np.s_[max(0, ys.min() - 8):ys.max() + 9, max(0, xs.min() - 8):xs.max() + 9]
    part, m, keep = im[box].astype('float32'), mask[box], 1 - face[box]
    # Kantljuset och konturen ligger kvar: vikten börjar en och en halv pixel innanför kanten.
    w = np.clip((cv.GaussianBlur(m, (0, 0), 1.5 * scale) - .62) / .25, 0, 1) * keep
    inside = (w > 0) * pure[box]
    even = cv.GaussianBlur(part * inside[:, :, None], (0, 0), 4 * scale) / np.maximum(
        cv.GaussianBlur(inside, (0, 0), 4 * scale), 1e-3)[:, :, None]
    new = even * grain[box][:, :, None]
    im[box] = np.clip(part + w[:, :, None] * (new - part), 0, 255).round().astype('uint8')


def install():
    import look
    import regi12
    f, e = look.f, look.e
    if getattr(f, 'revision13', False):
        return   # en arbetsprocess ritar flera stycken
    regi12.install()
    f.revision13 = True
    state = STATE

    # Rundad kontur, som för T34 i Tempo 12. Bara i närbilderna: i tvåbilden ska Ingrids hårslingor vara kvar.
    matte = f.matte
    f.matte = lambda k, t: regi12.smooth(matte(k, t)) if k == 'T39' and t == 95 and close(look.current) else matte(k, t)

    draw = f.f.draw

    def traced(bg, *a, **k):
        # Glasögon och ögonbryn ritas över håret. Spara var, så att kornet inte läggs på dem.
        before = bg.copy() if close(look.current) else None
        out = draw(bg, *a, **k)
        if before is not None:
            state['face'] = (bg != before).any(2)
        return out
    f.f.draw = traced

    letter = e.redraw

    def texture(im, layers, zoom, cx, cy):
        letter(im, layers, zoom, cx, cy)
        for k, t, z, dx, dy in layers:
            if k == 'T39' and t == 95 and z > 3:
                if 'mask' not in state:
                    state['mask'] = hairmask(f.cel(k, t))
                s = .75 * zoom * z
                ox, oy = 1.5 * zoom * dx + 1080 * (1 - zoom) * cx, 1.5 * zoom * dy + 1920 * (1 - zoom) * cy
                mask = cv.warpAffine(state['mask'], np.float32([[s, 0, ox], [0, s, oy]]), (1080, 1920))
                u = 1.5 * zoom
                face = cv.warpAffine(state['face'].astype('float32'), np.float32(
                    [[u, 0, 1080 * (1 - zoom) * cx], [0, u, 1920 * (1 - zoom) * cy]]), (1080, 1920))
                face = np.clip(2 * cv.GaussianBlur(cv.dilate(face, np.ones((5, 5), 'uint8')), (0, 0), 1.5), 0, 1)
                grain = cv.warpAffine(state['grain'], np.float32([[s / 3, 0, ox], [0, s / 3, oy]]), (1080, 1920),
                                       borderValue=1)
                speckle(im, mask, face, s, grain)
    e.redraw = texture

    paint = look.frame

    def frame(q):
        if close(q) and 'grain' not in state:
            state['grain'] = field(paint(USUAL[0]))
        return paint(q)
    look.frame = frame


def sprite(colour, seed):
    """Ett pappershjärta, 96 × 96 med hjärtat 64 brett. BGR och täckning var för sig."""
    t = np.linspace(0, 2 * np.pi, 120)
    x, y = 16 * np.sin(t) ** 3, -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
    a = np.zeros((96, 96), 'uint8')
    cv.fillPoly(a, [np.int32((np.stack([x, y + 2.5], 1) * 2 + 48) * 16)], 255, cv.LINE_AA, 4)
    grain = cv.GaussianBlur(np.random.default_rng(seed).normal(0, 1, (96, 96)).astype('float32'), (0, 0), .8)
    return np.float32(colour) * (1 + .07 * grain[:, :, None]), a.astype('float32') / 255


# x, y och bredd i stillbildens pixlar, första ruta, lutning i radianer, färg.
# De stannar under textrutan även när de har stigit färdigt.
HEARTS = [(628, 524, 54, 1, .20, (112, 96, 232)), (140, 566, 48, 3, -.24, (132, 118, 238)),
          (730, 646, 38, 6, .30, (132, 118, 238)), (215, 458, 32, 9, -.12, (112, 96, 232)),
          (692, 442, 28, 12, .10, (158, 146, 242))]


def gig(title):
    """1:42. Basisten på scen: långsam åkning mot ansiktet, en blinkning och hjärtan som stiger runt honom."""
    a = cv.imread(str(here.parent / 'Tempo-v10' / 'Basisten.png'))
    grey = cv.cvtColor(a, cv.COLOR_BGR2GRAY)
    y, x = np.indices(grey.shape, dtype='float32')
    eye, lids = np.zeros(grey.shape, bool), []
    # Ögonlockens streck och pupillerna under dem, mätta i stillbilden: streckets ändar, pupillens mitt.
    for (x0, y0, x1, y1), (px, py) in (((313.75, 622.5, 373.75, 602.5), (359.25, 616.75)),
                                       ((413, 588, 460.5, 571.25), (444.25, 586.25))):
        u = np.clip(((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        eye |= (np.hypot(x - x0 - u * (x1 - x0), y - y0 - u * (y1 - y0)) < 5) | (np.hypot(x - px, y - py) < 14)
        lids.append(((x0, y0 + 1.5), (x1, y1 + 1.5)))
    dark = eye & (grey < 110)
    # Blundar han är bara strecken kvar, en aning lägre. Huden under fylls från omgivningen.
    shut = cv.inpaint(a, cv.dilate(dark.astype('uint8'), np.ones((5, 5), 'uint8')) * 255, 4, cv.INPAINT_TELEA)
    for ends in lids:
        cv.line(shut, *(tuple(round(v * 16) for v in p) for p in ends), np.median(a[dark], 0).tolist(), 5, cv.LINE_AA, 4)
    hearts = [sprite(c, i) for i, (*_, c) in enumerate(HEARTS)]
    sx, sy = 1080 / a.shape[1], 1920 / a.shape[0]
    for n in range(32):
        blink = float(np.interp(n, [13, 14, 16, 17], [0, 1, 1, 0]))
        z = cv.addWeighted(a, 1 - blink, shut, blink, 0).astype('float32')
        cover, colour = np.zeros(a.shape[:2], 'float32'), np.zeros(a.shape, 'float32')
        for (hx, hy, size, start, turn, _), (art, alpha) in zip(HEARTS, hearts):
            age = n - start
            if age < 0:
                continue
            grow = min(1, age / 5)
            s = size / 64 * (1 + .18 * np.sin(np.pi * grow)) * grow ** .5
            ang = turn + .10 * np.sin(age / 5 + hx)
            c, si = s * np.cos(ang), s * np.sin(ang)
            cx, cy = hx + 5 * np.sin(age / 6 + hy), hy - 2.3 * age + .018 * age * age
            M = np.float32([[c, si, cx - 48 * c - 48 * si], [-si, c, cy + 48 * si - 48 * c]])
            al = cv.warpAffine(alpha, M, cover.shape[::-1]) * min(1, (age + 1) / 3) * .96
            col = cv.warpAffine(art, M, cover.shape[::-1], borderMode=cv.BORDER_REPLICATE)
            colour = colour * (1 - al[:, :, None]) + col * al[:, :, None]
            cover = cover + al * (1 - cover)
        shadow = cv.GaussianBlur(cv.warpAffine(cover, np.float32([[1, 0, 3], [0, 1, 5]]), cover.shape[::-1]), (0, 0), 4)
        z = z * (1 - .38 * shadow * (1 - cover))[:, :, None]
        z = z * (1 - cover[:, :, None]) + colour
        # Samma takt som åkningarna i Tempo 12. Första rutan är stillbilden som den var.
        zoom = 1 + .045 * n / 31
        M = np.float32([[sx * zoom, 0, .5 * sx - .5 + 1080 * (1 - zoom) * .42],
                        [0, sy * zoom, .5 * sy - .5 + 1920 * (1 - zoom) * .36]])
        im = cv.warpAffine(np.clip(z, 0, 255).round().astype('uint8'), M, (1080, 1920), flags=cv.INTER_LANCZOS4,
                           borderMode=cv.BORDER_REPLICATE)
        yield title(im, 2452 + n)
