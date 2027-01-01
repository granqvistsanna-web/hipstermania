"""Bygg 001 Tempo 14 ur Tempo 13. Ändrade tagningar ritas om mellan nyckelbilder, resten kopieras.

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
python3 -B Tempo-v14/bygg.py [--takt] [--publish]

--takt mäter scenen på nytt, skriver utan-slowmotion.json och omtag.json och slutar där.
Ljudet och SRT kommer oförändrade från Tempo 13. Utan --publish stannar filmen i arbetsmappen.
Sätt TEMPO14 för att återanvända en arbetsmapp, och --prepared om den redan har ansikten och ljus.
"""
import multiprocessing
import importlib.util
import json
import os
import shutil
import subprocess as sp
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
os.environ['TEMPO13'] = os.environ.get('TEMPO14') or tempfile.mkdtemp(prefix='hip001v14-')
spec = importlib.util.spec_from_file_location('tempo13', here.parent / 'Tempo-v13' / 'bygg.py')
t13 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t13)
sys.path.insert(2, str(here))
t12, t11, d, ff, probe = t13.t12, t13.t11, t13.d, t13.ff, t13.probe
v13 = t13.target
target = v13.with_name('001-TikTok-Tempo-v14-polerad.mp4')
PIECES = here / 'omtag.json'
ENCODE = .3       # uppmätt: ett omkodat stycke blir så här mycket ljusare i Y än mätningen på första rutan säger
FRAMES, INSERT, EXTRA = 5119, 3698, 54      # rutorna från 3752 ligger 54 senare än på scenens klocka


def stage():
    import bygg as tempo10
    import regi14
    look = tempo10.stage()
    if hasattr(look.f.matte, 'cache_clear'):
        regi14.forget = look.f.matte.cache_clear        # innan Tempo 12 och 13 lägger sina lager utanpå
    regi14.regi13.install()
    return look, regi14


def layers(look):
    """Vilken ruta ur vilken tagning som ligger var, för varje scenruta. Kropparna målas inte."""
    f, out = look.f, {}
    paint, look.sourceblend = look.sourceblend, lambda *a, **k: None
    for q in range(48, FRAMES - EXTRA):
        look.current = q
        j = look.typ.timeline[q]
        if j >= 5324:
            break
        try:
            f.single(j)
        except (AttributeError, TypeError):
            continue                            # rutor som läses färdiga från fil
        out[q] = [j] + [[k, int(t), round(float(z), 3), round(float(dx), 1), round(float(dy), 1)] for k, t, z, dx, dy in f.layers]
    look.sourceblend = paint
    return out


def takt():
    """Mät takten i Tempo 13 och 14, skriv tabellen som tar bort slowmotion och listan över omtagningar."""
    look, regi14 = stage()
    f = look.f
    before = layers(look)
    regi14.TABLE.unlink(missing_ok=True)
    regi14.install()
    new = regi14.table(layers(look))
    regi14.TABLE.write_text(json.dumps(sorted([k, j, t] for (k, j), t in new.items())))
    f.retime.update(new)
    after = layers(look)
    left = sum(regi14.slow(ts) for ts in runs(after).values())
    assert not left, left
    look.f.revision14 = False               # arbetarna nedan ärver inte den här processens regi
    changed = sorted(q + (EXTRA if q >= INSERT else 0) for q in after if after[q] != before.get(q))
    keys = sorted({int(row.split(',')[0]) // 1000 for row in probe(v13, 'v', 'packet=pts,flags') if 'K' in row} | {FRAMES})
    pieces = sorted({(max(k for k in keys if k <= n), min(k for k in keys if k > n)) for n in changed})
    # Scenen kan inte rita allt som finns i filmen, till exempel infällda bildkort. Sådana stycken lämnas orörda.
    with multiprocessing.Pool(4) as pool:
        alike = pool.map(same, pieces, chunksize=1)
    kept = [pair for pair, share in zip(pieces, alike) if share > 3]
    spans = []
    for a, b in (pair for pair in pieces if pair not in kept):
        # Stycken intill varandra hör till samma bild och får en gemensam nivå.
        if spans and spans[-1][1] == a:
            spans[-1][1] = b
        else:
            spans.append([a, b])
    PIECES.write_text(json.dumps({'changed': changed, 'pieces': spans, 'kept': kept}))
    print(len(new), 'rutor får ny takt,', len(changed), 'rutor ändras,', len(spans), 'stycken ritas om,',
          'orörda eftersom scenen inte återger dem:', kept)


def same(pair):
    """Största andel bildpunkter, i procent, där scenen med Tempo 13:s regi skiljer sig från Tempo 13."""
    import cv2 as cv
    import numpy as np
    a, b = pair
    look, _ = stage()
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', v13, '-vf',
                           f"select='between(n\\,{a}\\,{b - 1})',scale=270:480:in_color_matrix=bt709,format=bgr24",
                           '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'])
    old = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270, 3).astype('int16')
    worst = 0
    for n in range(a, b):
        im = cv.resize(look.frame(n - EXTRA if n >= INSERT + EXTRA else n), (270, 480), interpolation=cv.INTER_AREA)
        diff = (im.astype('int16') - old[n - a]).mean(2)
        worst = max(worst, float((abs(diff - np.median(diff)) > 10).mean()) * 100)
    return worst


def runs(frames):
    out, live = {}, {}
    for q in sorted(frames):
        seen = {}
        for layer in frames[q][1:]:
            seen[layer[0]] = None if layer[0] in seen else layer[1]     # två halvor av samma tagning räknas inte
        for k in [k for k in live if k not in seen or q - 1 not in frames]:
            del live[k]
        for k, t in seen.items():
            if t is not None:
                out.setdefault((k, live.setdefault(k, q)), []).append(t)
    return out


