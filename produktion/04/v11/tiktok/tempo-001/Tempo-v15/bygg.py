"""Bygg 001 Tempo 15 ur Tempo 14: nya repliker för Emma och Ingrid.

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
python3 -B Tempo-v15/bygg.py [--publish]

repliker.json anger för varje replik: tagningen i roster/, den gamla replikens tid i filmen (sekunder),
delarna som klipps ur tagningen (från, till, plats i filmen) och textblocken (nummer, första ruta, slutruta, text).
Rösterna spelas i inspelad hastighet. Munnarna följer den nya röstens styrka. Bara styckena runt replikerna
ritas om, resten av bilden kopieras ur Tempo 14. Sätt TEMPO15 till en arbetsmapp med ansikten, ljus och ljudlager.
"""
import importlib.util
import json
import multiprocessing
import os
import re
import shutil
import subprocess as sp
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
os.environ['TEMPO14'] = os.environ.get('TEMPO15') or tempfile.mkdtemp(prefix='hip001v15-')
spec = importlib.util.spec_from_file_location('tempo14', here.parent / 'Tempo-v14' / 'bygg.py')
t14 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t14)
t12, t11, d, ff, probe = t14.t12, t14.t11, t14.d, t14.ff, t14.probe
v14 = t14.target
target = v14.with_name('001-TikTok-Tempo-v15-polerad.mp4')
LINES = json.loads(Path(os.environ.get('REPLIKER15') or here / 'repliker.json').read_text())   # Tempo 17 byter tider
FRAMES, INSERT, RATE = t14.FRAMES, t14.INSERT, 44100
CLOSED = [0, 6, 0, 0]
assert all(row[2] <= INSERT for line in LINES for row in line['text'])     # före de infogade rutorna: filmruta = scenruta


def take(line):
    import numpy as np
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', here / 'roster' / line['tagning'],
                           '-ar', str(RATE), '-ac', '1', '-f', 'f32le', '-'])
    return np.frombuffer(raw, '<f4').astype('f8')


def placed(line, length):
    """Tagningens delar på filmens klocka, i mono och i inspelad hastighet."""
    import numpy as np
    out, x = np.zeros(length), take(line)
    fade = np.linspace(0, 1, 441)
    for a, b, at in line['delar']:
        part = x[round(a * RATE):round(b * RATE)].copy()
        part[:441] *= fade
        part[-441:] *= fade[::-1]
        lo = round(at * RATE)
        assert not out[lo:lo + len(part)].any()
        out[lo:lo + len(part)] += part
    return out


def active(x):
    """Effektivvärdet där det talas: block om 10 ms högst 30 dB under det starkaste."""
    import numpy as np
    power = np.add.reduceat(x ** 2, range(0, len(x) - 441, 441)) / 441
    return float(np.sqrt(power[power > power.max() / 1000].mean()))


def sound(look):
    """Tempo 10:s ljud med de gamla replikerna borttagna ur röstlagret och de nya inlagda på samma nivå."""
    import numpy as np
    from scipy.io import wavfile
    typ = look.typ
    if not (d / 'v10.wav').exists():
        import bygg as tempo10
        tempo10.soundtrack()
    rate, pcm = wavfile.read(d / 'v10.wav')
    assert rate == RATE and len(pcm) == typ.sm(FRAMES)
    y = pcm.astype('f8') / 32767
    stem = np.load(d / 'tempo/voice.npy', mmap_mode='r')
    voice = np.zeros((typ.sm(typ.N), 2))
    for a, b in typ.keep:
        voice[typ.sm(typ.dest(a)):typ.sm(typ.dest(b))] = stem[typ.sm(a):typ.sm(b)]
    speech = {}
    for n, line in enumerate(LINES):
        lo, hi = (round(t * RATE) for t in line['gammal'])
        old = voice[lo:hi]
        # Mixens nivå på rösten just här, så att den gamla repliken går att dra ifrån.
        gain = float((y[lo:hi] * old).sum() / (old * old).sum())
        assert .5 < gain < 2, gain
        ramp = np.minimum(1, np.minimum(np.arange(hi - lo), np.arange(hi - lo)[::-1]) / 882)[:, None]
        rms = lambda: 20 * np.log10(np.sqrt(np.mean(y[lo:hi].mean(1) ** 2)))
        before = rms()
        y[lo:hi] -= gain * old * ramp
        rest = rms()
        new = placed(line, lo + 20 * RATE)
        level = active(old.mean(1)) / active(new[new != 0])
        y[:len(new)] += (gain * level * new)[:, None]
        speech[n] = new
        print(f"{line['tagning']}: mixnivå {gain:.2f}, ny röst {20 * np.log10(level):+.1f} dB, "
              f"stycket {before:.1f} dB med gammal replik, {rest:.1f} dB utan, {rms():.1f} dB med ny", flush=True)
    assert np.abs(y).max() < 1, np.abs(y).max()
    wavfile.write(d / 'v15.wav', RATE, np.round(y * 32767).astype('<i2'))
    return speech


