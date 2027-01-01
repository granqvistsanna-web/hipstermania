"""Bygg 001 Tempo 11 ur Tempo 10. Fyra bildsekvenser ritas om, tre hämtas ur v9-ogon,
tre får bara jämnad ljusnivå, resten kopieras.

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
python3 -B Tempo-v11/bygg.py [--publish]

Ljudet och SRT kommer oförändrade från Tempo 10. Utan --publish stannar filmen i arbetsmappen.
Sätt TEMPO11 för att återanvända en arbetsmapp.
"""
import concurrent.futures as cf
import json
import os
import shutil
import subprocess as sp
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
prod = here.parents[4]
v10 = prod / '001-TikTok-Tempo-v10-polerad.mp4'
eyes = prod / '001-TikTok-Tempo-v9-ogon-polerad.mp4'
target = prod / '001-TikTok-Tempo-v11-polerad.mp4'
d = Path(os.environ.get('TEMPO11') or tempfile.mkdtemp(prefix='hip001v11-')).resolve()
os.environ.update(TEMPO10=str(d), TEMPO11=str(d))
# Tempo 10:s bygg.py och regi10.py först, så att import bygg ger den scenen.
sys.path[:0] = [str(here.parent / 'Tempo-v10'), str(here)]

# Halvöppna intervall vid nyckelbilder i Tempo 10. Alla ligger före de 54 nya rutorna.
# 327 burken räcks över · 1627 blä · 2604 andra knackningen · 3248 ICA-kortet i kön
NEW = [(327, 362), (1627, 1651), (2604, 2631), (3248, 3297)]
# Emmas uppspärrade ögon. Tempo 10 byggdes på v9 utan dem. (start i v10, slut i v10, start i v9-ogon)
EYES = [(2631, 2825, 2631), (4026, 4100, 3972), (4301, 4342, 4247)]
# Sekvenser som Tempo 10 ritade om är två steg ljusare än bilden intill, mitt i samma tagning.
# De här tre kodas om ur Tempo 10 och får bara nivån jämnad.
LIFT = [(851, 889), (2080, 2114), (2825, 2921)]
# Uppmätt nivåskillnad i Y, U, V mot grannrutan, per sekvens. 2604 ligger mellan två klipp
# och är i stället mätt mot samma rutor i Tempo 10.
LEVEL = {851: (-1.97, -.57, -.70), 1627: (-2.15, -.57, -.73), 2080: (-2.13, -.62, -.72),
         2604: (-2.11, -.54, -.67), 2825: (-2.06, -.575, -.67), 3248: (-2.04, -.56, -.60)}
PIPE = '-f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i -'.split()
# Samma färgväg som i bygget av Tempo 10. Utan B-bilder blir pappersstrukturen lika skarp i varje ruta.
COLOUR = 'scale=out_color_matrix=bt709:out_range=tv,'
X264 = ('-an -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 3 -crf 12 '
        '-preset medium -tune animation -bf 0 -g 48 -video_track_timescale 24000').split()


def level(a):
    """Filter som flyttar nivån i 16 bitar, så att delar av ett steg blir kvar när bilden går tillbaka till 8."""
    if a not in LEVEL:
        return 'format=yuv420p'
    y, u, v = (round(step * 256) for step in LEVEL[a])
    return f'format=yuv420p16le,lutyuv=y=val{y:+d}:u=val{u:+d}:v=val{v:+d},format=yuv420p'


def ff(*args):
    sp.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


def probe(movie, stream, fields):
    return sp.check_output(['ffprobe', '-v', 'error', '-select_streams', stream, '-show_entries', fields,
                            '-of', 'csv=p=0', movie]).decode().split()


def prepare():
    import bygg, regi10   # sätter V3DIR och CHARACTER_LOOK för riggen
    regi10.prepare(d)
    # Tempo 10 ritar bara Ingrids ansikte i sina egna sekvenser. Här behövs också närbilden från v5.
    rows = json.loads((d / 'faces.json').read_text())
    for row in rows[1793:1815]:
        row['smallTongue'] = True
    (d / 'faces.json').write_text(json.dumps(rows))
    sp.run(['node', 'faces.cjs', '--closed-smiles'], cwd=d, check=True)


