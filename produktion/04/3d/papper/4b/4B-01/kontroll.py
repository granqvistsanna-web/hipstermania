"""Check the local shot against the short edit and the sleeve solver."""
from pathlib import Path
import math, json, subprocess, wave
import numpy as np
D=Path(__file__).resolve().parent
cache=D.parents[5]/'renders/3d/4B-01'
movie=D/'4B-01.mp4'
check=subprocess.check_output
v,a,s=json.loads(check(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',movie]))['streams']
assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_read_frames']))==(1920,1080,'24/1',95)
assert abs(float(a['duration'])-95/24)<.001
assert s['tags']['language']==a['tags']['language']=='swe'
cmd=['ffmpeg','-v','error','-i',movie]
assert check(cmd+['-map','0:s','-f','srt','-'],text=True).strip()==(D/'4B-01.srt').read_text().strip()
with wave.open(str(D.parents[3]/'v4/kort/mix.wav')) as wav:
    assert (wav.getframerate(),wav.getnchannels(),wav.getsampwidth())==(44100,1,2)
    wav.setpos(698250)
    ref=np.frombuffer(wav.readframes(872812-698250),'<i2')
audio=np.frombuffer(check(cmd+['-map','0:a','-ac','1','-ar','44100','-f','s16le','-']),'<i2')[:len(ref)]
def corr(i,j):
    return np.corrcoef(ref[i:j],audio[i:j])[0,1]
print('Audio correlation',corr(0,len(ref)),corr(0,1838),corr(-1838,None))
assert corr(0,len(ref))>.985 and min(corr(0,1838),corr(-1838,None))>.94
poses=json.loads((cache/'poses.json').read_text())
joints=json.loads((cache/'joints.json').read_text())
assert len(poses)==len(joints)==95
for pose,arms in zip(poses,joints):
    assert len(arms)==4
    for arm in arms:
        role,d=arm['role'],arm['d']
        assert math.dist(arm['s'],arm['wr'])<=187
        if (role,d) in [('E',-1),('I',1)]:
            x,y,angle,_grip,*depth=pose['mine' if role=='E' else 'hers']
            z=depth[0] if depth else 45
            u,v=math.cos(math.radians(angle)),math.sin(math.radians(angle))
            assert math.dist([x+27*d*u-z*v,y+z*u+27*d*v],arm['wr'])<.001
assert all(poses[i]['I']['amt']==0 for i in range(62,66))
assert poses[79]['E']['amt']==0 and poses[81]['E']['amt']>.6 and poses[94]['E']['amt']>.3
print('95 frames, 190 grips, Swedish cue windows and dialogue checked')