def mouths(look, speech):
    """Munnens höjd ruta för ruta ur den nya röstens styrka. Formerna lånas av den gamla repliken."""
    import numpy as np
    typ, f = look.typ, look.f
    index = lambda q: round(f.C[typ.timeline[q]][0], 4)
    lips, faces = {}, {}
    for n, line in enumerate(LINES):
        role, x = line['roll'], speech[n]
        a, b = (int(t * 24) for t in line['gammal'])
        old = [m for q in range(a, b + 1) for who, m in [f.f.lips[index(q)]] if who == role and m and m[0] > .5]
        heights = sorted(m[0] for m in old)
        first = min(int(at * 24) for _, _, at in line['delar'])
        last = max(int((at + hi - lo) * 24) for lo, hi, at in line['delar']) + 1
        level = np.array([10 * np.log10(np.mean(x[typ.sm(q):typ.sm(q + 1)] ** 2) + 1e-12) for q in range(first, last)])
        open_ = level > level.max() - 30
        rank = np.argsort(np.argsort(level[open_])) / max(1, open_.sum() - 1)
        target = np.zeros(len(level))
        target[open_] = np.interp(rank, np.linspace(0, 1, len(heights)), heights)
        for q in range(min(a, first), max(b + 1, last)):
            who = f.f.lips[index(q)][0]
            mouth = CLOSED
            if first <= q < last:
                who = role
                if target[q - first]:
                    shape = min(old, key=lambda m: abs(m[0] - target[q - first]))
                    mouth = [round(float(target[q - first]), 2), *shape[1:]]
            lips[q] = (who, mouth)
            if role == 'I':
                faces[typ.timeline[q]] = mouth
    return lips, faces


def cues(look):
    """Textblocken per scenruta, med de nya raderna."""
    cue = dict(look.typ.cue)
    numbers = {row[0] for line in LINES for row in line['text']}
    for q in [q for q, (n, _) in cue.items() if n in numbers]:
        del cue[q]
    for line in LINES:
        for n, a, b, text in line['text']:
            for q in range(a, b):
                assert q not in cue, (n, q)
                cue[q] = (n, text)
    return cue


def subtitles(look):
    blocks = (v14.with_suffix('.srt')).read_text().strip().split('\n\n')
    assert len(blocks) == 112
    for line in LINES:
        for n, a, b, text in line['text']:
            assert blocks[n - 1].split('\n')[0] == str(n)
            blocks[n - 1] = f'{n}\n{look.typ.ms(a)} --> {look.typ.ms(b)}\n{text}'
    times = [re.findall(r'\d+:\d+:\d+,\d+', block.split('\n')[1]) for block in blocks]
    assert all(a[1] <= b[0] for a, b in zip(times, times[1:]))
    (d / 'joined15.srt').write_text('\n\n'.join(blocks) + '\n\n')


