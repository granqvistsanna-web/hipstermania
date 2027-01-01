"""Bygg 001 Tempo 17: replikerna vid knackningen får luft, och basisten får en basgång.

export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
TEMPO17=<arbetsmapp> python3 -B Tempo-v17/bygg.py [--publish]

Tre steg i samma arbetsmapp: Tempo 15 byggs om ur Tempo 14 med tiderna i Tempo-v17/repliker.json,
basgången läggs i ljudet, och Tempo 16:s klipp av överlämningen och skålen görs på resultatet.
Arbetsmappen ska vara förberedd som för Tempo 14 (ansikten, ljus, ljudlager).
"""
import importlib.util
import os
import shutil
import subprocess as sp
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
d = Path(os.environ['TEMPO17'])
target = here.parents[3] / '001-TikTok-Tempo-v17-polerad.mp4'
RATE = 44100
SHOT = 2452, 2484                    # basisten på scen, rutor på Tempo 15:s klocka
KICK, BEAT = 102.245, .26            # barens dunk genom väggen: första slaget i bilden och avståndet mellan slagen
NOTES = 82.41, 98.00, 110.00, 123.47, 146.83      # E G A H D, en stigande gång som klipps av med bilden
LEVEL = -27                          # dB effektivvärde, åtta under Emmas röst i bilden


def pluck(freq, length, rng):
    """Knäppt sträng: en brusstöt i en återkopplad fördröjning med mjukt filter (Karplus och Strong)."""
    import numpy as np
    from scipy import signal
    period = int(RATE / freq)
    burst = np.zeros(length)
    soft = np.hanning(int(period * .15))                # rundar anslaget: bas, inte cembalo
    burst[:period] = np.convolve(rng.uniform(-1, 1, period), soft / soft.sum(), 'same')
    loop = np.zeros(period + 2)
    loop[0], loop[period], loop[period + 1] = 1, -.498, -.498
    return signal.lfilter([1], loop, burst)


def riff():
    import numpy as np
    from scipy import signal
    a, b = (round(q * RATE / 24) for q in SHOT)
    out, rng = np.zeros(b - a), np.random.default_rng(17)
    for i, freq in enumerate(NOTES):
        lo = round((KICK + i * BEAT) * RATE) - a
        hi = min(len(out), round((KICK + (i + 1) * BEAT) * RATE) - a) if i + 1 < len(NOTES) else len(out)
        note = pluck(freq, hi - lo, rng)
        note[-441:] *= np.linspace(1, 0, 441)          # nästa ton dämpar den förra
        out[lo:hi] += note / np.abs(note).max()
    out = np.tanh(1.6 * out)                           # lite mättnad, så att gången hörs i en telefon
    out = signal.sosfilt(signal.butter(2, 60, 'highpass', fs=RATE, output='sos'), out)
    out[-1764:] *= np.linspace(1, 0, 1764)             # klipps av med bilden
    return a, out * 10 ** (LEVEL / 20) / np.sqrt(np.mean(out ** 2))


def music():
    import numpy as np
    from scipy.io import wavfile
    rate, y = wavfile.read(d / 'v15.wav')
    assert rate == RATE
    a, bass = riff()
    y = y.astype('f8')
    y[a:a + len(bass)] += 32767 * bass[:, None]
    peak = np.abs(y[a:a + len(bass)]).max() / 32767
    assert peak < .98, peak
    wavfile.write(d / 'v15.wav', RATE, np.round(y).astype('<i2'))
    print(f'basgång {a / RATE:.2f} till {(a + len(bass)) / RATE:.2f} s, {LEVEL} dB, topp i bilden {20 * np.log10(peak):.1f} dB', flush=True)


def cut():
    """Tempo 16:s klipp av överlämningen och skålen, på den nya grunden i arbetsmappen."""
    spec = importlib.util.spec_from_file_location('bygg16', here.parent / 'Tempo-v16' / 'bygg.py')
    t16 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t16)
    t16.v15 = d / 'joined15.mp4'
    t16.picture()
    t16.sound()
    t16.subtitles()
    t16.ff('-f', 'concat', '-safe', '0', '-i', d / 'join16.txt', '-i', d / 'v16.wav', '-map', '0:v', '-map', '1:a',
           '-c:v', 'copy', '-video_track_timescale', '24000', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart',
           d / 'joined16.mp4')
    t16.verify()


if __name__ == '__main__':
    os.environ.update(TEMPO15=str(d), TEMPO16=str(d), REPLIKER15=str(here / 'repliker.json'))
    for old in d.glob('n15-*.mp4'):
        old.unlink()                                    # stycken från en körning med andra tider
    sp.run([sys.executable, '-B', here.parent / 'Tempo-v15' / 'bygg.py'], check=True)
    music()
    cut()
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined16' + suffix), target.with_suffix(suffix))
        print(target)
