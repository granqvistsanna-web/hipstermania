"""Combine Pustervik, 4A and the revised continuation without a second toast."""
import json
from pathlib import Path
import subprocess
import tempfile
import wave
import numpy as np
from klipp import here, read, sample, stamp, rate

opening = here.parent/'4a'
scene = json.loads((opening/'tider.json').read_text())
part = json.loads((here/'tider.json').read_text())
lead = scene['total']-12
offset = 96+lead
name = 'Pustervik-'+part['exportName']
subtitles = [[a+96,b+96,t] for a,b,t in scene['subs']]
subtitles.extend([a+offset,b+offset,t] for a,b,t in part['subs'])
subs = '\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n'
                 for i,(a,b,text) in enumerate(subtitles,1))
pcm = np.concatenate([read(opening/'mix-pustervik.wav')[:sample(offset)],read(here/'mix.wav')])
length=sample(offset+part['total'])
assert abs(length-len(pcm))<=1
pcm=np.pad(pcm[:length],(0,max(0,length-len(pcm))),mode='edge')
with tempfile.TemporaryDirectory(dir=here) as work:
    folder=Path(work)
    data=dict(part,lead=lead,total=lead+part['total'],exportName=name,voices=scene['voices'])
    (folder/'tider.json').write_text(json.dumps(data))
    (folder/'Pustervik.srt').write_text(subs)
    with wave.open(str(folder/'mix-pustervik.wav'),'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(pcm.tobytes())
    subprocess.run(['node',here.parents[2]/'scenes/film/render.cjs','--4b','--helhet',folder],check=True)
    full=folder/name
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',full]))
    v,a,s=info['streams']
    assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==(1920,1080,'24/1',offset+part['total'])
    assert abs(float(a['duration'])-len(pcm)/rate)<.001
    def extract(*args):
        return subprocess.check_output(['ffmpeg','-v','error','-i',full,*args,'-'])
    assert extract('-map','0:s:0','-f','srt').decode().strip()==subs.strip()
    sound=np.frombuffer(extract('-map','0:a:0','-f','f32le'),'<f4')
    for start,stop in [(0,96),(offset-8,offset+18)]+[(a,b) for a,b,_ in subtitles]:
        section=slice(sample(start),sample(stop))
        assert np.corrcoef(sound[section],pcm[section])[0,1]>.98
    # IDR at the first shared frame. Keep the very same encoded images.
    dest=folder/part['exportName']
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{offset/24:.6f}','-i',full,
        '-i',here/'mix.wav','-i',here/'Toalettkon.srt','-map','0:v','-map','1:a','-map','2:s',
        '-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe',
        '-metadata:s:a:0','language=swe','-disposition:s:0','0','-movie_timescale','88200','-movflags','+faststart',dest],check=True)
    full.replace(here/name)
    dest.replace(here/dest.name)
    print(name,offset+part['total'],'rutor')
