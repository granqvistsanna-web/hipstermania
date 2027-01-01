"""Kontrollera slutfilernas bildklocka, repliktider och text. Spara jämförelsen."""
from pathlib import Path
import cv2 as cv
import numpy as np
import re, json,subprocess as sp
out=Path(__file__).resolve().parent
src=out.parent/'Lugn-intro'

def packets(path,st):
    doc=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams',st,
        '-show_packets','-show_data_hash','sha256','-show_entries','packet=pts,duration,data_hash',
        '-of','json',path]))
    return sorted(doc['packets'], key=lambda p:p['pts'])

def timecode(s):
    h,m,t,ms=map(int,re.split('[:,]',s))
    return round((3600*h+60*m+t+ms/1000)*24)

def captions():
    fname='003-Lista.srt'
    assert (src/fname).read_bytes()==(out/fname).read_bytes()
    present=np.zeros(3242,bool)
    blocks=(out/fname).read_text().strip().split('\n\n')
    assert len(blocks)==60
    for block in blocks:
        a,z=map(timecode,block.splitlines()[1].split(' --> '))
        present[a:z]=True
    def read(name):
        return sp.Popen(['ffmpeg','-v','error','-xerror','-threads','3','-i',out/name,'-an',
                         '-filter_threads','1','-vf','crop=1080:300:0:160,extractplanes=y',
                         '-pix_fmt','gray','-f','rawvideo','-'],stdout=sp.PIPE)
    caps=[read('003-Lista.mp4'),read('003-Lista-utan-text.mp4')]
    for i,flag in enumerate(present):
        x,y=[np.frombuffer(v.stdout.read(1080*300),dtype=np.uint8) for v in caps]
        assert x.size==y.size==324000
        if not 3069<=i<3142:
            assert (np.count_nonzero(cv.absdiff(x,y)>42)>1200)==flag,i
    for v in caps:assert v.stdout.read()==b'' and v.wait()==0

def compare():
    panels=[]
    for path in (src,out):
        v=cv.VideoCapture(str(path/'003-Lista.mp4'))
        faces=[]
        for frame,x,y in [(177,149,389),(222,116,539)]:
            v.set(cv.CAP_PROP_POS_FRAMES,frame)
            ok,a=v.read()
            assert ok
            faces.append(cv.resize(a[y:y+872,x:x+872],(514,514),interpolation=cv.INTER_AREA))
        v.release()
        panels.append(np.vstack(faces))
    cv.imwrite(str(out/'Ansikten.jpg'),np.hstack(panels),[1,97])

if __name__=='__main__':
    for name in ['003-Lista.mp4','003-Lista-utan-text.mp4']:
        a=packets(src/name,'v')
        b=packets(out/name,'v')
        assert len(a)==len(b)==3242
        assert b[:58]==a[:58] and b[-8:]==a[-8:]
        assert all(p['pts']==512*i and p['duration']==512 for i,p in enumerate(b))
        if name=='003-Lista.mp4':
            assert packets(out/'Intro.mp4','v')==b[:251]
            assert [p['data_hash'] for p in packets(out/'Slutet.mp4','v')]==[p['data_hash'] for p in b[2815:]]
        old=packets(src/name,'a')
        new=packets(out/name,'a')
        assert [(p['pts'],p['duration']) for p in new]==[(p['pts'],p['duration']) for p in old]
        changed=[round(x['pts']/48000,3) for x,y in zip(old,new) if x!=y]
        print(name,len(b),len(changed),min(changed),max(changed),flush=True)
    assert packets(out/'003-Lista.mp4','a')==packets(out/'003-Lista-utan-text.mp4','a')
    compare()
    captions()
    print('OK')