def redraw_faces(faces):
    """Rita om Ingrids ansikten för rutorna med ny mun, med samma ritare som förut."""
    rows = json.loads((d / 'faces.json').read_text())
    for j, mouth in faces.items():
        rows[j]['mouth'] = mouth
    (d / 'faces.json').write_text(json.dumps(rows))
    spans = [[min(faces) // 48 * 48, min(faces) // 48 * 48]]
    for j in sorted(faces):
        if j - spans[-1][1] > 48:
            spans.append([j // 48 * 48, j])
        spans[-1][1] = j + 1
    src, count = re.subn(r"process\.argv\.includes\('--v10'\)&&!\[\[.*?\]\]\.some", '!' + json.dumps(spans) + '.some',
                         (d / 'faces.cjs').read_text())
    assert count == 1
    (d / 'faces15.cjs').write_text(src)
    sp.run(['node', 'faces15.cjs', '--closed-smiles'], cwd=d, check=True)


def plan(look, lips, cue):
    f, typ = look.f, look.typ
    index = lambda q: round(f.C[typ.timeline[q]][0], 4)
    changed = {q for q, (who, mouth) in lips.items() if (f.f.lips[index(q)][1] or CLOSED)[:2] != mouth[:2]}
    changed |= {q for q in set(cue) | set(typ.cue) if cue.get(q) != typ.cue.get(q)}
    keys = sorted({int(row.split(',')[0]) // 1000 for row in probe(v14, 'v', 'packet=pts,flags') if 'K' in row} | {FRAMES})
    # Varje stycke mellan nyckelbilder mäts för sig: nivån i Tempo 14 skiljer mellan bilderna.
    return sorted(changed), sorted({(max(k for k in keys if k <= q), min(k for k in keys if k > q)) for q in changed})


def direct(look, lips, cue):
    f, typ = look.f, look.typ
    for q, (who, mouth) in lips.items():
        f.f.lips[round(f.C[typ.timeline[q]][0], 4)] = (who, mouth)
    typ.cue.clear()
    typ.cue.update(cue)
    typ.banner.cache_clear()


def shoot(job):
    import numpy as np
    (a, b), lips, cue = job
    look, regi14 = t14.stage()
    regi14.install()

    def planes(raw):
        return np.split(np.frombuffer(raw, np.uint8).astype('int16'), [1920 * 1080, 1920 * 1080 + 960 * 540])
    # Nivån mäts på styckets första ruta, ritad som i Tempo 14, mot samma ruta i Tempo 14.
    same = sp.run(['ffmpeg', '-v', 'error', *t11.PIPE, '-vf', t11.COLOUR + 'format=yuv420p', '-f', 'rawvideo', '-'],
                  input=look.frame(a).tobytes(), stdout=sp.PIPE, check=True).stdout
    was = sp.check_output(['ffmpeg', '-v', 'error', '-i', v14, '-vf', f"select='eq(n\\,{a})'", '-frames:v', '1',
                           '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'])
    step = []
    for old, new in zip(planes(was), planes(same)):
        diff = old - new
        step.append(float(diff[abs(diff - np.median(diff)) <= 2].mean()))
    step[0] -= t14.ENCODE
    y, u, v = (round(x * 256) for x in step)
    grade = t11.COLOUR + f'format=yuv420p16le,lutyuv=y=val{y:+d}:u=val{u:+d}:v=val{v:+d},format=yuv420p'
    direct(look, lips, cue)
    film = d / f'w15-{a}.mp4'
    with sp.Popen(['ffmpeg', '-v', 'error', '-y', *t11.PIPE, '-vf', grade, *t12.X264, film], stdin=sp.PIPE) as p:
        for q in range(a, b):
            p.stdin.write(memoryview(look.frame(q)))
        p.stdin.close()
        assert p.wait() == 0
    film.rename(d / f'n15-{a}.mp4')
    print(a, b, [round(x, 2) for x in step], flush=True)


def join(new):
    cuts = sorted({n for pair in new for n in pair} - {0, FRAMES})
    # Dela på rutnummer, som i Tempo 14.
    ff('-i', v14, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', ','.join(map(str, cuts)),
       '-reset_timestamps', '1', '-segment_format', 'mp4', d / 'c15-%03d.mp4')
    queue = []
    for i, (a, b) in enumerate(zip([0, *cuts], [*cuts, FRAMES])):
        queue.append((d / (f'n15-{a}.mp4' if (a, b) in new else f'c15-{i:03d}.mp4'), b - a))
    assert sum(n for _, n in queue) == FRAMES and sum(f.name.startswith('n15') for f, _ in queue) == len(new)
    for file, n in queue:
        assert int(probe(file, 'v', 'stream=nb_frames')[0]) == n, (file, n)
    (d / 'join15.txt').write_text(''.join(f"file '{file.name}'\nduration {n / 24:.9f}\n" for file, n in queue))
    ff('-f', 'concat', '-safe', '0', '-i', d / 'join15.txt', '-i', d / 'v15.wav', '-map', '0:v', '-map', '1:a',
       '-c:v', 'copy', '-video_track_timescale', '24000', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart',
       d / 'joined15.mp4')


def verify(new, changed):
    import cv2 as cv
    import numpy as np
    movie = d / 'joined15.mp4'
    assert sorted(map(int, probe(movie, 'v', 'packet=pts'))) == list(range(0, FRAMES * 1000, 1000))
    assert (d / 'joined15.srt').read_text().count(' --> ') == 112

    def pcm(path):
        raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-f', 'f32le', '-'])
        return np.frombuffer(raw, np.float32).reshape(-1, 2)
    x, y = pcm(v14), pcm(movie)
    assert abs(len(x) - len(y)) < 2048
    quiet, edge = 1, 0
    for line in sorted(LINES, key=lambda line: line['gammal'][0]) + [None]:
        # Utanför replikerna ska ljudet vara det gamla.
        stop = len(y) if line is None else round((min(line['gammal'][0], *(at for _, _, at in line['delar'])) - .1) * RATE)
        if stop - edge > RATE // 2:
            p, q = x[edge:stop], y[edge:stop]
            quiet = min(quiet, float((p * q).sum() / np.sqrt((p * p).sum() * (q * q).sum())))
        if line:
            edge = round((max(line['gammal'][1], *(at + b - a for a, b, at in line['delar'])) + .1) * RATE)
    assert quiet > .995, quiet
    old, film = cv.VideoCapture(str(v14)), cv.VideoCapture(str(movie))
    drift = {}
    for q in range(FRAMES):
        (ok, p), (fine, im) = old.read(), film.read()
        assert ok and fine, q
        if not any(a <= q < b for a, b in new):
            assert np.array_equal(p, im), q
        elif q not in changed:
            diff = im.astype('int16') - p
            drift[q] = abs(float(diff[abs(diff - np.median(diff)) <= 2].mean()))
    assert not film.read()[0] and not im.any()
    worst = max(drift, key=drift.get)
    assert drift[worst] < .75, (worst, drift[worst])
    print(f'{FRAMES} rutor, 112 textblock, ljudet utanför replikerna som i Tempo 14 (lägsta korrelation {quiet:.4f}), '
          f'orörda rutor identiska, {len(drift)} omritade rutor utan ny regi inom {drift[worst]:.2f} nivåer '
          f'(störst i ruta {worst}), sista rutan svart')


if __name__ == '__main__':
    print(d, flush=True)
    look, regi14 = t14.stage()
    regi14.install()
    lips, faces = mouths(look, sound(look))
    cue = cues(look)
    subtitles(look)
    changed, new = plan(look, lips, cue)
    print(len(changed), 'rutor ändras,', len(new), 'stycken ritas om:', new, flush=True)
    redraw_faces(faces)
    todo = [(pair, lips, cue) for pair in new if not (d / f'n15-{pair[0]}.mp4').exists()]
    with multiprocessing.Pool(4, maxtasksperchild=1) as pool:
        pool.map(shoot, todo, chunksize=1)
    join(new)
    verify(new, set(changed))
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined15' + suffix), target.with_suffix(suffix))
        print(target)
