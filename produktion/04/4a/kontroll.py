"""Validate the delivered cuts against local 4A picture and sound cues."""
import json
from pathlib import Path
from subprocess import check_output
import wave
import numpy as np

root = Path(__file__).parent
timing = json.loads((root/'tider.json').read_text())
with wave.open(str(root/'mix.wav')) as wav:
    rate = wav.getframerate()
    reference = np.frombuffer(wav.readframes(wav.getnframes()), '<i2').astype(float)


def audio_frame(data, n):
    return data[round(n*rate/24):round((n+1)*rate/24)]


for offset, suffix, subtitle in [(0, '', 'Toalettkon'), (96, '-Pustervik', 'Pustervik')]:
    movie = root/f'Burkarna{suffix}.mp4'
    streams = json.loads(check_output(['ffprobe', '-v', 'error', '-show_streams',
                                      '-of', 'json', movie]))['streams']
    video, audio, text = streams
    count = timing['total'] + offset
    assert (video['width'], video['height'], video['r_frame_rate']) == (1920, 1080, '24/1')
    assert int(video['nb_frames']) == count
    assert abs(float(audio['duration'])-count/24) < .001
    assert audio['tags']['language'] == text['tags']['language'] == 'swe'
    cmd = ['ffmpeg', '-v', 'error', '-i', movie]
    captions = check_output(cmd+['-map', '0:s', '-f', 'srt', '-'], text=True)
    assert captions.strip() == (root/f'{subtitle}.srt').read_text().strip()
    x = np.frombuffer(check_output(cmd+['-map', '0:a', '-ac', '1', '-ar', str(rate),
                                       '-f', 's16le', '-']), '<i2')
    cues = []
    for frame in [420, 433, 479]:
        hit = audio_frame(x, frame+offset)
        corr = np.corrcoef(hit, audio_frame(reference, frame))[0, 1]
        assert corr > .94, (movie.name, frame, corr)
        cues.append((frame+offset, round(float(corr), 3)))
    # Ignore the first half-second where the room overlaps the street.
    start = rate//2
    sound = x[offset*rate//24:offset*rate//24+len(reference)]
    assert np.corrcoef(sound[start:], reference[start:])[0, 1] > .985
    print(movie.name, count, 'rutor, ljudkorrelation vid knäpp och skål', cues)
