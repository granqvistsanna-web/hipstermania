"""Bygg text av de visade raderna och kontrollera den sammanfogade filmen."""
import json, shutil, subprocess as sp, sys
from itertools import groupby
from math import hypot
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'emma-1'))
from export_emma import stamp

d=Path(sys.argv[1]).resolve()
prod=Path(__file__).resolve().parents[4]
name='002-TikTok-Tempo-v14-polerad'
t=json.loads((d/'tempo.json').read_text())
rows=[]
for k,_,a,b in t['parts']:
    r=json.loads((d/f'data{k}.json').read_text())
    assert [f['tick'] for f in r]==list(range(a,b)),k
    assert [f['frame'] for f in r]==t['order'][a:b],k
    if k==62:
        hall=r[:68]
        assert [f['sources']['F12'] for f in hall]==list(range(3,71))
        blad=[f['hallDorr'] for f in hall]
        assert blad[0][:2]==[0,0] and blad[2][1]==1 and blad[9][1]==0
        assert all(blad[i][2]<blad[i+1][2] for i in range(5,18))
        assert 90<blad[26][0]<max(v[0] for v in blad)<93
        assert all(f['hallDorr']==blad[26] for f in hall[26:])
    if k==10:
        assert all('F02' not in f['sources'] and 'phone' in f for f in r)
    if k==12:
        assert [f.get('pixels') for f in r if 'arm' in f]==[34]*21
    if k==17:
        turn=[f['sources']['F07'] for f in r[:66]]
        assert turn[0]==14 and turn[20:61]==[74]*41 and turn[-1]==79
        assert all(0<b-a<=4 for a,b in zip(turn[:20],turn[1:21]))
        assert all(f['head3'][0]==f['sources']['F07'] for f in r[:66])
        assert r[20]['head3'][-1]==1 and r[20]['munI'][-1]==0
        assert [f['chilla'] for f in r if 'chilla' in f]==t['svar']['kalle']
    if k==221:
        assert rows[-1]['knack'][0]==18
        assert [f['oppning'] for f in r]==list(range(20))
        assert r[0]['dorr'][0]==0 and r[-1]['dorr'][0]==173
        assert all(f['J'][0]==0 for f in r if 'J' in f)
        assert all(f['dorr'][3]==f['dorr'][4] and 'knack' not in f for f in r)
        assert all('text' not in f for f in r[:3])
        assert all(f['text'][-1]==['Du,'] for f in r[3:])
    if k==22:
        assert rows[-1]['oppning']==19 and r[0]['cue'][2]=='han kan väl komma ut'
        assert all('munE' in f and 'F10' in f['sources'] for f in r)
    if k==26:
        assert rows[-1]['cue'][2]=='och ta den själv?' and all('give' in f for f in r)
        # Mät i Johans handflata även när han drar handen mot sig.
        grepp=[f['grepp'] for f in r]
        assert [g[0] for g in grepp]==list(range(41))
        for n,x,y,tx,ty,hx,hy,vinkel,_ in grepp:
            assert abs(hypot(tx-x,ty-y)-286)<1e-6
            if n<=18: assert (hx,hy)==(x,y)
            if n>=21: assert (x,y,tx,ty,vinkel)==(288,316,574,316,0)
            if n>=28: assert hx+38<x
        assert grepp[24][-1]==0 and grepp[33][-1]==1
        assert all(a[-1]<b[-1] for a,b in zip(grepp[24:33],grepp[25:34]))
    if k==23:
        assert 'give' in rows[-1] and all(f['dorr'][0]==173 for f in r)
        assert all(f['ansats']==[0,0] for f in r)
    rows.extend(r)
assert len(rows)==3412
# Använd filmens faktiska bildordning efter pausklippen.
assert all(f.get('ask')==[2,1,1] for f in rows[196:198])
assert rows[198]['view'][-1]=='I' and 'ask' not in rows[198]
assert [f['munE'][-1] for f in rows[733:735]]==[1,1]
for start,end in [(734,737),(1075,1076),(1352,1354),(1745,1746),(2454,2502)]:
    assert all(f['view']==rows[start]['view'] for f in rows[start+1:end+1]),start
assert rows[2732]['source']==3132 and rows[2732]['frame']==3355
assert not any('tally' in f for f in rows)
assert [f['munI'][0] for f in rows[80:104]]==[m[0] for m in t['svar']['ingrid']]
assert all(f['textfarg']=='#fff7e7' for f in rows if 'text' in f)
lines=['\n'.join(f['text'][-1]) if 'text' in f else '' for f in rows]
start,subs=0,[]
for s,group in groupby(lines):
    end=start+len(list(group))
    if s: subs.append(f'{len(subs)+1}\n{stamp(start)} --> {stamp(end)}\n{s}\n')
    start=end
assert lines.index('Varsågod.')<lines.index('Nä, han skulle bara')<lines.index('hämta sin\npedal och dra.')
assert lines.count('Okej, chilla.')==29 and lines.count('Absolut.')==24
srt=d/(name+'.srt')
srt.write_text('\n'.join(subs))
mp4=d/(name+'.mp4')
def ff(*args): sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y',*args],check=True)
if '--kontroll' not in sys.argv:
    ff('-f','concat','-safe','1','-i',d/'Tempo.ffconcat','-i',d/'Tempo.wav','-map','0:v:0','-map','1:a:0',
       '-c:v','copy','-c:a','aac','-b:a','224k',
       '-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
       '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',
       '-metadata:s:a:0','language=swe','-movie_timescale','48000','-movflags','+faststart+write_colr',mp4)
    ff('-i',mp4,'-f','null','-')
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',mp4]))['streams']
assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==(1080,1920,'24/1',len(rows))
assert all(v[key]=='bt709' for key in ('color_space','color_primaries','color_transfer'))
assert int(a['sample_rate'])==48000 and a['duration_ts']==len(rows)*2000 and a['channels']==2
print(len(subs),'texter',len(rows),'rutor',v['duration'],a['duration'])
for file in [mp4,srt]:
    shutil.copy2(file,prod/file.name)
# Klipplistan gäller Tempo 14. Behåll källfilen för nya klipp och ljussätt leveransen en gång.
if '--kontroll' not in sys.argv:
    sys.path.insert(0,str(prod/'ljus'))
    from skugga import render
    print(render(2, split=False))
