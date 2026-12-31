"""Jämför exporternas bildklockor, ljud och bildbyten med klipplistan."""
from bygg import here,work,src,plan,n,a,b,sp,json,np,read
import cv2
def frames(file,w,h):
    with sp.Popen(['ffmpeg','-v','error','-xerror','-threads','3','-i',file,'-filter_threads','2',
                   '-vf',f'scale={w}:{h}:flags=area','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
        while True:
            data=p.stdout.read(w*h*3)
            if not data:break
            yield np.frombuffer(data,dtype='uint8').reshape(h,w,3)
        assert not p.wait()
def info(file):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
results={}
for mode in ('w','p'):
    wide=mode=='w'
    source=src/('Toalettkon-v6.mp4' if wide else 'Toalettkon-v6-9x16.mp4')
    dest=here/('Toalettkon-regi7-16x9.mp4' if wide else 'Toalettkon-regi7-9x16.mp4')
    w,h=(128,72) if wide else (72,128)
    streams=info(dest)
    assert [s['codec_type'] for s in streams]==['video','audio']+(['subtitle'] if wide else [])
    assert (streams[0]['width'],streams[0]['height'])==(w*15,h*15)
    assert streams[0]['avg_frame_rate']=='24/1' and int(streams[0]['nb_frames'])==n
    before=frames(source,w,h)
    after=frames(dest,w,h)
    ids=set(i for x,y in plan['both']+([] if wide else plan['mobile']) for i in range(x,y))
    errors=[]
    for i,ref in enumerate(before):
        if a<=i<b:continue
        frame=next(after)
        if i in ids:
            ref=cv2.resize(cv2.imread(str(work/mode/f'{i}.jpg'),cv2.IMREAD_REDUCED_COLOR_8),(w,h),interpolation=cv2.INTER_AREA)
        diff=cv2.absdiff(frame,ref).mean()
        errors.append(float(diff))
    assert next(after,None) is None and len(errors)==n
    audio=read(dest)
    if wide:sound=audio
    else:assert np.array_equal(sound,audio)
    results[mode]=dict(frames=n,rerendered=len(ids),mean=round(float(np.mean(errors)),3),worst=round(max(errors),3),at=errors.index(max(errors)))
    print(results,flush=True)
    assert max(errors)<9
(here/'Kontroll.json').write_text(json.dumps(results,indent=2)+'\n')
