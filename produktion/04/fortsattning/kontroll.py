"""Read back the delivered cut, including subtitles and audio at the seam."""
from pathlib import Path
import json
import subprocess
import numpy as np
from klipp import here, cut, read, sample, rate

data = json.loads((here/'tider.json').read_text())
film = here/data['exportName']
streams = json.loads(subprocess.check_output([
    'ffprobe','-v','error','-show_streams','-of','json',film]))['streams']
video, sound, text = streams
assert (video['width'],video['height'],video['r_frame_rate']) == (1920,1080,'24/1')
assert int(video['nb_frames']) == data['total']
assert sound['tags']['language'] == text['tags']['language'] == 'swe'
assert text['codec_name'] == 'mov_text' and not text['disposition']['forced']
assert abs(float(sound['duration'])-data['total']/24) < .001

def extract(*args):
    return subprocess.check_output(['ffmpeg','-v','error','-i',film,*args,'-'])

subs = extract('-map','0:s:0','-f','srt').decode().strip()
assert subs == (here/'Toalettkon.srt').read_text().strip()
pcm = read(here/'mix.wav')
original = read(cut/'mix.wav')
# Unchanged sections still come from the original short mix.
for k,r,size in [(492,570,192),(777,926,data['total']-(926-data['sourceStart']))]:
    start=sample(r-data['sourceStart'])
    # At 44.1 kHz each frame lasts 1837.5 samples. Round both endpoints
    # on the source clock, just as dialogue() does when cutting the take.
    stop = sample(k+size)
    delta = pcm[start:start+stop-sample(k)].astype(int)-original[sample(k):stop]
    # The 111 ms reflection of the preceding quote extends into the
    # first 6 ms of the room tone before 'På eventet'.
    echo = max(0,len(read(here/'roster/07.wav'))+round(.111*rate)-sample(570-483)) if k==492 else 0
    assert np.all(np.abs(delta[:echo])<=1) and not delta[echo:].any()
decoded = np.frombuffer(extract('-map','0:a:0','-ar',str(rate),'-f','f32le'),'<f4')
for first,end in [(0,13)]+[(a,b) for a,b,_ in data['subs']]:
    s = slice(sample(first),sample(end))
    similarity = np.corrcoef(pcm[s],decoded[s])[0,1]
    assert similarity>.98, (first,similarity)
    print(first,end-1,'ljudkorrelation',round(similarity,5))
frames = np.frombuffer(extract('-vf','scale=320:180','-pix_fmt','gray','-f','rawvideo'),
                       np.uint8).reshape(data['total'],180,320)
assert frames.mean(axis=(1,2)).min()>40
assert np.all(np.abs(np.diff(frames.astype(float),axis=0)).sum(axis=(1,2))>0)
print(len(frames),'rutor med bild, svensk dialog och valbar text')
