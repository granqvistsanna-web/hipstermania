"""Bygg 001 Tempo 16 ur Tempo 15: överlämningen, burkarna och skålen går fortare.

python3 -B Tempo-v16/bygg.py [--publish]

Ingen scen ritas om. Rutorna i KEEP väljs ur Tempo 15 mellan nyckelbilderna 327 och 430 och kodas om,
resten av bilden kopieras. Ljudet klipps i CUTS, i tysta partier och i hela fjärdedels sekunder, så att
knäppen och klingandet ligger kvar på sina rutor. Texten efter stycket flyttas lika mycket.
Sätt TEMPO16 till arbetsmappen från Tempo 15: den ska innehålla v15.wav.
"""
import importlib.util
import os
import re
import shutil
import subprocess as sp
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
os.environ['TEMPO15'] = os.environ['TEMPO16']
spec = importlib.util.spec_from_file_location('tempo15', here.parent / 'Tempo-v15' / 'bygg.py')
t15 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t15)
d, ff, probe, RATE = t15.d, t15.ff, t15.probe, t15.RATE
v15 = t15.target
target = v15.with_name('001-TikTok-Tempo-v16-polerad.mp4')
A, B = 327, 430                          # nyckelbilder i Tempo 15 runt stycket
# Stillheten före överlämningen bort, burkbilderna kortare i början, vägen in i skålen i dubbel fart
# och klippet till Emma sex rutor tidigare.
KEEP = [327, *range(344, 362), *range(364, 373), *range(379, 390), 390, *range(392, 415, 2), *range(415, 424)]
# Samma antal rutor ur ljudet före varje ljud som ur bilden: knäpp vid 369 och 382, klingande vid 414.
CUTS = [(328, 346), (376, 382), (392, 404), (423, 429)]
EVENTS = [369, 382, 414, B]
GONE = B - A - len(KEEP)
FRAMES = t15.FRAMES - GONE
sm = lambda q: int(q * RATE / 24 + .5)
assert GONE == sum(b - a for a, b in CUTS) == 42 and all((b - a) % 6 == 0 for a, b in CUTS)
for q in EVENTS:
    assert sum(1 for k in range(A, q) if k not in KEEP) == sum(b - a for a, b in CUTS if b <= q), q


def ms(k):
    t = round(k * 1000 / 24)
    return f'{t // 3600000:02}:{t // 60000 % 60:02}:{t // 1000 % 60:02},{t % 1000:03}'


def picture():
    pick = '+'.join(f'eq(n\\,{q})' for q in KEEP)
    ff('-i', v15, '-vf', f"select='{pick}',setpts=N/24/TB", '-frames:v', str(len(KEEP)), '-r', '24',
       *t15.t12.X264, d / 'n16.mp4')
    ff('-i', v15, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', f'{A},{B}',
       '-reset_timestamps', '1', '-segment_format', 'mp4', d / 'c16-%03d.mp4')
    queue = [(d / 'c16-000.mp4', A), (d / 'n16.mp4', len(KEEP)), (d / 'c16-002.mp4', t15.FRAMES - B)]
    for file, n in queue:
        assert int(probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join16.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))


def sound():
    import numpy as np
    from scipy.io import wavfile
    assert (d / 'v15.wav').exists(), 'kör Tempo-v15/bygg.py i samma arbetsmapp först'
    rate, y = wavfile.read(d / 'v15.wav')
    assert rate == RATE and len(y) == sm(t15.FRAMES)
    y = y.astype('f8')
    fade = np.linspace(0, 1, 441)[:, None]              # 10 ms övertoning i varje skarv
    for a, b in reversed(CUTS):
        s, e = sm(a), sm(b)
        y = np.concatenate([y[:s], y[s:s + 441] * (1 - fade) + y[e:e + 441] * fade, y[e + 441:]])
    assert len(y) == sm(t15.FRAMES) - sm(GONE)
    wavfile.write(d / 'v16.wav', RATE, np.round(y).astype('<i2'))


def subtitles():
    blocks = v15.with_suffix('.srt').read_text().strip().split('\n\n')
    out = []
    for block in blocks:
        n, times, *text = block.split('\n')
        a, b = (round((int(h) * 3600 + int(m) * 60 + int(s) + int(t) / 1000) * 24)
                for h, m, s, t in re.findall(r'(\d+):(\d+):(\d+),(\d+)', times))
        assert b <= A or a >= B, n                      # ingen text ligger i stycket
        if a >= B:
            a, b = a - GONE, b - GONE
        out.append('\n'.join([n, f'{ms(a)} --> {ms(b)}', *text]))
    assert len(out) == 112
    (d / 'joined16.srt').write_text('\n\n'.join(out) + '\n\n')


def verify():
    import cv2 as cv
    import numpy as np
    movie = d / 'joined16.mp4'
    assert sorted(map(int, probe(movie, 'v', 'packet=pts'))) == list(range(0, FRAMES * 1000, 1000))
    old, film = cv.VideoCapture(str(v15)), cv.VideoCapture(str(movie))
    worst = 0
    for q in range(t15.FRAMES):
        ok, p = old.read()
        assert ok, q
        if A <= q < B and q not in KEEP:
            continue
        fine, im = film.read()
        assert fine, q
        if A <= q < B:
            worst = max(worst, float(np.abs(im.astype('int16') - p).mean()))
        else:
            assert np.array_equal(p, im), q
    assert not film.read()[0] and not im.any()
    assert worst < 1, worst

    def pcm(path):
        raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-f', 'f32le', '-'])
        return np.frombuffer(raw, np.float32).reshape(-1, 2)
    x, y = pcm(v15), pcm(movie)
    same = []
    for p, q in ((x[:sm(A)], y[:sm(A)]), (x[sm(B) + RATE:sm(t15.FRAMES) - RATE], y[sm(B - GONE) + RATE:sm(FRAMES) - RATE])):
        same.append(float((p * q).sum() / np.sqrt((p * p).sum() * (q * q).sum())))
    assert min(same) > .995, same
    print(f'{FRAMES} rutor ({GONE} färre än Tempo 15), 112 textblock, bilden utanför stycket identisk, '
          f'{len(KEEP)} omkodade rutor inom {worst:.2f} nivåer, ljudet utanför stycket som förut '
          f'(korrelation {min(same):.4f}), sista rutan svart')


if __name__ == '__main__':
    print(d, flush=True)
    picture()
    sound()
    subtitles()
    ff('-f', 'concat', '-safe', '0', '-i', d / 'join16.txt', '-i', d / 'v16.wav', '-map', '0:v', '-map', '1:a',
       '-c:v', 'copy', '-video_track_timescale', '24000', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart',
       d / 'joined16.mp4')
    verify()
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined16' + suffix), target.with_suffix(suffix))
        print(target)
