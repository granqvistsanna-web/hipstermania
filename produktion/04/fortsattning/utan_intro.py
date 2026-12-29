"""Start on Emma in the queue, using the indoor 4A mix from the first sample."""
import json
import subprocess
import tempfile
import wave
from pathlib import Path
import numpy as np
from klipp import here, rate, read, sample, stamp

part = json.loads((here/'tider.json').read_text())
scene = json.loads((here.parent/'4a/tider.json').read_text())
lead = scene['total'] - 12
subs = scene['subs'] + [[a+lead,b+lead,t] for a,b,t in part['subs']]
text = '\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{line}\n'
                 for i,(a,b,line) in enumerate(subs,1))
dest = here/('Burkarna-'+part['exportName'])
film = here/('Pustervik-'+part['exportName'])
pcm = np.concatenate([read(here.parent/'4a/mix.wav')[:sample(lead)],read(here/'mix.wav')])
with tempfile.TemporaryDirectory(dir=here) as work:
    audio = Path(work)/'inne.wav'
    temp = Path(work)/dest.name
    with wave.open(str(audio),'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(pcm.tobytes())
    # The cut at frame 96 may fall between keyframes.
    subprocess.run([
        'ffmpeg','-v','error','-y','-ss','4','-i',film,'-i',audio,'-f','srt','-i','pipe:0',
        '-map','0:v','-map','1:a','-map','2:s','-c:v','libx264','-preset','veryfast',
        '-crf','13','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-c:s','mov_text',
        '-metadata:s:a:0','language=swe','-metadata:s:s:0','language=swe',
        '-disposition:s:0','0','-movie_timescale','88200','-movflags','+faststart',temp],
        input=text.encode(),check=True)
    v,a,s = json.loads(subprocess.check_output([
        'ffprobe','-v','error','-show_streams','-of','json',temp]))['streams']
    assert (v['width'],v['height'],v['r_frame_rate']) == (1920,1080,'24/1')
    assert int(v['nb_frames']) == lead+part['total']
    assert abs(float(a['duration'])-len(pcm)/rate) < .001
    def extract(stream,fmt):
        return subprocess.check_output(['ffmpeg','-v','error','-i',temp,'-map',stream,'-f',fmt,'-'])
    assert extract('0:s:0','srt').decode().strip() == text.strip()
    decoded = np.frombuffer(extract('0:a:0','f32le'),'<f4')
    assert np.corrcoef(pcm,decoded[:len(pcm)])[0,1] > .98
    temp.replace(dest)
    print(dest.name, v['nb_frames'], 'rutor')
