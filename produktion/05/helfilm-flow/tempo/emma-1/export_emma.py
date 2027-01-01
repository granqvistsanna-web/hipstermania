"""Sammanfoga bildpaketen utan ny bildkomprimering och läs SRT direkt från varje ruta."""
import json, sys, subprocess as sp
from pathlib import Path
from itertools import groupby

def stamp(i):
    sec, ms = divmod(round(i*1000/24),1000)
    return f'00:{sec//60:02}:{sec%60:02},{ms:03}'

def export(d):
    t = json.loads((d/'tempo.json').read_text())
    johan = json.loads((d/'mun.json').read_text())['J']
    lines = []
    for k,_,a,b in t['parts']:
        data = json.loads((d/f'data{k}.json').read_text())
        assert len(data)==b-a,(k,a,b,len(data))
        for tick,r in enumerate(data,a):
            assert r['tick']==tick and r['frame']==t['order'][tick]
            if k==23:
                assert r['J'][:5]==johan[r['source']],tick
            lip = t['emma1'].get(str(r['frame']))
            if lip and 'munE' in r:
                assert abs(r['munE'][0]-lip[0])<.001,tick
            lines.append('\n'.join(r['text'][-1]) if 'text' in r else '')
    subs, start = [], 0
    for s, frames in groupby(lines):
        end = start+len(list(frames))
        if s:
            subs.append(f'{len(subs)+1}\n{stamp(start)} --> {stamp(end)}\n{s}\n')
        start = end
    assert start==3405
    name = '002-TikTok-Tempo-v8-polerad-sms-2012-Emma-1-Kalle'
    (d/f'{name}.srt').write_text('\n'.join(subs))
    out = d/f'{name}.mp4'
    def ff(*args):
        sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y',*args],check=True)
    ff('-f','concat','-safe','1','-i',d/'Tempo.ffconcat','-i',d/'Tempo.wav',
       '-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k',
       '-movflags','+faststart',out)
    ff('-i',out,'-f','null','-')
    info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',out]))
    video,audio=info['streams']
    assert int(video['nb_frames'])==start and video['avg_frame_rate']=='24/1'
    assert audio['duration_ts']==start*2000
    print(out,len(subs),'texter',start,'rutor',flush=True)
    for ext in ('mp4','srt'):
        import shutil
        shutil.copy2(d/f'{name}.{ext}',Path(__file__).resolve().parents[4]/f'{name}.{ext}')

if __name__=='__main__':
    export(Path(sys.argv[1]))