def shoot(pair):
    import numpy as np
    a, b = pair
    look, regi14 = stage()
    scene = lambda n: look.frame(n - EXTRA if n >= INSERT + EXTRA else n)

    def planes(raw):
        return np.split(np.frombuffer(raw, np.uint8).astype('int16'), [1920 * 1080, 1920 * 1080 + 960 * 540])
    # Nivån i Tempo 13 varierar mellan stycken. Mät den på styckets första ruta, ritad som i Tempo 13.
    same = sp.run(['ffmpeg', '-v', 'error', *t11.PIPE, '-vf', t11.COLOUR + 'format=yuv420p', '-f', 'rawvideo', '-'],
                  input=scene(a).tobytes(), stdout=sp.PIPE, check=True).stdout
    was = sp.check_output(['ffmpeg', '-v', 'error', '-ss', str(a / 24), '-i', v13, '-frames:v', '1',
                           '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'])
    step = []
    for old, new in zip(planes(was), planes(same)):
        diff = old - new
        step.append(float(diff[abs(diff - np.median(diff)) <= 2].mean()))
    step[0] -= ENCODE
    y, u, v = (round(x * 256) for x in step)
    grade = t11.COLOUR + f'format=yuv420p16le,lutyuv=y=val{y:+d}:u=val{u:+d}:v=val{v:+d},format=yuv420p'
    regi14.install()
    film = d / f'w14-{a}.mp4'
    with sp.Popen(['ffmpeg', '-v', 'error', '-y', *t11.PIPE, '-vf', grade, *t12.X264, film], stdin=sp.PIPE) as p:
        for n in range(a, b):
            im = scene(n)
            assert im.shape == (1920, 1080, 3), n
            p.stdin.write(memoryview(im))
        p.stdin.close()
        assert p.wait() == 0
    film.rename(d / f'n14-{a}.mp4')
    print(a, b, [round(x, 2) for x in step], flush=True)


def join(new):
    keys = {int(row.split(',')[0]) // 1000 for row in probe(v13, 'v', 'packet=pts,flags') if 'K' in row}
    cuts = sorted({n for pair in new for n in pair} - {0, FRAMES})
    assert set(cuts) <= keys
    # Dela Tempo 13 på rutnummer, inte på tid: de äldre styckena har B-bilder och tappar tidsstämplar vid tidssökning.
    ff('-i', v13, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', ','.join(map(str, cuts)),
       '-reset_timestamps', '1', '-segment_format', 'mp4', d / 'c14-%03d.mp4')
    queue = []
    for i, (a, b) in enumerate(zip([0, *cuts], [*cuts, FRAMES])):
        queue.append((d / (f'n14-{a}.mp4' if (a, b) in new else f'c14-{i:03d}.mp4'), b - a))
    assert sum(n for _, n in queue) == FRAMES and sum(f.name.startswith('n14') for f, _ in queue) == len(new)
    for file, n in queue:
        assert int(probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join14.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))
    ff('-f', 'concat', '-safe', '0', '-i', d / 'join14.txt', '-i', v13, '-map', '0:v', '-map', '1:a', '-c', 'copy',
       '-video_track_timescale', '24000', '-movflags', '+faststart', d / 'joined14.mp4')
    shutil.copyfile(v13.with_suffix('.srt'), d / 'joined14.srt')


def verify(new, changed):
    import cv2 as cv
    import numpy as np
    movie = d / 'joined14.mp4'
    assert sorted(map(int, probe(movie, 'v', 'packet=pts'))) == list(range(0, FRAMES * 1000, 1000))

    def packets(path, stream):
        return sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:' + stream, '-c', 'copy', '-f', 'hash', '-'])
    assert packets(movie, 'a') == packets(v13, 'a')
    assert (d / 'joined14.srt').read_text().count(' --> ') == 112
    old, film = cv.VideoCapture(str(v13)), cv.VideoCapture(str(movie))
    drift = {}
    for q in range(FRAMES):
        (ok, x), (fine, y) = old.read(), film.read()
        assert ok and fine, q
        if not any(a <= q < b for a, b in new):
            assert np.array_equal(x, y), q                 # kopierade bildpaket avkodas till exakt samma bild
        elif q not in changed:
            # Omritade rutor utan ny regi ska se ut som förut, också i nivå.
            diff = y.astype('int16') - x
            drift[q] = abs(float(diff[abs(diff - np.median(diff)) <= 2].mean()))
    assert not film.read()[0] and not y.any()
    worst = max(drift, key=drift.get)
    assert drift[worst] < .75, (worst, drift[worst])
    print(f'{FRAMES} rutor, 112 textblock, ljudpaket som i Tempo 13, orörda rutor identiska, '
          f'{len(drift)} omritade rutor utan ny regi inom {drift[worst]:.2f} nivåer (störst i ruta {worst}), sista rutan svart')


if __name__ == '__main__':
    print(d, flush=True)
    if '--prepared' not in sys.argv:
        t11.prepare()
    if '--takt' in sys.argv:
        takt()
        sys.exit()
    plan = json.loads(PIECES.read_text())
    new = [tuple(pair) for pair in plan['pieces']]
    todo = [pair for pair in new if not (d / f'n14-{pair[0]}.mp4').exists()]
    # En ny process per stycke: nivån mäts med Tempo 13:s regi innan Tempo 14:s slås på.
    with multiprocessing.Pool(4, maxtasksperchild=1) as pool:
        pool.map(shoot, todo, chunksize=1)
    join(new)
    verify(new, set(plan['changed']))
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined14' + suffix), target.with_suffix(suffix))
        print(target)
