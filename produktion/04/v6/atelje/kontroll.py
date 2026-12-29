"""Decode the entire export, check continuity, and compare the muxed tracks."""
from pathlib import Path
import json
import subprocess as sp
import numpy as np

base = Path(__file__).resolve().parent
movie = base/'Toalettkon-Atelje-16x9.mp4'
ref = base.parent/'granskning'/'Toalettkon-v6.mp4'
tmp = base.parents[3]/'renders'/'atelje'
total = 5285

def probe(file, *args):
    return sp.check_output(['ffprobe','-v','error',*args,file])

def payload(file, track):
    return sp.check_output(['ffmpeg','-v','error','-i',file,'-map','0:'+track,
        *(['-f','srt'] if track=='s' else ['-c','copy','-f','hash']),'-'])

def scan(file):
    streams = json.loads(probe(file,'-show_streams','-of','json'))['streams']
    video,audio,sub = streams
    assert (video['width'],video['height'],video['avg_frame_rate'],int(video['nb_frames'])) == (1920,1080,'24/1',total)
    assert abs(float(video['duration'])-float(audio['duration'])) < .001
    assert audio['tags']['language']==sub['tags']['language']=='swe'
    pts = probe(file,'-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0')
    stamps = sorted(map(float,pts.split()))
    assert len(stamps)==total and all(abs(t-i/24)<.00001 for i,t in enumerate(stamps))
    track = payload(file,'a')
    assert track == payload(ref,'a')
    srt = payload(file,'s')
    assert srt == payload(ref,'s') and srt.count(b' --> ')==80
    print('Bildfrekvens, ljud och text OK',flush=True)
    proc = sp.Popen(['ffmpeg','-v','error','-xerror','-threads','3','-i',file,
      '-map','0:v:0','-filter_threads','2','-vf','scale=192:108:flags=area,format=gray','-f','rawvideo','-'], stdout=sp.PIPE)
    previous = None
    diff,contrast = [],[]
    for i in range(total):
        buf = proc.stdout.read(192*108)
        assert len(buf)==192*108,i
        pic = np.frombuffer(buf,np.uint8).astype(np.float32)
        contrast.append(round(float(pic.std()),3))
        diff.append(round(float(np.abs(pic-previous).mean()),3) if i else 0)
        previous = pic
    assert not proc.stdout.read(1) and proc.wait()==0
    assert min(contrast[:5271])>10 and contrast[-1]<3
    tests = [(96,137),(541,561),(575,610),(1554,1601),(1720,1780),
             (2445,2461),(2606,2625),(3657,3690),(3787,3810),(3952,4022),(4234,4265)]
    for a,b in tests:
        assert np.mean(diff[a+1:b])>.08, (a,b)
    # Adjacent large differences can indicate a stray intermediate drawing.
    suspects = [i for i in range(1,total-1) if min(diff[i],diff[i+1])>13]
    (tmp/'skillnader.csv').write_text('ruta,skillnad,kontrast\n'+''.join(
        f'{i},{diff[i]},{contrast[i]}\n' for i in range(total)))
    return {'fil':file.name,'antal_rutor':len(diff),'bilder_per_sekund':24,'format':'1920 × 1080',
        'sekunder':float(video['duration']),'ljud_som_kallan':track.decode().strip(),
        'identiska_texter':80,'lagsta_kontrast_fore_toning':min(contrast[:5271]),
        'rorelsekontroll':tests,'stora_andringar_i_foljd':suspects}
if __name__=='__main__':
    report=json.dumps(scan(movie), ensure_ascii=False,indent=2)
    (base/'kontroll.json').write_text(report+'\n')
    print(report)
