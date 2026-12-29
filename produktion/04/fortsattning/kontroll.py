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
for k,r,size in [(492,570,192),(777,906,132),(991,1224,96)]:
    start=sample(r-data['sourceStart'])
    # Compare unmodified passages on the source clock.
    stop = sample(k+size)
    delta = pcm[start:start+stop-sample(k)].astype(int)-original[sample(k):stop]
    # Early reflections can extend a few milliseconds past a cut.
    echo = max(0,len(read(here/'roster/07.wav'))+round(.111*rate)-sample(570-483)) if k==492 else 0
    if k==991:echo=max(0,len(read(here/'roster/likes.wav'))-sample(16)+round(.111*rate)-sample(186))
    assert np.all(np.abs(delta[:echo])<=1) and not delta[echo:].any()
# The new join removes 72 frames. Check the original breath and the
# sneeze after the 111 ms tail of each newly directed line.
shift=sample(991)-sample(1224-data['sourceStart'])+sample(1305)-sample(1233)
for first,last in [(1390,1414),(1633,1905)]:
    lo,hi=[sample(k+161-data['sourceStart']) for k in (first,last)]
    hi=min(hi,len(pcm)-1)
    assert np.array_equal(pcm[lo:hi],original[lo+shift:hi+shift])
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
