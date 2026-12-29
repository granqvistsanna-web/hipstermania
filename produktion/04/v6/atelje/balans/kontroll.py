"""Kontrollera hela filmen och ta ut vaktens scen från den färdiga mastern."""
from pathlib import Path
import json
import re
import subprocess as sp
import numpy as np

here = Path(__file__).resolve().parent
movie = here / 'Toalettkon-Sejdeln.mp4'
clip = here / 'Vakten.mp4'
fps, rate, join, count = 24, 44100, 5285, 5579

def probe(file, frames):
    info = json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', file]))
    video, audio, *_ = info['streams']
    assert video['codec_name'] == 'h264' and video['avg_frame_rate'] == '24/1'
    assert (video['width'], video['height']) == (1920,1080)
    assert int(video['nb_frames']) == frames
    assert audio['codec_name'] == 'aac' and int(audio['sample_rate']) == rate
    assert abs(float(video['duration']) - float(audio['duration'])) < 0.01
    print(file.name, frames, video['duration'])
    return info['streams']

def soundtrack(path):
    raw = sp.check_output(['ffmpeg','-v','error','-i',path,'-map','0:a','-ac','1','-ar',str(rate),'-f','f32le','-'])
    return np.frombuffer(raw, dtype='<f4')

def captions(text):
    blocks = re.split(r'\n\s*\n', text.strip())
    return [(b.splitlines()[1], ' '.join(b.splitlines()[2:])) for b in blocks]

def main():
    streams = probe(movie, count)
    assert streams[2]['tags']['language'] == 'swe'
    sub = sp.check_output(['ffmpeg','-v','error','-i',movie,'-map','0:s:0','-f','srt','-']).decode()
    cues = captions(sub)
    assert len(cues) == 84 and cues == captions(movie.with_suffix('.srt').read_text())
    print(len(cues), 'texter med rätt tider')
    samples = soundtrack(movie)
    cut = int(join*rate/fps+.5)
    for start, source, end in [(0,here.parent/'ingrid/Toalettkon-Ingrid-PNG-16x9.mp4',cut),
                               (cut,here.parents[2]/'4g/mix.wav',round(count*rate/fps))]:
        original = soundtrack(source)
        n = min(len(original),end-start)
        score = np.corrcoef(samples[start:start+n],original[:n])[0,1]
        print('Ljud', source.name, round(score,5))
        assert score > .98
    # Decode every video frame and check the actual count.
    log = sp.check_output(['ffmpeg','-v','error','-xerror','-i',movie,'-map','0:v','-progress','pipe:1','-f','null','-'])
    assert int(re.findall(rb'frame=(\d+)',log)[-1]) == count
    first, end = 4233, 5271
    sp.run(['ffmpeg','-v','error','-y','-ss',str(first/fps),'-i',movie,
            '-t',str((end-first)/fps),'-map','0:v','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','16',
            '-c:a','aac','-b:a','192k','-movflags','+faststart',clip],check=True)
    probe(clip, end-first)

if __name__ == '__main__':
    main()
