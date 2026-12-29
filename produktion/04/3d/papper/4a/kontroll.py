"""Kontrollera filmerna mot 4A-mixarna, även om bildkällan har bytts."""
import json,subprocess,wave
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
src=D.parents[2]/'4a'
check=subprocess.check_output
for more in (False,True):
    offset=96*more
    name=D/('Burkarna-Papper-Pustervik.mp4' if more else 'Burkarna-Papper.mp4')
    info=json.loads(check(['ffprobe','-v','error','-show_streams','-of','json',name]))['streams']
    video,audio,subs=info
    assert (video['width'],video['height'],video['r_frame_rate'],int(video['nb_frames']))==(1920,1080,'24/1',offset+514)
    assert abs(float(audio['duration'])-(514+offset)/24)<.001
    assert subs['tags']['language']==audio['tags']['language']=='swe'
    command=['ffmpeg','-v','error','-i',name]
    captions=check(command+['-map','0:s','-f','srt','-'],text=True)
    assert captions.strip()==(src/('Pustervik.srt' if more else 'Toalettkon.srt')).read_text().strip()
    with wave.open(str(src/('mix-pustervik.wav' if more else 'mix.wav'))) as wav:
        rate=wav.getframerate()
        ref=np.frombuffer(wav.readframes(wav.getnframes()),'<i2')
    track=np.frombuffer(check(command+['-map','0:a','-ac','1','-ar',str(rate),'-f','s16le','-']),'<i2')
    assert np.corrcoef(track[:len(ref)],ref)[0,1]>.985
    for f in [420,433,479]:
        i=round((f+offset)*rate/24)
        j=round((f+offset+1)*rate/24)
        corr=np.corrcoef(track[i:j],ref[i:j])[0,1]
        print(name.name,f+offset, round(corr,4))
        assert corr>.94
