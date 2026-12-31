"""Kontrollera exporterna, gör bildkartor för 1× och ½× samt jämför klippen."""
from pathlib import Path
import numpy as np,subprocess as sp,json,os
os.chdir(Path(__file__).parent)
def read(file,*options):
    return sp.check_output(['ffmpeg','-v','error','-i',file,*options])
def card(src,name,filters,cols,rows,width):
    read(src,'-vf',filters+f',scale={width}:-1,tile={cols}x{rows}:padding=2','-frames:v','1','-q:v','2','-y','work/'+name+'.jpg')
frames={}
for v,n in [('A',240),('B',228)]:
    src='Balkongen-17-19-'+v+'.mp4'
    video,audio=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',src]))['streams']
    assert video['avg_frame_rate']=='24/1' and int(video['nb_frames'])==n
    assert (video['width'],video['height'])==(1920,1080)
    assert audio['sample_rate']=='48000' and audio['channels']==2
    for s in [video,audio]:assert abs(float(s['duration'])-n/24)<.001
    frames[v]=np.frombuffer(read(src,'-vf','scale=320:180,format=gray','-an','-f','rawvideo','-'),np.uint8).reshape(n,180,320)
    assert np.min(frames[v].std(axis=(1,2)))>20
    rms=np.frombuffer(read(src,'-ac','1','-f','f32le','-'),np.float32)[:n*2000].reshape(n,2000).std(axis=1)
    print(v,'Röst, surr, Nu',rms[[15,48,n-124,n-113]],'sms',rms[-96:].max())
    assert np.all(rms[[15,48,n-124,n-113]]>[.1,.09,.01,.1])
    card(src,v+'-normal','setpts=PTS-STARTPTS,fps=3',5,6,320)
    card(src,v+'-halv','trim=start_frame=72:end_frame=144,setpts=2*(PTS-STARTPTS),fps=4',4,6,384)
    card(src,v+'-klipp',"select='"+'+'.join(f'eq(n,{i})' for i in [0,n-97,n-96,n-1])+"'",2,2,576)
    assert np.max(frames[v][-96:,42:133,135:190].std(axis=0))<4
a,b=frames.values()
diff=abs(np.concatenate([a[:96],a[108:]]).astype(float)-b).mean(axis=(1,2))
print('Största skillnad i medelluma för motsvarande rutor',diff.max())
assert diff.max()<1.5
card('Balkongen-17-19-A.mp4','svar','trim=start_frame=46:end_frame=58,setpts=2*(PTS-STARTPTS),fps=12,crop=960:360:420:350',3,4,448)
card('Balkongen-17-19-A.mp4','dorr','trim=start_frame=0:end_frame=78,setpts=2*(PTS-STARTPTS),fps=4,crop=480:890:1440:50',9,3,155)
