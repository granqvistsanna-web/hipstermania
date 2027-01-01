"""Bygg 001 Tempo 19: samma film som Tempo 18 med ljudet lyft till mobilstyrka.

TEMPO19=<tom arbetsmapp> [TEMPO18=<Tempo 18:s arbetsmapp>] python3 -B Tempo-v19/bygg.py [--publish]

Hela mixen höjs lika mycket, till -14 LUFS, och en begränsare håller topparna under -1 dBTP.
Bilden kopieras orörd. Med TEMPO18 tas ljudet ur arbetsmappens v16.wav, annars ur den publicerade filmen.
"""
import hashlib
import os
import re
import shutil
import subprocess as sp
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
prod = here.parents[4]
v18 = prod / '001-TikTok-Tempo-v18-polerad.mp4'
target = prod / '001-TikTok-Tempo-v19-polerad.mp4'
d = Path(os.environ['TEMPO19'])
master = Path(os.environ.get('TEMPO18', '')) / 'v16.wav'
source = master if master.is_file() else v18
TARGET, CEILING, LIMIT = -14.0, -1.0, -1.5      # LUFS, dBTP i färdig fil, begränsarens tak i dBFS


def loudness(file, *filters):
    """Sammanvägd styrka i LUFS och sann topp i dBFS."""
    log = sp.run(['ffmpeg', '-hide_banner', '-nostats', '-i', file, '-map', '0:a', '-af', ','.join([*filters, 'ebur128=peak=true']),
                  '-f', 'null', '-'], capture_output=True, text=True, check=True).stderr.split('Summary:')[1]
    return float(re.search(r'I:\s+(-?[\d.]+) LUFS', log)[1]), float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', log)[1])


def pcm(file):
    import numpy as np
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', file, '-map', '0:a', '-ar', '44100', '-f', 'f32le', '-'])
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


def video(file):
    return hashlib.md5(sp.check_output(['ffmpeg', '-v', 'error', '-i', file, '-map', '0:v', '-c', 'copy', '-f', 'h264', '-'])).hexdigest()


if __name__ == '__main__':
    import numpy as np
    before, peak = loudness(source)
    lift = round(TARGET - before, 1)
    chain = [f'volume={lift}dB', f'alimiter=limit={10 ** (LIMIT / 20):.4f}:attack=5:release=50:level=false:latency=true'] if lift > 0 else []
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', v18, '-i', source, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
            *(['-af', ','.join(chain), '-c:a', 'aac', '-b:a', '256k'] if chain else ['-c:a', 'copy']),
            '-video_track_timescale', '24000', '-movflags', '+faststart', d / 'joined19.mp4'], check=True)
    shutil.copyfile(v18.with_suffix('.srt'), d / 'joined19.srt')
    # Bilden är densamma, ljudet ligger kvar i tid, styrkan och toppen hamnar där de ska.
    after, top = loudness(d / 'joined19.mp4')
    old, new = pcm(v18), pcm(d / 'joined19.mp4')
    assert video(v18) == video(d / 'joined19.mp4') and len(old) == len(new)
    a, b = old.mean(1)[44100:10 * 44100], new.mean(1)
    lag = max(range(-400, 401), key=lambda k: float(a @ b[44100 + k:10 * 44100 + k]))
    assert lag == 0 and abs(after - TARGET) < .3 and top <= CEILING, (lag, after, top)
    held = np.abs(old).max(1) * 10 ** (lift / 20) > 10 ** (LIMIT / 20)
    print(f'{before:.1f} LUFS och topp {peak:.1f} dBFS före, {lift:+.1f} dB, {after:.1f} LUFS och topp {top:.1f} dBTP efter, '
          f'begränsaren rör {held.mean() * 100:.2f} % av ljudet, bilden orörd', flush=True)
    if '--publish' in sys.argv:
        assert not target.exists() and not target.with_suffix('.srt').exists()
        for suffix in ('.srt', '.mp4'):
            shutil.copyfile(d / ('joined19' + suffix), target.with_suffix(suffix))
        print(target)
