"""Bygg 001 Tempo 18: Emmas nya "Ingrid. Vi måste in där. Nu." och "Alltså, det är ändå lite mysigt här."

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
TEMPO18=<arbetsmapp> python3 -B Tempo-v18/bygg.py [--publish]

Som Tempo 17, med två repliker till. Båda ligger i bilder som inte ritas av scenen: den infogade
tvåbilden vid dörren (Tempo 10) och stillbilden på Sejdeln. De ritas om här med ny mun och ny text,
den gamla rösten tas ur ljudet och den nya läggs in. Sedan görs Tempo 16:s klipp på resultatet.
Arbetsmappen ska vara förberedd som för Tempo 14. --fortsatt hoppar över grunden om den redan är byggd.
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess as sp
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
d = Path(os.environ['TEMPO18'])
os.environ.update(TEMPO15=str(d), TEMPO16=str(d), TEMPO17=str(d),
                  REPLIKER15=str(here.parent / 'Tempo-v17' / 'repliker.json'))
target = here.parents[3] / '001-TikTok-Tempo-v18-polerad.mp4'
RATE, INSERT, EXTRA = 44100, 3698, 54
CLOSED = (0, 5, 0, 0)
# Tider i sekunder och rutor på Tempo 15:s klocka. Delar: från, till i tagningen och plats i filmen.
# "Ingrid," sägs över kortet i låset, resten i tvåbilden. Pauserna är 0,43 och 0,46 s (inspelat 0,76 och 0,47).
DOOR = dict(take='Emma-1-165309.mp3', parts=[[.53, .97, 153.72], [1.64, 2.44, 154.50], [2.81, 3.35, 155.66]],
            text=[(111, 3689, 3702, 'Ingrid.'), (112, 3708, 3730, 'Vi måste in där.'), (112, 3736, 3752, 'Nu.')])
PUB = dict(take='Emma-1-165445.mp3', old=(208.40, 210.20), parts=[[.78, 3.02, 208.09]],
           text=[(109, 4995, 5050, 'Alltså, det är ändå\nlite mysigt här.')])
PIECES = [(3675, 3698), (3698, 3752), (4972, 5020), (5020, 5068)]      # mellan nyckelbilder i Tempo 15
sm = lambda q: int(q * RATE / 24 + .5)


def load(name):
    spec = importlib.util.spec_from_file_location('bygg' + name[-2:], here.parent / name / 'bygg.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ms(k):
    t = round(k * 1000 / 24)
    return f'{t // 3600000:02}:{t // 60000 % 60:02}:{t // 1000 % 60:02},{t % 1000:03}'


def placed(line):
    """Tagningens delar på filmens klocka, i mono och i inspelad hastighet."""
    import numpy as np
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', here / 'roster' / line['take'],
                           '-ar', str(RATE), '-ac', '1', '-f', 'f32le', '-'])
    x, out, fade = np.frombuffer(raw, '<f4').astype('f8'), np.zeros(sm(5119)), np.linspace(0, 1, 441)
    for a, b, at in line['parts']:
        part = x[round(a * RATE):round(b * RATE)].copy()
        part[:441] *= fade
        part[-441:] *= fade[::-1]
        out[round(at * RATE):round(at * RATE) + len(part)] += part
    return out


def mouths(x, frames, old):
    """Munnens höjd ruta för ruta ur röstens styrka. Formerna lånas av den gamla repliken."""
    import numpy as np
    level = np.array([10 * np.log10(np.mean(x[sm(n):sm(n + 1)] ** 2) + 1e-12) for n in frames])
    open_ = level > level.max() - 30
    heights = sorted(m[0] for m in old)
    rank = np.argsort(np.argsort(level[open_])) / max(1, open_.sum() - 1)
    high = iter(np.interp(rank, np.linspace(0, 1, len(heights)), heights))
    out = {}
    for n, speaks in zip(frames, open_):
        out[n] = CLOSED
        if speaks:
            h = float(next(high))
            out[n] = (round(h, 2), *min(old, key=lambda m: abs(m[0] - h))[1:])
    return out


def door_old(look):
    """Munnarna Tempo 10 gav den infogade tvåbilden: originalets "Ingrid." och en tillfällig serie."""
    f = look.f
    start = look.typ.timeline[2634]
    heights = [1.8, 4, 4.2, 1.3, 0, 5, 7, 5, 1.2, .3, 2, 4.4, 2, 3.8, 4.6, 2.1, 1.1, 4, 5, 4.3, 3, 1, 0]
    out = {}
    for k in range(EXTRA):
        out[k] = CLOSED
        if 1 <= k <= 16:
            out[k] = tuple(f.f.lips[round(f.C[start + k - 1][0], 4)][1] or CLOSED)
        if 24 <= k < 24 + len(heights):
            t = k - 24
            out[k] = (heights[t], 6 if t >= 16 else 8.8, .56 if t < 3 or 8 <= t < 15 else 0, .22)
    return out


def door(look, k, mouth, text):
    """En ruta av den infogade tvåbilden, ritad som i Tempo 10: scenruta 3698 med egen mun och text."""
    f = look.f
    rows = len(json.loads((d / 'faces.json').read_text())) - EXTRA
    idx = round(f.C[look.typ.timeline[INSERT]][0], 4)
    keep = look.ingrid, f.f.lips[idx], list(f.f.poses[idx, 'E'][9:13])
    look.ingrid = lambda im, j, *rest: keep[0](im, rows + k, *rest)
    f.f.lips[idx] = ('E', mouth)
    f.f.poses[idx, 'E'][9:13] = [.99, -.48, max(0, 1 - abs(k - 20) / 2.5), -.7]
    im = look.frame(INSERT).copy()
    look.ingrid, f.f.lips[idx] = keep[:2]
    f.f.poses[idx, 'E'][9:13] = keep[2]
    return titled(look, im, INSERT, text)


def titled(look, im, q, text):
    if text:
        look.typ.cue[q] = text
        look.typ.title(im, q)
        del look.typ.cue[q]
    return im


def cue(line, n):
    return next(((number, text) for number, a, b, text in line['text'] if a <= n < b), None)


def pub(look, lips):
    """Sejdeln: Emmas ansikten med ny mun, och hela stillbildsserien på nytt i en egen mapp."""
    import slut
    folder = d / 'pub18'
    shutil.rmtree(folder, ignore_errors=True)
    sp.run(['cp', '-Rc', d / 'pub', folder], check=True)
    for n, mouth in lips.items():
        q = n - EXTRA
        up = slut.ease(q, 4931, 4943)                   # blick och blinkning som i slut.faces
        blink = slut.ease(q, 5022, 5026) * (1 - slut.ease(q, 5027, 5030))
        slut.emma(folder / f'emma{q - slut.start}.png', q, (.32 + .62 * up, 1.25 - 1.71 * up, blink, .6 + 4 * up), mouth)
    sp.run(['node', here.parents[1] / 'flow-001/Sejdeln/still.cjs', '--sequence', folder, '--street'], check=True)


def piece(t15, a, first, frames):
    """Koda ett stycke. Nivån mäts på första rutan, ritad som förut, mot samma ruta i grunden."""
    import numpy as np
    t11, t12, t14 = t15.t11, t15.t12, t15.t14

    def planes(raw):
        return np.split(np.frombuffer(raw, np.uint8).astype('int16'), [1920 * 1080, 1920 * 1080 + 960 * 540])
    same = sp.run(['ffmpeg', '-v', 'error', *t11.PIPE, '-vf', t11.COLOUR + 'format=yuv420p', '-f', 'rawvideo', '-'],
                  input=first.tobytes(), stdout=sp.PIPE, check=True).stdout
    was = sp.check_output(['ffmpeg', '-v', 'error', '-i', d / 'fore18.mp4', '-vf', f"select='eq(n\\,{a})'",
                           '-frames:v', '1', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'])
    step = []
    for old, new in zip(planes(was), planes(same)):
        diff = old - new
        step.append(float(diff[abs(diff - np.median(diff)) <= 2].mean()))
    step[0] -= t14.ENCODE
    y, u, v = (round(x * 256) for x in step)
    grade = t11.COLOUR + f'format=yuv420p16le,lutyuv=y=val{y:+d}:u=val{u:+d}:v=val{v:+d},format=yuv420p'
    with sp.Popen(['ffmpeg', '-v', 'error', '-y', *t11.PIPE, '-vf', grade, *t12.X264, d / f'n18-{a}.mp4'], stdin=sp.PIPE) as p:
        for im in frames:
            assert im.shape == (1920, 1080, 3)
            p.stdin.write(memoryview(im))
        p.stdin.close()
        assert p.wait() == 0
    print(a, [round(x, 2) for x in step], flush=True)


def picture(t15, look, speech):
    import cv2 as cv
    import numpy as np
    typ, f = look.typ, look.f
    # Kortet i låset kommer ur en äldre film och ritas inte av scenen. Samma rutor, med "Ingrid." från ordet sägs.
    a, b = PIECES[0]
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', d / 'fore18.mp4', '-vf', f"select='between(n\\,{a}\\,{b - 1})',"
                           'scale=in_color_matrix=bt709:in_range=tv,format=bgr24', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'])
    card = np.frombuffer(raw, np.uint8).reshape(b - a, 1920, 1080, 3)
    piece(t15, a, card[0], (titled(look, card[n - a].copy(), INSERT, cue(DOOR, n)) for n in range(a, b)))
    # Tvåbilden: Emmas mun följer den nya rösten.
    before = door_old(look)
    lips = mouths(speech[0], range(INSERT, INSERT + EXTRA), [m for m in before.values() if m[0] > .5])
    piece(t15, INSERT, door(look, 0, before[0], (111, 'Ingrid.')),
          (door(look, n - INSERT, lips[n], cue(DOOR, n)) for n in range(INSERT, INSERT + EXTRA)))
    # Sejdeln: mun och text. Den gamla repliken låg på scenrutorna 4948 till 4995.
    index = lambda n: round(f.C[typ.timeline[n - EXTRA]][0], 4)
    span = range(4994, 5052)
    old = [m for n in span for who, m in [f.f.lips[index(n)]] if who == 'E' and m and m[0] > .5]
    shot = lambda folder, n, text: titled(look, cv.imread(str(d / folder / f'pair{n - EXTRA - 4918}.png')), n - EXTRA, text)
    firsts = [shot('pub', a, typ.cue.get(a - EXTRA)) for a, b in PIECES[2:]]
    pub(look, mouths(speech[1], span, old))
    for (a, b), first in zip(PIECES[2:], firsts):
        piece(t15, a, first, (shot('pub18', n, cue(PUB, n)) for n in range(a, b)))


def sound(t15, look):
    """Ta bort de gamla rösterna ur ljudet och lägg in de nya på samma styrka."""
    import numpy as np
    from scipy.io import wavfile
    from scipy.signal import butter, sosfilt
    typ = look.typ
    rate, pcm = wavfile.read(d / 'v15-fore18.wav')
    assert rate == RATE and len(pcm) == sm(5119)
    y = pcm.astype('f8') / 32767
    stem = np.load(d / 'tempo/voice.npy', mmap_mode='r')
    speech = placed(DOOR), placed(PUB)
    db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    # Tvåbilden: Tempo 10 lade två röster rakt på lokalens sorl. Samma räkning här, med omvänt tecken.
    voices, lo = np.zeros((sm(EXTRA), 2)), sm(INSERT)
    start = typ.timeline[2634]
    rate, temp = wavfile.read(here.parent / 'Tempo-v10' / 'Emma-provisorisk.wav')
    temp = sosfilt(butter(2, [110, 7600], fs=RATE, btype='bandpass', output='sos'), temp)
    for x, offset, peak in ((stem[sm(start):sm(start + 16)], 1, .31), (temp[:, None], 24, .36)):
        z = x.astype('float64')
        z *= peak / np.max(np.abs(z))
        ramp = np.linspace(0, 1, 260)[:, None]
        z[:260] *= ramp
        z[-260:] *= ramp[::-1]
        voices[sm(offset):sm(offset) + len(z)] += z
    before = db(y[lo:lo + len(voices)])
    y[lo:lo + len(voices)] -= voices
    # Styrkan följer Emmas replik strax före ("Det är helt tyst."), inte den svagare tillfälliga rösten.
    level = t15.active(y[round(150.5 * RATE):round(152.94 * RATE)].mean(1)) / t15.active(speech[0][speech[0] != 0])
    y += (level * speech[0])[:, None]
    print(f'tvåbilden: {before:.1f} dB med gamla röster, {db(y[lo:lo + len(voices)] - (level * speech[0][lo:lo + len(voices)])[:, None]):.1f} dB utan, '
          f'{db(y[lo:lo + len(voices)]):.1f} dB med ny, ny röst {20 * np.log10(level):+.1f} dB', flush=True)
    # Sejdeln: som i Tempo 15, med röstlagret flyttat förbi de infogade rutorna.
    voice = np.zeros((typ.sm(typ.N), 2))
    for a, b in typ.keep:
        voice[typ.sm(typ.dest(a)):typ.sm(typ.dest(b))] = stem[typ.sm(a):typ.sm(b)]
    lo, hi = (round(t * RATE) for t in PUB['old'])
    old = voice[lo - sm(EXTRA):hi - sm(EXTRA)]
    gain = float((y[lo:hi] * old).sum() / (old * old).sum())
    assert .5 < gain < 2, gain
    ramp = np.minimum(1, np.minimum(np.arange(hi - lo), np.arange(hi - lo)[::-1]) / 882)[:, None]
    before = db(y[lo:hi])
    y[lo:hi] -= gain * old * ramp
    rest = db(y[lo:hi])
    level = gain * t15.active(old.mean(1)) / t15.active(speech[1][speech[1] != 0])
    y += (level * speech[1])[:, None]
    print(f'Sejdeln: mixnivå {gain:.2f}, {before:.1f} dB med gammal replik, {rest:.1f} dB utan, {db(y[lo:hi]):.1f} dB med ny', flush=True)
    assert np.abs(y).max() < 1, np.abs(y).max()
    wavfile.write(d / 'v15.wav', RATE, np.round(y * 32767).astype('<i2'))
    return speech


def subtitles():
    blocks = [b.split('\n', 2)[1:] for b in (d / 'fore18.srt').read_text().strip().split('\n\n')]
    assert len(blocks) == 112 and blocks[80][1] == 'Ingrid.' and 'mysigt' in blocks[110][1]
    new = lambda line: [[f'{ms(a)} --> {ms(b)}', text] for _, a, b, text in line['text']]
    blocks = blocks[:80] + new(DOOR) + blocks[82:110] + new(PUB) + blocks[111:]
    times = [re.findall(r'[\d:,]+', times) for times, _ in blocks]
    assert all(a[1] <= b[0] for a, b in zip(times, times[1:]))
    (d / 'joined15.srt').write_text(''.join(f'{i}\n{times}\n{text}\n\n' for i, (times, text) in enumerate(blocks, 1)))


def splice(t15):
    import cv2 as cv
    import numpy as np
    cuts = sorted({n for pair in PIECES for n in pair})
    t15.ff('-i', d / 'fore18.mp4', '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', ','.join(map(str, cuts)),
           '-reset_timestamps', '1', '-segment_format', 'mp4', d / 'c18-%03d.mp4')
    queue = [(d / (f'n18-{a}.mp4' if (a, b) in PIECES else f'c18-{i:03d}.mp4'), b - a)
             for i, (a, b) in enumerate(zip([0, *cuts], [*cuts, 5119]))]
    for file, n in queue:
        assert int(t15.probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join18.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))
    t15.ff('-f', 'concat', '-safe', '0', '-i', d / 'join18.txt', '-i', d / 'v15.wav', '-map', '0:v', '-map', '1:a',
           '-c:v', 'copy', '-video_track_timescale', '24000', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart',
           d / 'joined15.mp4')
    # Utanför styckena är bilden orörd. I styckena får rutor utan ny mun eller text inte ha flyttat sig i nivå.
    old, film, drift = cv.VideoCapture(str(d / 'fore18.mp4')), cv.VideoCapture(str(d / 'joined15.mp4')), {}
    still = [*range(3675, 3689), *range(4972, 4990), *range(5054, 5068)]
    for n in range(5119):
        (ok, p), (fine, im) = old.read(), film.read()
        assert ok and fine, n
        if not any(a <= n < b for a, b in PIECES):
            assert np.array_equal(p, im), n
        elif n in still:
            diff = im.astype('int16') - p
            drift[n] = abs(float(diff[abs(diff - np.median(diff)) <= 2].mean()))
    worst = max(drift, key=drift.get)
    assert drift[worst] < .5, (worst, drift[worst])
    print(f'nya repliker: orörda rutor identiska, {len(drift)} omritade rutor utan ny regi inom {drift[worst]:.2f} nivåer '
          f'(störst i ruta {worst})', flush=True)


def cut():
    """Tempo 16:s klipp av överlämningen och skålen, med en textfil som har ett block mer."""
    t16 = load('Tempo-v16')
    t16.v15 = d / 'joined15.mp4'
    t16.picture()
    t16.sound()
    out = []
    for block in (d / 'joined15.srt').read_text().strip().split('\n\n'):
        n, times, text = block.split('\n', 2)
        a, b = (round((int(h) * 3600 + int(m) * 60 + int(s) + int(t) / 1000) * 24)
                for h, m, s, t in re.findall(r'(\d+):(\d+):(\d+),(\d+)', times))
        assert b <= t16.A or a >= t16.B, n
        if a >= t16.B:
            a, b = a - t16.GONE, b - t16.GONE
        out.append(f'{n}\n{ms(a)} --> {ms(b)}\n{text}\n\n')
    assert len(out) == 113
    (d / 'joined16.srt').write_text(''.join(out))
    t16.ff('-f', 'concat', '-safe', '0', '-i', d / 'join16.txt', '-i', d / 'v16.wav', '-map', '0:v', '-map', '1:a',
           '-c:v', 'copy', '-video_track_timescale', '24000', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart',
           d / 'joined16.mp4')
    t16.verify()


if __name__ == '__main__':
    print(d, flush=True)
    if '--fortsatt' not in sys.argv or not (d / 'fore18.mp4').exists():
        for old in d.glob('n15-*.mp4'):
            old.unlink()
        sp.run([sys.executable, '-B', here.parent / 'Tempo-v15' / 'bygg.py'], check=True)
        load('Tempo-v17').music()
        for name in ('joined15.mp4', 'joined15.srt', 'v15.wav'):
            shutil.copyfile(d / name, d / name.replace('joined15', 'fore18').replace('v15.wav', 'v15-fore18.wav'))
    t15 = load('Tempo-v15')
    look, regi14 = t15.t14.stage()
    regi14.install()
    speech = sound(t15, look)
    picture(t15, look, speech)
    subtitles()
    splice(t15)
    cut()
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined16' + suffix), target.with_suffix(suffix))
        print(target)
