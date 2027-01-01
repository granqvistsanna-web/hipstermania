"""Bygg 001 Tempo 12 ur Tempo 11. Nio tagningar ritas om, två mellanstycken kodas om oförändrade,
resten kopieras.

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
python3 -B Tempo-v12/bygg.py [--publish]

Ljudet och SRT kommer oförändrade från Tempo 11. Utan --publish stannar filmen i arbetsmappen.
Sätt TEMPO12 för att återanvända en arbetsmapp, och --prepared om den redan har ansikten och ljus.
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
os.environ['TEMPO11'] = os.environ.get('TEMPO12') or tempfile.mkdtemp(prefix='hip001v12-')
# Tempo 11:s bygge ställer in arbetsmapp och sökvägar och har kodare, färgväg och förberedelser.
spec = importlib.util.spec_from_file_location('tempo11', here.parent / 'Tempo-v11' / 'bygg.py')
t11 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t11)
sys.path.insert(2, str(here))
d, ff, probe = t11.d, t11.ff, t11.probe
v11 = t11.target
target = v11.with_name('001-TikTok-Tempo-v12-polerad.mp4')

# Halvöppna intervall i Tempo 11:s rutor. Varje stycke går från klipp till klipp.
# 2201 knackningen · 2316 handtaget · 2334 Emma väntar · 2846 killen bakom Emma · 3467 och 3571 killen
# i närbild · 3627 Emma med två burkar · 3846 vaktens rygg · 3981 killen pekar
NEW = [(2201, 2316), (2316, 2334), (2334, 2373), (2846, 2946), (3467, 3527), (3571, 3592), (3627, 3675),
       (3846, 3981), (3981, 4011)]
# Klippen 2846, 3527 och 3571 ligger inte på nyckelbilder i Tempo 11. Rutorna fram till dem kodas om oförändrade.
SAME = [(2825, 2846), (3527, 3571)]
# Tagningar som Tempo 11 har på den äldre nivån, uppmätt mörkare i Y, U och V. De nya rutorna hamnar på samma nivå.
# 2846 fortsätter mitt i en tagning som Tempo 11 sänkte ett helt steg i färgkanalerna, och är mätt mot ruta 2845.
LEVEL = dict.fromkeys((2316, 2334, 3467, 3571, 3981), (-2.1, -.56, -.69))
LEVEL[2846] = (-2.1, -1.33, -1.32)
# En enda nyckelbild per stycke. Med en ny var 48:e ruta bytte pappret korn mitt i stillastående bilder.
X264 = [*t11.X264, '-g', '600']


def shoot(pair):
    a, b = pair
    film = d / f'w12-{a}.mp4'
    if pair in SAME:
        ff('-ss', str(a / 24), '-i', v11, '-frames:v', str(b - a), '-vf', 'format=yuv420p', *X264, '-crf', '8', film)
    else:
        import bygg as tempo10
        import regi12
        look = tempo10.stage()
        regi12.install()
        assert not a < 3752 <= b and not 3698 <= a < 3752   # de 54 insatta rutorna ritas inte här
        grade = t11.COLOUR + 'format=yuv420p'
        if a in LEVEL:
            # Flytta nivån i 16 bitar, så att delar av ett steg blir kvar när bilden går tillbaka till 8.
            y, u, v = (round(step * 256) for step in LEVEL[a])
            grade = t11.COLOUR + f'format=yuv420p16le,lutyuv=y=val{y:+d}:u=val{u:+d}:v=val{v:+d},format=yuv420p'
        with sp.Popen(['ffmpeg', '-v', 'error', '-y', *t11.PIPE, '-vf', grade, *X264, film], stdin=sp.PIPE) as p:
            for n in range(a, b):
                im = look.frame(n if n < 3698 else n - 54)
                assert im.shape == (1920, 1080, 3), n
                p.stdin.write(memoryview(im))
            p.stdin.close()
            assert p.wait() == 0
    film.rename(d / f'n12-{a}.mp4')
    print(a, b, flush=True)


def join():
    keys = {int(row.split(',')[0]) // 1000 for row in probe(v11, 'v', 'packet=pts,flags') if 'K' in row}
    queue = []

    def copy(a, b):
        if a == b:
            return
        assert a in keys and (b in keys or b == 5119), (a, b)
        file = d / f'c12-{len(queue)}.mp4'
        ff('-ss', str(a / 24), '-i', v11, '-map', '0:v', '-frames:v', str(b - a), '-c', 'copy', file)
        queue.append((file, b - a))

    pos = 0
    for a, b in sorted(NEW + SAME):
        copy(pos, a)
        queue.append((d / f'n12-{a}.mp4', b - a))
        pos = b
    copy(pos, 5119)
    assert sum(n for _, n in queue) == 5119
    for file, n in queue:
        assert int(probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join12.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))
    ff('-f', 'concat', '-safe', '0', '-i', d / 'join12.txt', '-i', v11, '-map', '0:v', '-map', '1:a', '-c', 'copy',
       '-video_track_timescale', '24000', '-movflags', '+faststart', d / 'joined12.mp4')
    shutil.copyfile(v11.with_suffix('.srt'), d / 'joined12.srt')


def verify():
    import cv2 as cv
    import numpy as np
    movie = d / 'joined12.mp4'
    assert sorted(map(int, probe(movie, 'v', 'packet=pts'))) == list(range(0, 5119000, 1000))

    def packets(path, stream):
        return sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:' + stream, '-c', 'copy', '-f', 'hash', '-'])
    assert packets(movie, 'a') == packets(v11, 'a')
    assert (d / 'joined12.srt').read_text().count(' --> ') == 112
    old, new = cv.VideoCapture(str(v11)), cv.VideoCapture(str(movie))
    assert new.get(3) == 1080 and new.get(4) == 1920 and new.get(5) == 24
    prev, step = None, {}
    for q in range(5119):
        (ok, x), (fine, y) = old.read(), new.read()
        assert ok and fine, q
        if any(a <= q < b for a, b in SAME):
            assert cv.absdiff(x, y).mean() < 1, q          # omkodat, inte omritat
        elif not any(a <= q < b for a, b in NEW):
            assert np.array_equal(x, y), q                 # kopierade bildpaket avkodas till exakt samma bild
        if q in (3894, 3942):
            step[q] = cv.absdiff(prev, y).mean()
        prev = y
    assert not new.read()[0] and not y.any()
    # Vaktens rygg, 2:42: bakgrunden hoppade i de här två rutorna. Nu ska de skilja sig lika lite som grannarna.
    assert max(step.values()) < .3, step
    def steps(before, after):
        for plane in np.split(after - before, [1920 * 1080, 1920 * 1080 + 960 * 540]):
            yield abs(plane[np.abs(plane - np.median(plane)) <= 2].mean())

    def grab(film, q, n=1):
        raw = sp.check_output(['ffmpeg', '-v', 'error', '-ss', str(q / 24), '-i', film, '-frames:v', str(n),
                               '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'])
        return np.frombuffer(raw, np.uint8).reshape(n, -1).astype('int16')
    for a, _ in NEW:
        # Första rutan i varje ny tagning ligger på samma nivå som i Tempo 11, i Y, U och V.
        assert max(steps(grab(v11, a)[0], grab(movie, a)[0])) < .75, a
    # 2846 ligger mitt i en tagning: bakgrunden ska ligga kvar över skarven. Under ett halvt steg syns inte i 8 bitar.
    assert max(steps(*grab(movie, 2845, 2))) < .5
    print('5119 rutor, 112 textblock, ljudpaket som i Tempo 11, orörda rutor identiska, '
          'inget hopp i 3894 och 3942, samma nivå i de nya tagningarna, sista rutan svart')


if __name__ == '__main__':
    print(d, flush=True)
    if '--prepared' not in sys.argv:
        t11.prepare()
    todo = [pair for pair in NEW + SAME if not (d / f'n12-{pair[0]}.mp4').exists()]
    with cf.ProcessPoolExecutor(4) as pool:
        list(pool.map(shoot, todo))
    join()
    verify()
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined12' + suffix), target.with_suffix(suffix))
        print(target)