def shoot(pair):
    a, b = pair
    film = d / f'w{a}.mp4'
    if pair in LIFT:
        ff('-ss', str(a / 24), '-i', v10, '-frames:v', str(b - a), '-vf', level(a), *X264, film)
    else:
        import bygg as tempo10
        import regi11
        look = tempo10.stage()
        regi11.install()
        with sp.Popen(['ffmpeg', '-v', 'error', '-y', *PIPE, '-vf', COLOUR + level(a), *X264, film], stdin=sp.PIPE) as p:
            for q in range(a, b):
                im = look.frame(q)
                assert im.shape == (1920, 1080, 3), q
                p.stdin.write(memoryview(im))
            p.stdin.close()
            assert p.wait() == 0
    film.rename(d / f'n{a}.mp4')
    print(a, b, flush=True)


def join():
    keys = {s: {int(row.split(',')[0]) // 1000 for row in probe(s, 'v', 'packet=pts,flags') if 'K' in row}
            for s in (v10, eyes)}
    queue = []

    def copy(src, a, b):
        if a == b:
            return
        assert a in keys[src] and (b in keys[src] or b == 5119), (src.name, a, b)
        file = d / f'c{len(queue)}.mp4'
        ff('-ss', str(a / 24), '-i', src, '-map', '0:v', '-frames:v', str(b - a), '-c', 'copy', file)
        queue.append((file, b - a))

    pos = 0
    for a, b, start in sorted([(a, b, None) for a, b in NEW + LIFT] + EYES):
        copy(v10, pos, a)
        if start is None:
            queue.append((d / f'n{a}.mp4', b - a))
        else:
            copy(eyes, start, start + b - a)
        pos = b
    copy(v10, pos, 5119)
    assert sum(n for _, n in queue) == 5119
    for file, n in queue:
        assert int(probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))
    ff('-f', 'concat', '-safe', '0', '-i', d / 'join.txt', '-i', v10, '-map', '0:v', '-map', '1:a', '-c', 'copy',
       '-video_track_timescale', '24000', '-movflags', '+faststart', d / 'joined.mp4')
    shutil.copyfile(v10.with_suffix('.srt'), d / 'joined.srt')


def verify():
    import cv2 as cv
    import numpy as np
    movie = d / 'joined.mp4'
    assert sorted(map(int, probe(movie, 'v', 'packet=pts'))) == list(range(0, 5119000, 1000))

    def packets(path, stream):
        return sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:' + stream, '-c', 'copy', '-f', 'hash', '-'])
    assert packets(movie, 'a') == packets(v10, 'a')
    assert (d / 'joined.srt').read_text().count(' --> ') == 112
    changed = NEW + LIFT + [(a, b) for a, b, _ in EYES]
    old, new = cv.VideoCapture(str(v10)), cv.VideoCapture(str(movie))
    assert new.get(3) == 1080 and new.get(4) == 1920 and new.get(5) == 24
    for q in range(5119):
        (ok, x), (fine, y) = old.read(), new.read()
        assert ok and fine, q
        if not any(a <= q < b for a, b in changed):
            # Kopierade bildpaket ska avkodas till exakt samma bild.
            assert np.array_equal(x, y), q
    assert not new.read()[0] and not y.any()
    for q in (851, 1627, 2080, 2825, 2921, 3248):
        # Mitt i en tagning: bakgrunden ska ligga kvar på samma nivå över skarven, i Y, U och V.
        raw = sp.check_output(['ffmpeg', '-v', 'error', '-ss', str((q - 1) / 24), '-i', movie, '-frames:v', '2',
                               '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'])
        before, after = np.frombuffer(raw, np.uint8).reshape(2, -1).astype('int16')
        for plane in np.split(after - before, [1920 * 1080, 1920 * 1080 + 960 * 540]):
            still = plane[np.abs(plane - np.median(plane)) <= 2]
            assert abs(still.mean()) < .5, (q, still.mean())   # under ett halvt steg syns inte i 8 bitar
    print('5119 rutor, 112 textblock, ljudpaket som i Tempo 10, jämn nivå i skarvarna, sista rutan svart')


if __name__ == '__main__':
    print(d, flush=True)
    if '--prepared' not in sys.argv:
        prepare()
    todo = [pair for pair in NEW + LIFT if not (d / f'n{pair[0]}.mp4').exists()]
    with cf.ProcessPoolExecutor(4) as pool:
        list(pool.map(shoot, todo))
    join()
    verify()
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined' + suffix), target.with_suffix(suffix))
        print(target)
