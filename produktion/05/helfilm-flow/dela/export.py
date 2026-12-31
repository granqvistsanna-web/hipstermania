"""Montera utan att förskjuta dialog, bild eller text. Avkoda leveransen i sin helhet."""
import argparse
import hashlib
import json
import shutil
import subprocess as sp
import wave
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import numpy as np
from klipp import cache, here, read, films, playlist, v5
from ljud import measure

dest=here.parents[2]
names={'Kort':'002-TikTok-Dela-kort','Balkongen':'002-TikTok-Dela'}
def ff(*args):
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-threads','3',
            '-filter_threads','2',*map(str,args)],check=True)
@lru_cache(maxsize=40)
def probe(path):
    out=sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',path])
    return json.loads(out)['streams']
def stamp(f):
    m,u=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{u//1000:02},{u%1000:03}'
def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as p:
        for b in iter(lambda:p.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def deliver(path,target):
    # Skriv en ny lokal fil först. Äldre klipp och byggkataloger lämnas orörda.
    tmp=target.with_name('.'+target.name+'.ny')
    shutil.copyfile(path,tmp)
    assert tmp.stat().st_size==path.stat().st_size and digest(path)==digest(tmp)
    tmp.replace(target)

def assemble(name):
    clips=[]
    frames=[]
    for k,n,a,b in playlist(name):
        data=read(f'data{k}.json')
        clip=cache/f'film{k}.mp4'
        s=probe(clip)[0]
        assert [r['frame'] for r in data]==list(range(a,b)),(k,'tider')
        assert len(data)==int(s['nb_frames']) and s['r_frame_rate']=='24/1',s
        assert s['width']==1080 and s['height']==1920 and s['codec_name']=='h264'
        for r in data:
            i=r['frame']
            source=i-40 if i<90 else v5['rows'][i][0] if i<4000 else 3784+i-4000
            rig={23:21,24:22,25:20,26:23,27:24}.get(n,n)
            assert r['source']==source and r['shot']==rig,(i,r['source'],source,rig,r['shot'])
            assert all(0<=idx<96 for idx in r['sources'].values())
            if r.get('take',[None])[0] in ('11','17','32','46'):
                j=i if i<4000 else i-26
                if i>=4000 and not 4026<=i<4090:continue
                _,_,_,who,mouth=v5['rows'][j]
                assert abs(r['mun'+who][0]-mouth[0])<.001,(i,who,r['mun'+who],mouth)
            if 'text' in r:
                pt,x0,y0,x1,y1,lines=r['text']
                assert 1<=len(lines)<=2 and pt>=54,(i,r['text'])
                assert 72<=x0<x1<=931 and 204<=y0<y1<=409,(i,r['text'])
                A,B,text=r['cue']
                assert A<=i<B and ' '.join(lines)==text,(i,lines,text)
            else:assert 'cue' not in r,i
        clips.append(f"file '{clip.name}'\nduration {len(data)/24:.9f}\n")
        frames+=data
    assert name!='Kort' or len(frames)<1440
    assert len(frames)==len(set(f['frame'] for f in frames))
    # Ett kamerasnitt får byta uppställning. Inom samma bild ska däremot
    # munankaret på samma docka aldrig hoppa mellan två rutor.
    for r,s in zip(frames,frames[1:]):
        if s['frame']!=r['frame']+1 or r['shot']!=s['shot']:continue
        if max(abs(x-y) for x,y in zip(r['view'][:3],s['view'][:3]))>=28:continue
        for who in 'EI':
            a,b=r.get(who),s.get(who)
            if not isinstance(a,list) or not isinstance(b,list) or a[-2]!=b[-2]:continue
            assert np.hypot(a[0]-b[0],a[1]-b[1])<10,(s['frame'],who,a,b)
    sources={key for r in frames for key in r['sources']}
    F={r['frame']:r for r in frames}
    if name=='Balkongen':
        assert len(sources)==16,sources
        assert max(r.get('tally',0) for r in frames)==9
        assert all('phone' in F[j] for j in range(1847,1926))
    for j in (281,303,321):assert F[j]['count']==2
    for j in (4000,4018,4025):assert F[j]['count']==1
    assert [F[j]['sms'] for j in (3384,3399,3455)]==[0,1,2]
    assert all('kitchen' in F[j] for j in [3506,3862])
    # Emma hejdar sig i totalen. Överlämningen sker en gång i F11.
    assert max(F[i]['ansats'][0] for i in range(3755,3824))==20
    assert F[3783]['ansats'][0]>F[3803]['ansats'][0]<F[3823]['ansats'][0]
    assert all(F[i]['give']<=F[i+1]['give'] for i in range(3880,3926))
    # Hand och löpare ska följa varandra under själva draget.
    for i in range(3854,3866):
        x,y,u,v,*_=F[i]['jacka']
        assert (x,y)==(u,v)
    assert F[3854]['jacka'][1]-F[3865]['jacka'][1]>60
    assert F[3938]['spricka']<.01 and F[3953]['spricka']>.9 and F[3999]['spricka']<.12
    assert F[4026]['head3'][1]>190 and F[4095]['head3'][1]<170
    assert F[4094]['humorI'][1]>6 and F[4094]['humorE'][1]>5
    with wave.open(str(cache/f'{name}.wav')) as wav:
        assert wav.getframerate()==48000 and wav.getnchannels()==2
        assert len(frames)*2000==wav.getnframes()
    cues=[]
    for ix,r in enumerate(frames):
        if 'cue' not in r:continue
        if cues and cues[-1][3]==r['cue'] and cues[-1][1]==ix:
            cues[-1][1]=ix+1
        else:cues.append([ix,ix+1,r['text'][-1],r['cue']])
    for a,b,_,label in cues:
        assert b-a>=12 and b-a==label[1]-label[0],(label,a,b)
    seq=cache/(name+'.ffconcat')
    seq.write_text('ffconcat version 1.0\n'+''.join(clips))
    (cache/(name+'.srt')).write_text(''.join(
        f'{j}\n{stamp(a)} --> {stamp(b)}\n'+'\n'.join(lines)+'\n\n'
        for j,(a,b,lines,_) in enumerate(cues,1)))
    (cache/(name+'.json')).write_text(json.dumps(frames,ensure_ascii=False))
    print(name,len(frames),'rutor',len(sources),'källor',len(cues),'textblock',flush=True)
    return seq,len(frames)

def test(path,n):
    v,a=probe(path)
    assert (v['width'],v['height'],v['pix_fmt'])==(1080,1920,'yuv420p')
    assert v['codec_name']=='h264' and v['r_frame_rate']==v['avg_frame_rate']=='24/1'
    assert v['color_range']=='tv' and all(v.get(key)=='bt709'
        for key in ('color_space','color_transfer','color_primaries')),v
    assert int(v['nb_frames'])==n and abs(float(v['duration'])-n/24)<.00001
    assert a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2
    assert abs(float(a['duration'])-n/24)<.001 and abs(float(a['start_time']))<.0001,a
    assert Fraction(a['time_base'])*int(a['duration_ts'])==Fraction(n,24),a
    timing=sp.check_output(['ffprobe','-v','error','-select_streams','v:0',
      '-show_packets','-show_entries','packet=pts','-of','csv=p=0',path]).splitlines()
    pts=sorted(int(p.split(b',')[0]) for p in timing if p)
    step=1/Fraction(v['time_base'])/24
    assert len(pts)==n and all(p==i*step for i,p in enumerate(pts))
    with path.open('rb') as f:
        start=f.read(1048576)
        assert 0<start.find(b'moov')<start.find(b'mdat')
        assert b'colrnclx\x00\x01\x00\x01\x00\x01\x00' in start
    # Avkoda även ljudet och kontrollera att text, blickar och pauser inte
    # har blivit svarta eller stillastående vid hopfogningen.
    progress=path.with_suffix('.log')
    ff('-xerror','-i',path,'-map','0:v:0','-vf','scale=144:256:flags=area,format=gray',
        '-threads','1','-c:v','rawvideo','-f','rawvideo',path.with_suffix('.gray'),
        '-map','0:a:0','-progress',progress,'-f','null','-')
    gray=np.memmap(path.with_suffix('.gray'),dtype=np.uint8,mode='r').reshape(-1,256,144)
    assert len(gray)==n and 'progress=end' in progress.read_text()
    mean=gray.mean((1,2))
    assert mean.min()>15 and mean.max()<218,(mean.argmin(),mean.argmax(),mean.min(),mean.max())
    motion=np.concatenate([np.mean(np.abs(gray[i+1:i+161].astype(np.int16)-gray[i:min(n-1,i+160)]),
                    axis=(1,2)) for i in range(0,n-1,160)])
    longest=quiet=0
    for d in motion:
        quiet=quiet+1 if d<.028 else 0
        longest=max(quiet,longest)
    assert longest<14,longest
    loud=measure(path)
    assert -18<=loud['i']<=-14 and loud['tp']<=-1,loud
    qa={'rutor':n,'langd':n/24,'storlek':path.stat().st_size,'ljud':loud,
        'stilla':longest,'svagaste':np.argsort(motion)[:12].tolist(),
        'ljus':[round(float(mean.min()),1),round(float(mean.max()),1)],
        'rorelse':[round(float(d),3) for d in motion]}
    path.with_suffix('.qa.json').write_text(json.dumps(qa))
    print(path.name,v['duration'],a['duration'],v['bit_rate'],'bit/s',
      round(path.stat().st_size/1e6,1),'MB','stilla',longest,loud,flush=True)
    del gray
    path.with_suffix('.gray').unlink()

def build(name,write=False,compress=False):
    seq,n=assemble(name)
    out=cache/(names[name]+'.mp4')
    # Riggen har redan omvandlat JPEG till YUV i BT.709. Låt inte bildens
    # inbäddade ICC-profil ta över färguppgifterna i MP4-behållaren.
    codec=['-c:v','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0']
    if compress:
        codec=['-vf','sidedata=mode=delete:type=ICC_PROFILE,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709',
            '-c:v','libx264','-preset','medium','-threads',3,'-crf',18,
            '-profile:v','high','-level','4.1','-maxrate','13500k','-bufsize','27000k',
            '-pix_fmt','yuv420p','-g',48]
    title='Hipstermania 002 · Balkongen'+(' · Kortfilm' if name=='Kort' else '')
    ff('-f','concat','-safe',1,'-i',seq,'-i',cache/f'{name}.wav',
       '-map','0:v','-map','1:a',*codec,'-c:a','aac','-b:a','224k',
       '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',
       '-movie_timescale',48000,'-movflags','+faststart+write_colr','-progress',cache/(name+'.encode.log'),
       '-metadata','title='+title,'-metadata:s:a:0','language=swe',out)
    test(out,n)
    if write:
        deliver(out,dest/out.name)
        deliver(cache/f'{name}.srt',dest/out.with_suffix('.srt').name)
if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--leverera',action='store_true')
    args.add_argument('--komprimera',action='store_true')
    args.add_argument('namn',nargs='*')
    opts=args.parse_args()
    for name in opts.namn or reversed(films):
        build(name,opts.leverera,opts.komprimera)
