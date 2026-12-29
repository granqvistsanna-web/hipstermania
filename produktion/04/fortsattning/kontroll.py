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
# Retain the old room tone and Ingrid's unchanged lines around the pickups.
for k,r,size in [(777,906,132),(991,1224,96)]:
    start=sample(r-data['sourceStart'])
    size=sample(k+size)-sample(k)
    assert np.array_equal(pcm[start:start+size],original[sample(k):sample(k)+size])
shift=sample(991)-sample(1224-data['sourceStart'])+sample(1305)-sample(1233)
for first,last in [(1404,1414),(1633,1796),(1897,1905)]:
    lo,hi=[sample(k+161-data['sourceStart']) for k in (first,last)]
    hi=min(hi,len(pcm)-1)
    assert np.array_equal(pcm[lo:hi],original[lo+shift:hi+shift])
# Compare frame energy rather than phase because the later lines are
# inflected in Praat. These starts use the final dialogue clock R.
def envelope(x):
    return [np.linalg.norm(part.astype(float)) for part in np.array_split(x,round(len(x)*24/rate))]
for key,r in [('05',380),('07',483),('event',570),('likes',1038),('14',1324),
              ('18',1477),('19',1575),('21',1772),('23',1957)]:
    take=read(here/'roster'/f'emma2-{key}.wav')
    start=sample(r-data['sourceStart'])
    similarity=np.corrcoef(envelope(take),envelope(pcm[start:start+len(take)]))[0,1]
    assert similarity>.98, (key,similarity)
# Check the actual gag against the original room sound during the mime.
start=sample(1384+161-data['sourceStart'])
effect=read(here/'roster/krak.wav')
delta=pcm[start:start+len(effect)].astype(float)-original[start+shift:start+shift+len(effect)]
assert np.corrcoef(delta,effect)[0,1]>.99
assert 1388<=1384+np.argmax(abs(delta))*24/rate<=1395
decoded = np.frombuffer(extract('-map','0:a:0','-ar',str(rate),'-f','f32le'),'<f4')
for first,end in [(0,13),(1177,1193)]+[(a,b) for a,b,_ in data['subs']]:
    s = slice(sample(first),sample(end))
    similarity = np.corrcoef(pcm[s],decoded[s])[0,1]
    assert similarity>.98, (first,similarity)
    print(first,end-1,'ljudkorrelation',round(similarity,5))
frames = np.frombuffer(extract('-vf','scale=320:180','-pix_fmt','gray','-f','rawvideo'),
                       np.uint8).reshape(data['total'],180,320)
assert frames.mean(axis=(1,2)).min()>40
assert np.all(np.abs(np.diff(frames.astype(float),axis=0)).sum(axis=(1,2))>0)
print(len(frames),'rutor med bild, svensk dialog och valbar text')
