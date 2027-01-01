"""Regi för 001 Tempo 14. Bygger på Tempo 13 och hämtar finklippets närmare överlämning och skål.

1. 0:13–0:18 och 3:06–3:09: Emma ur sin egen tagning och Ingrid ur T45, flyttade mot varandra
   (001-Finklipp/Montage/overlamna.py), burkarna stämplade av finklippets burkar.py.
2. 1:58–2:02: en enda bakgrundsbild genom åkningen (tempoFlow.sweep).
3. Ingen tagning spelas långsammare än den spelades in: unslow() nedan, sparad i utan-slowmotion.json.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'Tempo-v13')]
import regi13

FINE = HERE.parents[1] / '001-Finklipp/Montage'
TABLE = HERE / 'utan-slowmotion.json'
forget = None     # tömmer scenens minne av frilagda tagningsrutor, sätts av bygg.py
REST = 8          # så många stilla rutor i rad är en vilopose, inte en långsam rörelse


def unslow(ts):
    """Samma poser i samma ordning, men aldrig långsammare än inspelat: spela i takt och vila sedan.

    ts är en tagnings rutnummer, en per filmruta. Ett långsamt stycke består bara av steg om noll och ett.
    Det börjar och slutar i samma pose som förut, så allt runt omkring ligger kvar."""
    ts = list(ts)
    d = [b - a for a, b in zip(ts, ts[1:])]
    n = len(d)
    rest = [False] * n
    i = 0
    while i < n:
        if d[i]:
            i += 1
            continue
        k = i
        while k < n and not d[k]:
            k += 1
        if k - i >= REST or i == 0 or k == n:
            rest[i:k] = [True] * (k - i)
        i = k
    out = ts[:]
    i = 0
    while i < n:
        if rest[i] or abs(d[i]) > 1:
            i += 1
            continue
        k = i
        sign = d[i] or next((x for x in d[i:] if x), 0)
        while k < n and not rest[k] and d[k] in (0, sign):
            k += 1
        moved = sum(d[i:k]) * sign
        for m in range(i, k):
            out[m + 1] = ts[i] + sign * min(m + 1 - i, moved)
        i = max(k, i + 1)
    return out


def table(frames):
    """frames: {q: [j, [tagning, ruta, ...], ...]} ur scenen. Ger {(tagning, j): ruta} där takten ändras."""
    runs, live, new = [], {}, {}
    for q in sorted(frames):
        j, seen = frames[q][0], {}
        for layer in frames[q][1:]:
            seen[layer[0]] = None if layer[0] in seen else layer[1]     # två halvor av samma tagning har redan rätt takt
        seen = {k: t for k, t in seen.items() if t is not None}
        for k in [k for k in live if k not in seen or q - 1 not in frames]:
            runs.append((k, live.pop(k)))
        for k, t in seen.items():
            live.setdefault(k, []).append((j, t))
    runs += list(live.items())
    for k, run in runs:
        old = [t for _, t in run]
        for (j, _), a, b in zip(run, old, unslow(old)):
            if a != b:
                new[k, j] = b
    return new


def slow(ts):
    """Antal filmrutor där tagningen fortfarande går långsammare än inspelat."""
    return sum(a != b for a, b in zip(ts, unslow(ts)))


def unmarked(z, clean, lid):
    """Ta bort tagningens tecknade gnistor ovanför Ingrids lock. Jackan står still där och hämtas ur en ren ruta."""
    import cv2 as cv
    x, y = round(lid[0]), round(lid[1])
    box = slice(y - 68, y - 22), slice(x - 48, x - 2)
    marks = (cv.absdiff(z[box], clean[box]).max(2) > 22).astype('uint8')
    z[box][cv.dilate(marks, None, iterations=2) > 0] = clean[box][cv.dilate(marks, None, iterations=2) > 0]
    return z


def install():
    import look
    f, e = look.f, look.e
    if f.revision14:
        return
    regi13.install()
    f.revision14 = True
    sys.path.append(str(FINE))          # sist: bara moduler som saknas i Regi hämtas därifrån
    import burkar, nara, overlamna
    from typotempo import timeline

    cel = f.cel
    def closer(k, t):
        if k == 'T09' or k == 'T39' and t < 50:
            return overlamna.pair(k, t)
        if k != 'T45':
            return cel(k, t)
        z = nara.settle(cel(k, t).copy())
        return unmarked(z, cel(k, 24), list(burkar.original(k, t))[1]) if 26 < t < 45 else z
    f.cel = closer
    if forget:
        forget()      # rutor som redan frilagts med Tempo 13:s regi får inte följa med
    if TABLE.exists():
        f.retime.update({(k, int(j)): t for k, j, t in json.loads(TABLE.read_text())})

    redraw = e.redraw
    def cans(im, layers, zoom, cx, cy):
        j = timeline[look.current]
        own = [x for x in layers if x[0] in ('T09', 'T45') or x[0] == 'T39' and 4775 <= j < 4845]
        redraw(im, [x for x in layers if x not in own], zoom, cx, cy)
        for n, (k, t, z, dx, dy) in enumerate(own):
            # Ingrids halva av skålen läggs först, Emmas sist.
            which = 1 - n if k == 'T45' else None
            burkar.draw(im, k, t, 1.5 * zoom * z, 1.5 * zoom * dx + (1 - zoom) * cx * 1080,
                        1.5 * zoom * dy + (1 - zoom) * cy * 1920, f.cel(k, t), look.props.stamp, which)
    e.redraw = cans


if __name__ == '__main__':
    # Självkontroll av takten: långsamt stycke spelas i takt och vilar, snabbt och vila rörs inte.
    assert unslow([0, 0, 0, 1, 1, 2, 3, 3, 4, 9, 9]) == [0, 0, 0, 1, 2, 3, 4, 4, 4, 9, 9]
    assert unslow([9, 8, 8, 7, 7, 6]) == [9, 8, 7, 6, 6, 6]
    assert unslow([0, 2, 4, 6, 6, 6, 6, 6, 6, 6, 6, 6, 7, 8]) == [0, 2, 4, 6, 6, 6, 6, 6, 6, 6, 6, 6, 7, 8]
    assert slow([5, 6, 7, 8]) == 0 and slow([5, 5, 6, 6, 7]) == 1
    print('ok')
