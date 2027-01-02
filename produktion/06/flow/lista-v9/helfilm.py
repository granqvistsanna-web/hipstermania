"""Bygg hela klippning 9 med de två nya Flow-inskotten, med och utan text."""
import json, shutil, subprocess
from pathlib import Path
import prov
from export import enc

root = Path(__file__).resolve().parent
original = root.parents[1] / 'ljus-003'
out = root / 'Helfilm'
out.mkdir(exist_ok=True)
work = prov.work003

def ff(*args):
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)

def encode_insert(stem, start, stop, render, subtitle):
    clean = enc(work / (stem+'-c.mp4'))
    text = enc(work / (stem+'-t.mp4')) if subtitle else None
    for n in range(start,stop):
        frame = render(n)
        clean.stdin.write(frame.tobytes())
        if text:
            text.stdin.write(prov.sub(frame,n).tobytes())
    for encoder in (clean,text):
        if encoder:
            encoder.stdin.close()
            assert encoder.wait()==0

def end_shot(n):
    if 3190 <= n < 3230:
        return prov.hands(n-3190)
    return prov.render(n,polish=prov.polish)

def stream(path):
    data = subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries',
        'stream=nb_frames,r_frame_rate,width,height,duration','-of','json',str(path)])
    return json.loads(data)['streams'][0]

def join(tag, name):
    source = original / name
    parts=[]
    for i,(start,stop) in enumerate([(0,1182),(1274,3144),(3236,3324)]):
        part = work / f'base-{tag}-{i}.mp4'
        ff('-ss',f'{start/24:.9f}','-i',source,'-map','0:v','-c:v','copy','-frames:v',stop-start,part)
        assert int(stream(part)['nb_frames'])==stop-start
        parts.append(part)
        if i==0:
            parts.append(work / f'17-{tag}.mp4')
        elif i==1:
            parts.append(work / '51-c.mp4')
    manifest = work / f'parts-{tag}.txt'
    manifest.write_text(''.join(f"file '{p.name}'\n" for p in parts))
    # Samma bildklocka som review-v9/kod/export.py. Ljudet kopieras bit för bit.
    movie = work / name
    ff('-f','concat','-safe','0','-i',manifest,'-i',source,'-map','0:v','-map','1:a','-c','copy',
       '-bsf:v','setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288',
       '-video_track_timescale','12288','-movflags','+faststart',movie)
    assert stream(movie)==stream(source)
    ff('-xerror','-i',movie,'-f','null','-')
    shutil.copyfile(movie,out/name)
    print(name,stream(movie),flush=True)

if __name__=='__main__':
    print('17 · Ingrid',flush=True)
    encode_insert('17',1182,1274,lambda n: prov.pickup(n-1182,captions=False),True)
    print('51 · Två svar och omgivande axelbild',flush=True)
    encode_insert('51',3144,3236,end_shot,False)
    join('t','003-Lista.mp4')
    join('c','003-Lista-utan-text.mp4')
    shutil.copyfile(original/'003-Lista.srt',out/'003-Lista.srt')
