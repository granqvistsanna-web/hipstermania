"""Bygg 001 Tempo 13 ur Tempo 12. Fyra tagningar ritas om från klipp till klipp, resten kopieras.

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
python3 -B Tempo-v13/bygg.py [--publish]

Ljudet och SRT kommer oförändrade från Tempo 12. Utan --publish stannar filmen i arbetsmappen.
Sätt TEMPO13 för att återanvända en arbetsmapp, och --prepared om den redan har ansikten och ljus.
"""
import concurrent.futures as cf
import importlib.util
import os
import shutil
import subprocess as sp
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
os.environ['TEMPO12'] = os.environ.get('TEMPO13') or tempfile.mkdtemp(prefix='hip001v13-')
# Tempo 12:s bygge ställer in arbetsmapp och sökvägar och har kodare, färgväg och förberedelser från Tempo 11.
spec = importlib.util.spec_from_file_location('tempo12', here.parent / 'Tempo-v12' / 'bygg.py')
t12 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t12)
sys.path.insert(2, str(here))
t11, d, ff, probe = t12.t11, t12.d, t12.ff, t12.probe
v12 = t12.target
target = v12.with_name('001-TikTok-Tempo-v13-polerad.mp4')

# Halvöppna intervall i Tempo 12:s rutor. Alla börjar och slutar på klipp som redan är nyckelbilder.
# 2452 basisten på scen · 4576, 4645 och 4766 Emma i närbild ur T39
NEW = [(2452, 2484), (4576, 4621), (4645, 4734), (4766, 4835)]
# Närbilderna ligger på den äldre nivån i Tempo 12, uppmätt mörkare i Y, U och V.
LEVEL = dict.fromkeys((4576, 4645, 4766), (-2.1, -.56, -.69))


def shoot(pair):
    a, b = pair
    import bygg as tempo10
    import regi13
    look = tempo10.stage()
    regi13.install()
    grade = t11.COLOUR + 'format=yuv420p'
    if a in LEVEL:
        y, u, v = (round(step * 256) for step in LEVEL[a])
        grade = t11.COLOUR + f'format=yuv420p16le,lutyuv=y=val{y:+d}:u=val{u:+d}:v=val{v:+d},format=yuv420p'
    film = d / f'w13-{a}.mp4'
    with sp.Popen(['ffmpeg', '-v', 'error', '-y', *t11.PIPE, '-vf', grade, *t12.X264, film], stdin=sp.PIPE) as p:
        # Rutorna efter 3752 ligger 54 rutor senare än på scenens klocka.
        for im in regi13.gig(look.typ.title) if a == 2452 else (look.frame(n - 54) for n in range(a, b)):
            assert im.shape == (1920, 1080, 3), a
            p.stdin.write(memoryview(im))
        p.stdin.close()
        assert p.wait() == 0
    film.rename(d / f'n13-{a}.mp4')
    print(a, b, flush=True)


def join():
    keys = {int(row.split(',')[0]) // 1000 for row in probe(v12, 'v', 'packet=pts,flags') if 'K' in row}
    queue, pos = [], 0
    for a, b in [*NEW, (5119, 5119)]:
        if pos < a:
            assert pos in keys and (a in keys or a == 5119), (pos, a)
            file = d / f'c13-{len(queue)}.mp4'
            ff('-ss', str(pos / 24), '-i', v12, '-map', '0:v', '-frames:v', str(a - pos), '-c', 'copy', file)
            queue.append((file, a - pos))
        if a < b:
            queue.append((d / f'n13-{a}.mp4', b - a))
        pos = b
    assert sum(n for _, n in queue) == 5119
    for file, n in queue:
        assert int(probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join13.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))
    ff('-f', 'concat', '-safe', '0', '-i', d / 'join13.txt', '-i', v12, '-map', '0:v', '-map', '1:a', '-c', 'copy',
       '-video_track_timescale', '24000', '-movflags', '+faststart', d / 'joined13.mp4')
    shutil.copyfile(v12.with_suffix('.srt'), d / 'joined13.srt')


def verify():
    import cv2 as cv
    import numpy as np
    movie = d / 'joined13.mp4'
    assert sorted(map(int, probe(movie, 'v', 'packet=pts'))) == list(range(0, 5119000, 1000))

    def packets(path, stream):
        return sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:' + stream, '-c', 'copy', '-f', 'hash', '-'])
    assert packets(movie, 'a') == packets(v12, 'a')
    assert (d / 'joined13.srt').read_text().count(' --> ') == 112
    old, new = cv.VideoCapture(str(v12)), cv.VideoCapture(str(movie))
    prev, still = None, []
    for q in range(5119):
        (ok, x), (fine, y) = old.read(), new.read()
        assert ok and fine, q
        if not any(a <= q < b for a, b in NEW):
            assert np.array_equal(x, y), q                 # kopierade bildpaket avkodas till exakt samma bild
        elif 2452 < q < 2484 and cv.absdiff(prev, y).mean() < .2:
            still.append(q)
        prev = y
    assert not new.read()[0] and not y.any()
    assert not still, still                                # basisten står aldrig helt stilla

    def grab(film, q):
        raw = sp.check_output(['ffmpeg', '-v', 'error', '-ss', str(q / 24), '-i', film, '-frames:v', '1',
                               '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'])
        return np.frombuffer(raw, np.uint8).astype('int16')
    for a, _ in NEW:
        # Första rutan i varje ny tagning ligger på samma nivå som i Tempo 12, i Y, U och V.
        step = [plane[np.abs(plane - np.median(plane)) <= 2].mean()
                for plane in np.split(grab(movie, a) - grab(v12, a), [1920 * 1080, 1920 * 1080 + 960 * 540])]
        print(a, np.round(step, 2))
        assert max(map(abs, step)) < .75, a
    print('5119 rutor, 112 textblock, ljudpaket som i Tempo 12, orörda rutor identiska, '
          'basisten rör sig i varje ruta, samma nivå i de nya tagningarna, sista rutan svart')


if __name__ == '__main__':
    print(d, flush=True)
    if '--prepared' not in sys.argv:
        t11.prepare()
    todo = [pair for pair in NEW if not (d / f'n13-{pair[0]}.mp4').exists()]
    with cf.ProcessPoolExecutor(4) as pool:
        list(pool.map(shoot, todo))
    join()
    verify()
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined13' + suffix), target.with_suffix(suffix))
        print(target)
