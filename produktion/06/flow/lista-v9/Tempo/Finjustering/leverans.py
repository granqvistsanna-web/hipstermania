"""Bygg från samma PCM som Tempo. Ändra bara sorlet medan vi läser Antons sms."""
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
import subprocess as sp
import shutil
import sys
import json
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent))
from klipp import keep,removed,pos,black
def mix(work):
    rate,raw=wavfile.read(work/'mix.wav')
    assert raw.shape==(3636*2000,2) and rate==48000
    for a,b in removed[1:]:
        w=np.linspace(0,1,960)[:,None]
        segment=raw[a*2000-960:a*2000]
        segment[:]=np.rint(segment*(1-w)+raw[b*2000-960:b*2000]*w)
    track=raw.reshape(-1,2000,2)[keep].reshape(-1,2)
    track[:1600]=np.rint(track[:1600]*np.linspace(0,1,1600)[:,None])
    i=pos[black]*2000
    track[i:i+4800]=np.rint(track[i:i+4800]*np.cos(np.linspace(0,np.pi/2,4800))[:,None]**2)
    track[i+4800:]=0
    assert len(track)==3242*2000
    # Inga talmunnar i rummet mellan den andra vibrationen och Ingrids ”Åh”.
    start,end=3069,3161
    speech=json.loads((work/'mun.json').read_text())
    assert not any(start<=pos[int(k)]<end for role in speech for k in role)
    region=track[start*2000:end*2000]
    t=np.arange(len(region))/2000
    u=np.clip(np.minimum(t/17,(end-start-t)/16),0,1)
    u=(u*u*(3-2*u))[:,None]
    low=sosfiltfilt(butter(2,1550,fs=rate,output='sos'),region,axis=0)
    region[:]=np.rint((region+.40*u*(low-region))*10**(-3.2*u/20))
    path=work/'lista.wav'
    wavfile.write(path,rate,track)
    return path

def export(film):
    work=film.work
    audio=mix(work)
    times='setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288'
    for tag,first,last,name in [('t',0,57,'003-Lista'),('c',0,57,'003-Lista-utan-text'),
                                ('t',0,4,'Intro'),('t',46,57,'Slutet')]:
        manifest=work/f'{name}.txt'
        manifest.write_text(''.join(f"file 'final-{tag}{i}.mp4'\n" for i in range(first,last)))
        a,z=pos[film.f.starts[first]],pos[film.f.starts[last]]
        trim=f'atrim=start_sample={a*2000}:end_sample={z*2000},asetpts=PTS-STARTPTS'
        if first:trim+=',afade=t=in:d=0.025'
        if last<57:trim+=f',afade=t=out:st={(z-a)/24-.05}:d=0.05'
        sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',manifest,
                '-i',audio,'-map','0:v','-map','1:a','-c:v','copy','-bsf:v',times,
                '-video_track_timescale','12288','-af',trim,'-c:a','aac','-b:a','256k',
                '-movflags','+faststart',out/(name+'.mp4')],check=True)
    shutil.copyfile(film.script_path,out/'003-Lista.srt')

if __name__=='__main__':print(mix(Path(sys.argv[1])))
