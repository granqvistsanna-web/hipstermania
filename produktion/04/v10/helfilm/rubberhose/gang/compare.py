"""Audit the Pustervik walk and export two synchronized views and a slow replay."""
import subprocess as sp
from pathlib import Path
import math,json
import numpy as np
from PIL import Image,ImageFont,ImageDraw

here=Path(__file__).resolve().parent
renders=here.parents[5]/'renders'
work=renders/'gang10'
master=here.parents[1]/'duo/Toalettkon-Duo-9x16.mp4'
file='film-5120-5255.mp4'
start,end=5120,5255
names={'wide':'Gang-helfigur.mp4','slow':'Gang-halvfart.mp4','film':'Toalettkon-4G.mp4'}

def records(folder,pattern,slot=None):
    rows={}
    for path in folder.glob(pattern):
        data=json.loads(path.read_text())
        for row in (data if slot is None else data[slot]):
            k=tuple(row[:3])
            if start<=row[0]<end:
                assert k not in rows,k
                rows[k]=row
    return rows

def audit():
    keys={(f,role,d) for f in range(start,end) for role in 'EI' for d in (-1,1)}
    old=records(renders/'duo10','rig-0-5377-*.json')
    arms={};legs={}
    for take in ('original','wide','film'):
        src=work/take
        arms[take]=records(src,'walk-5120-5255-*.json',0)
        legs[take]=records(src,'walk-5120-5255-*.json',1)
        assert set(legs[take])=={k for k in keys if take!='film' or k[0]<5156}
        assert set(arms[take])=={k for k in keys if take!='original' or k[1]=='E'}
        assert records(src,'rig-5120-5255-*.json')==old
    max_hand=max_shoe=max_slip=0.
    plants=set()
    for take in ('wide','film'):
        for k,r in arms[take].items():
            ref=old[k][8:10] if k[1]=='I' else arms['original'][k][7:9]
            max_hand=max(max_hand,math.dist(r[7:9],ref))
            assert r[-1]==0 and 0<r[-2]<=187.001
        anchors={}
        for k,r in sorted(legs[take].items()):
            ref=legs['original'][k]
            max_shoe=max(max_shoe,math.dist(r[5:9],ref[5:9]))
            assert r[9:]==ref[9:]
            f,role,d=k
            phase=(f-start-(4 if role=='E' else 8))/(23 if role=='E' else 25)+(.5 if d<0 else 0)
            cycle=math.floor(phase)
            if phase-cycle<=.47:
                assert abs(r[9])<1e-8
                contact=(role,d,cycle)
                prior=anchors.setdefault(contact,r[7:9])
                max_slip=max(max_slip,math.dist(prior,r[7:9]))
                plants.add(contact)
    assert max(max_hand,max_shoe,max_slip)<1e-6
    print('Wide shot:',len(arms['wide']),'wrist and',len(legs['wide']),'shoe positions,',len(plants),'support intervals')
    print('Max wrist, shoe, and support drift:',max_hand,max_shoe,max_slip,flush=True)

def title(mode):
    image=Image.new('RGB',(2160,112),'#19161f')
    draw=ImageDraw.Draw(image)
    font='/System/Library/Fonts/Avenir Next.ttc'
    small=ImageFont.truetype(font,28,index=2)
    large=ImageFont.truetype(font,46,index=2)
    for x,label,col in [(0,'Original' if mode=='film' else 'Originalrigg','#ede2ce'),(1080,'Rubberhose 2D','#f7a878')]:
        draw.rectangle((x+44,34,x+51,78),fill=col)
        draw.text((x+77,54),label,font=large,fill=col,anchor='lm')
        info={'film':'TOALETTKÖN   /   4G','wide':'HELFIGUR   /   1×','slow':'HELFIGUR   /   0,5×'}
        draw.text((x+1032,56),info[mode],font=small,fill='#d1c9c5',anchor='rm')
    path=work/(mode+'.png')
    image.save(path)
    return path

def run(*args):
    sp.run(['ffmpeg','-v','error','-nostdin','-xerror','-y',*args],check=True)

def build(mode):
    # The source seek is to a whole second. Skip eight more frames, keeping
    # sample-accurate sound alignment at the 5120th frame.
    wide=mode!='film'
    inputs=['-ss','213','-i',master,'-i',work/('wide' if wide else 'film')/file,'-i',title(mode)]
    if wide:inputs.extend(['-i',work/'original'/file])
    left='[3:v]' if wide else '[0:v]trim=start_frame=8:end_frame=143,'
    crop='crop=2160:1296:0:480,' if wide else ''
    fps=12 if mode=='slow' else 24
    graph=(left+'setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];'
           '[a][b]hstack=shortest=1,'+crop+'setpts=N/('+str(fps)+'*TB),pad=iw:ih+112:0:112[film];'
           '[2:v]scale=out_color_matrix=bt709,format=yuv420p[label];[film][label]overlay=0:0[ab]')
    timing=['-an'] if mode=='slow' else ['-map','0:a:0','-af','atrim=start=0.333333333:duration=5.625,asetpts=PTS-STARTPTS',
            '-c:a','aac','-b:a','256k','-metadata:s:a:0','language=swe']
    dest=work/names[mode]
    run(*inputs,'-filter_complex',graph,'-map','[ab]',*timing,'-r',str(fps),'-c:v','libx264','-threads','6',
        '-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709',
        '-color_trc','bt709','-movflags','+faststart',dest)
    info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',dest]))['streams']
    v=info[0]
    assert int(v['nb_frames'])==135 and abs(float(v['duration'])-135/fps)<.001
    assert len(info)==(1 if mode=='slow' else 2)
    if mode!='slow':assert abs(float(info[1]['duration'])-5.625)<.01
    height=(1296 if wide else 1920)
    data=sp.check_output(['ffmpeg','-v','error','-xerror','-i',dest,'-an','-vf',
       f'crop=2160:{height}:0:112,scale=540:{height//4}:flags=area','-pix_fmt','gray','-f','rawvideo','-'])
    a,b=np.split(np.frombuffer(data,np.uint8).reshape(135,height//4,540).astype(np.int16),2,axis=2)
    diff=np.abs(a-b)
    top=diff[:,:64].mean((1,2))
    print(mode,v['width'],v['height'],v['duration'],'max background difference',top.max(),
          'mean limb area difference',diff[:,height//8:].mean(),flush=True)
    assert top.max()<2 and diff[:,height//8:].mean()>.2
    dest.replace(here/dest.name)

if __name__=='__main__':
    audit()
    for key in names:build(key)
    run('-i',here/names['wide'],'-vf','select=eq(n\\,106)','-frames:v','1','-q:v','2',here/'Gang.jpg')
