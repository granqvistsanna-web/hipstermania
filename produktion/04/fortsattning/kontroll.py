"""Read back the delivered cut, including subtitles and audio at the seam."""
from pathlib import Path
import json
import subprocess
import wave
import numpy as np
from klipp import here, cut, read, sample, rate

data = json.loads((here/'tider.json').read_text())
film = here/data['exportName']
streams = json.loads(subprocess.check_output([
    'ffprobe','-v','error','-show_streams','-of','json',film]))['streams']
video, sound, text = streams
assert (video['width'],video['height'],video['r_frame_rate']) == (1920,1080,'24/1')
assert int(video['nb_frames']) == data['total']
assert float(video['start_time']) == float(sound['start_time']) == 0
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
for first,last in [(1404,1414),(1633,1796),(1897,1905),(2066,2088),(2257,2306),(2386,2426),
                   (2482,2565),(2607,2666),(2666,2718)]:
    lo,hi=[sample(k+161-data['sourceStart']) for k in (first,last)]
    hi=min(hi,len(pcm)-1)
    assert np.array_equal(pcm[lo:hi],original[lo+shift:hi+shift])
# Compare frame energy rather than phase because the later lines are
# inflected in Praat. These starts use the final dialogue clock R.
def envelope(x):
    return [np.linalg.norm(part.astype(float)) for part in np.array_split(x,round(len(x)*24/rate))]
for key,r in [('05',380),('07',483),('event',570),('likes',1038),('14',1324),
              ('18',1477),('19',1575),('21',1772),('23',1957),('24',2066),('26',2249),('27',2343),
              ('29',2468),('31',2588),('33',2726)]:
    take=read(here/'roster'/f'emma2-{key}.wav')
    start=sample(r-data['sourceStart'])
    similarity=np.corrcoef(envelope(take),envelope(pcm[start:start+len(take)]))[0,1]
    assert similarity>.98, (key,similarity)
# Check the room sound, the take and every reflection on the same
# sample clock. An extra copy of Emma 1 would survive an envelope test.
dry=read(here/'roster/emma2-24.wav').astype(float)
dry*=min(.84*32768/max(abs(dry)),.105*32768/np.sqrt(np.mean(dry*dry)))
# K1905 is frame 1950 in the uncut v4 recording, during the
# third pass through the corridor loop, outside its crossfades.
start=sample(2066-data['sourceStart'])
room=pcm[start:sample(1859)].astype(float)
for delay,gain in [(0,1),(.031,.055),(.055,.032),(.077,.021),(.111,.012)]:
    at=round(rate*delay)
    room[at:at+len(dry)]-=dry*gain

with wave.open(str(here.parents[2]/'scenes/film/korridor.wav')) as w:
    hall=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).mean(axis=1)
    hall=np.interp(np.arange(0,len(hall),w.getframerate()/rate),np.arange(len(hall)),hall)
hall*=32768*.012/np.sqrt(np.mean(hall**2))
offset=sample(1950)-2*(len(hall)-2*rate)
assert np.std(room-hall[offset:offset+len(room)])<3, 'Dubbel röst eller ändrad rumston'
# Ingrid keeps the full recorded pause. Time the subtitle to the n.
assert [2409-207,2426-207,'Nej.'] in data['subs']
# Subtract each replacement and its four reflections. The two quieter
# lines have a known 57% background. Nordstan spans the corridor loop
# and a breath, so check the residual level instead of a fixed waveform.
from frasering import direct
for n,k,length,level in [(26,2088,73,.093),(27,2182,63,.078),
                         (29,2307,70,.099),(31,2427,52,.092),(33,2565,38,.083)]:
    line=direct(n,read(here/'roster'/f'emma2-{n}.wav').astype(float))
    line*=min(.84*32768/max(abs(line)),level*32768/np.sqrt(np.mean(line**2)))
    start=sample(k+45)+sample(1068)-sample(1113)-shift
    room=pcm[start:start+sample(length+3)].astype(float)
    for delay,gain in [(0,1),(.031,.055),(.055,.032),(.077,.021),(.111,.012)]:
        at=round(rate*delay)
        room[at:at+len(line)]-=line*gain
    if n in (26,27):
        offset=sample(k+45)-2*(len(hall)-2*rate)
        s=slice(sample(4),sample(length))
        assert np.std((room-hall[offset:offset+len(room)]*.57)[s])<3, ('Dubbel röst',n)
    else:
        assert np.std(room)<650, ('Rest av tidigare röst',n)
# Check the actual gag against the original room sound during the mime.
start=sample(1384+161-data['sourceStart'])
effect=read(here/'roster/krak.wav')
delta=pcm[start:start+len(effect)].astype(float)-original[start+shift:start+shift+len(effect)]
assert np.corrcoef(delta,effect)[0,1]>.99
assert 1388<=1384+np.argmax(abs(delta))*24/rate<=1395
decoded = np.frombuffer(extract('-map','0:a:0','-ar',str(rate),'-f','f32le'),'<f4')
effects = []
if data['total'] >= 2511:
    # Preserve the short mix all the way to its splice at K2718.
    first, end = 2666-207, 2718-207
    assert not any(a < end and b > first for a,b,_ in data['subs'])
    peaks = [np.std(pcm[sample(i):sample(i+1)]) for i in range(first,end)]
    assert np.argmax(peaks)==0 and peaks[0]>2000
    assert all(peaks[i]>max(peaks[i-1],peaks[i+1]) for i in (8,17))
    effects.append((first,end))
if data['total'] >= 2600:
    # Entire v5 excerpt including the hesitation and room after the
    # last syllable. No previous take, Ingrid or knock may be mixed in.
    audio=read(here.parent/'v5/mix.wav')
    stop=sample(2446)
    section=pcm[sample(2511)+400:sample(2600)]
    assert np.array_equal(section,audio[stop-len(section):stop])
    assert [2526,2584,'Har det varit låst där hela tiden?'] in data['subs']
    effects.append((2511,2600))
for first,end in [(0,13),(1177,1193)]+effects+[(a,b) for a,b,_ in data['subs']]:
    s = slice(sample(first),sample(end))
    similarity = np.corrcoef(pcm[s],decoded[s])[0,1]
    assert similarity>.98, (first,similarity)
    print(first,end-1,'ljudkorrelation',round(similarity,5))
frames = np.frombuffer(extract('-vf','scale=320:180','-pix_fmt','gray','-f','rawvideo'),
                       np.uint8).reshape(data['total'],180,320)
assert frames.mean(axis=(1,2)).min()>40
assert np.all(np.abs(np.diff(frames.astype(float),axis=0)).sum(axis=(1,2))>0)
print(len(frames),'rutor med bild, svensk dialog och valbar text')
