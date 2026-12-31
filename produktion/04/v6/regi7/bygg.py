"""Bygg regiversionen med slutkontrollens klocka fram till sista klippet."""
from pathlib import Path
import json, sys, re, subprocess as sp, wave
import numpy as np
here=Path(__file__).resolve().parent
src=here.parent/'slutkontroll'
root=here.parents[3]
work=root/'renders/regi7'
work.mkdir(exist_ok=True,parents=True)
sys.path.insert(0,str(here.parent))
from helvetica import styled
plan=json.loads((here/'plan.json').read_text())
a,b=plan['cut']
n=5285-(b-a)
hz=44100
sample=lambda f:round(f*hz/24)
def read(file):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',file,'-ac','1','-ar',str(hz),'-f','f32le','-']),'<f4').astype(float)
def mix():
    # Utgå från originalmixen före AAC-kodning. Återskapa övergångarna runt 4C.
    raw=read(here.parent.parent/'v5/mix.wav')
    base=read(src/'Toalettkon-v6.mp4')[:sample(5285)]
    door=root/'renders/dorren/mix.wav'
    if door.exists():
        mid=read(door)
        head,tail=sample(3614),sample(4178)
        f=sample(170)
        mid[:f]=raw[head:head+f]
        fade=np.linspace(0,1,2000)
        mid[f:f+2000]=raw[head+f:head+f+2000]*(1-fade)+mid[f:f+2000]*fade
        mid[-sample(6):]+=raw[tail:tail+sample(6)]*np.linspace(0,1,sample(6))
        orig=np.r_[raw[:head],mid,raw[tail:]]
        if abs(len(orig)-len(base))<=1 and np.std(base-orig[:len(base)])<.009:
            print('Använder verifierade WAV-källor',flush=True)
            base=orig[:len(base)]
    # Sänk bara sorlet mellan Emmas två försök. Korridoren loopar var 34:e sekund.
    hall=read(root/'scenes/film/korridor.wav')
    hall*=.011/np.sqrt(np.mean(hall**2))
    x,y=sample(2775),sample(2905)
    room=hall[x%(len(hall)-hz):x%(len(hall)-hz)+y-x]
    fade=np.interp(np.arange(x,y),[sample(k) for k in (2775,2801,2830,2871,2905)],[0,.32,.43,.22,0])
    base[x:y]-=room*fade
    # Klipp inne i rumstonen med en kort mjuk överlappning.
    i,j=sample(a),sample(b)
    r=sample(1)
    t=np.linspace(0,np.pi/2,2*r)
    out=np.r_[base[:i-r],np.cos(t)*base[i-r:i+r]+np.sin(t)*base[j-r:j+r],base[j+r:]]
    assert len(out)==sample(n) and np.max(np.abs(out))<1
    with wave.open(str(work/'mix.wav'),'wb') as w:
        w.setparams((1,2,hz,0,'NONE','NONE'))
        w.writeframes(np.rint(out*32767).astype('<i2').tobytes())
def frame(stamp):
    h,m,s,ms=map(int,re.split('[:,]',stamp))
    return round(((h*60+m)*60+s+ms/1000)*24)
def stamp(f):
    m,s=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{s//1000:02},{s%1000:03}'
def subs():
    cues=[]
    for block in (src/'Toalettkon-v6.srt').read_text().strip().split('\n\n'):
        num,tc,*words=block.splitlines()
        start,end=map(frame,tc.split(' --> '))
        if a<=start<b:continue
        if start>=b:start,end=start-b+a,end-b+a
        else:end=min(a,end)
        assert end>start and (not cues or cues[-1][1]<=start)
        cues.append((start,end,'\n'.join(words)))
    assert len(cues)==78
    srt=here/'Toalettkon-regi7.srt'
    srt.write_text('\n'.join(f'{i}\n{stamp(x)} --> {stamp(y)}\n{s}\n' for i,(x,y,s) in enumerate(cues,1)))
    styled(srt,work/'text.ass')
def build(mode):
    wide=mode=='w'
    source=src/('Toalettkon-v6.mp4' if wide else 'Toalettkon-v6-9x16.mp4')
    dest=here/('Toalettkon-regi7-16x9.mp4' if wide else 'Toalettkon-regi7-9x16.mp4')
    ranges=sorted(plan['both']+([] if wide else plan['mobile']))
    ids=[k for start,end in ranges for k in range(start,end)]
    assert ids==sorted(set(ids))
    for k in ids:assert (work/mode/f'{k}.jpg').stat().st_size>50000,k
    gaps='+'.join(f'{x-ids[j-1]-1}*gte(N,{j})' for j,x in enumerate(ids) if j and x-ids[j-1]>1)
    remove='+'.join(f'between(n,{x},{y-1})' for x,y in ranges+[[a,b]])
    # Två bildflöden ärver samma tidsbas. Interleave sorterar på originalrutan.
    scale='scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p'
    filters=(f"[0:v]select='not({remove})',settb=1/24,"+(scale if wide else 'format=yuv420p')+",setsar=1[old];"
        f"[1:v]{scale},setsar=1,settb=1/24,setpts='N+{ids[0]}+{gaps}'[new];"
        "[old][new]interleave=duration=longest,settb=1/24,setpts=N[v]")
    tmp=work/(mode+'.mp4')
    cmd=['ffmpeg','-v','error','-xerror','-y','-filter_complex_threads','3','-threads','4','-i',source,
        '-f','image2pipe','-framerate','24','-threads','3','-vcodec','mjpeg','-i','-','-i',work/'mix.wav']
    if wide:cmd+=['-i',work/'text.ass']
    cmd+=['-filter_complex',filters,'-map','[v]','-map','2:a']
    if wide:cmd+=['-map','3:s','-c:s','mov_text','-metadata:s:s:0','language=swe','-disposition:s:0','default']
    cmd+=['-metadata:s:a:0','language=swe','-c:a','aac','-b:a','192k','-c:v','h264_videotoolbox','-b:v','13M',
          '-r','24','-fps_mode','cfr','-video_track_timescale','24','-movie_timescale','88200',
          '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',tmp]
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        for i in ids:proc.stdin.write((work/mode/f'{i}.jpg').read_bytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError('FFmpeg')
    data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',tmp]))['streams']
    assert int(data[0]['nb_frames'])==n and data[0]['avg_frame_rate']=='24/1'
    assert all(abs(float(d['duration'])-n/24)<.001 for d in data[:2])
    tmp.replace(dest)
    print(dest, n, 'rutor',flush=True)
if __name__=='__main__':
    if 'mix' in sys.argv:mix();subs()
    for mode in ['w','p']:
        if mode in sys.argv:build(mode)
