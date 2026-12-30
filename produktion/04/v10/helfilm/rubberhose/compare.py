"""Frame-aligned A/B from Duo. Run after render.cjs film 477 713."""
from pathlib import Path
import json, math, subprocess as sp
from PIL import Image, ImageDraw, ImageFont
import numpy as np

here=Path(__file__).resolve().parent
renders=here.parents[4]/'renders'
work=renders/'rubberhose10'
duo=here.parent/'duo/Toalettkon-Duo-9x16.mp4'
new=work/'film-477-713.mp4'
start,end=477,713
frames=end-start
active=set(range(start,530))|set(range(572,end))
original=here/'Toalettkon-Rubberhose.mp4'
slow=here/'Narbild-halvfart.mp4'

def audit():
    def read(dir,pattern):
        return [r for file in sorted(dir.glob(pattern)) for r in json.loads(file.read_text()) if start<=r[0]<end]
    def index(rows):
        result={tuple(row[:3]):row for row in rows}
        assert len(result)==len(rows)
        return result
    old=index(read(renders/'duo10','rig-0-5377-*.json'))
    now=index(read(work,'rig-477-713-*.json'))
    hose=index(read(work,'hoses-477-713-*.json'))
    assert old==now and len(old)==860, 'Mismatch in shot poses or hand contact angles'
    assert set(hose)=={(f,r,d) for f in active for r in 'EI' for d in (-1,1)}
    assert all(0<row[-2]<=187.001 and row[-1]==0 for row in hose.values())
    drift=max(math.dist(row[7:9],old[k][8:10]) for k,row in hose.items())
    print('Arm tracks',len(now),'curved samples',len(hose),'max wrist offset',drift,flush=True)
    assert drift<.001

def run(*args):
    sp.run(['ffmpeg','-hide_banner','-v','error','-nostdin','-xerror','-y',*args],check=True)

def title(detail):
    image=Image.new('RGB',(2160,112),'#19161f')
    draw=ImageDraw.Draw(image)
    font='/System/Library/Fonts/Avenir Next.ttc'
    small=ImageFont.truetype(font,28,index=2)
    large=ImageFont.truetype(font,46,index=2)
    for x,label,col in [(0,'Original','#ede2ce'),(1080,'Rubberhose 2D','#f7a878')]:
        draw.rectangle((x+44,34,x+51,78),fill=col)
        draw.text((x+77,54),label,font=large,fill=col,anchor='lm')
        draw.text((x+1032,56),'NÄRBILD   /   0,5×' if detail else 'TOALETTKÖN   /   4A',font=small,fill='#d1c9c5',anchor='rm')
    path=work/('detail.png' if detail else 'header.png')
    image.save(path)
    return path

def build(detail):
    # Source frame 477 = 19.875 seconds. Use a single sound track. Reuse
    # Duo for both pull-tab cutaways, which have their own finger drawings.
    cut='select=not(between(n\\,53\\,94)),crop=2160:968:0:952,setpts=N/(12*TB)' if detail else 'setpts=PTS-STARTPTS'
    graph=(' [0:v]trim=end_frame=236,setpts=PTS-STARTPTS,split=2[left][insert];'
           '[1:v]setpts=PTS-STARTPTS[right];'
           "[right][insert]overlay=enable='between(n,53,94)':shortest=1[rig];"
           '[left][rig]hstack=shortest=1,'+cut+',pad=iw:ih+112:0:112[film];'
           '[2:v]scale=out_color_matrix=bt709,format=yuv420p[label];'
           '[film][label]overlay=0:0:repeatlast=1[ab]')
    timing=['-an','-r','12'] if detail else ['-map','0:a:0','-af','atrim=duration=9.833333333,asetpts=PTS-STARTPTS',
            '-c:a','aac','-b:a','256k','-metadata:s:a:0','language=swe','-r','24']
    dest=slow if detail else original
    run('-ss','19.875','-i',duo,'-i',new,'-i',title(detail),'-filter_complex',graph,
        '-map','[ab]',*timing,'-c:v','libx264','-threads','6','-preset','veryfast','-crf','15',
        '-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
        '-movflags','+faststart',work/dest.name)
    info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',work/dest.name]))['streams']
    v=info[0]
    print(dest.name,v['width'],v['height'],v['nb_frames'],v['duration'],flush=True)
    assert int(v['nb_frames'])==(len(active) if detail else frames)
    assert len(info)==(1 if detail else 2)
    if not detail:assert abs(float(info[1]['duration'])-frames/24)<.01
    (work/dest.name).replace(dest)

def verify():
    # Compare the top of the original and new image on every decoded frame.
    # This includes the caption, background and camera moves above the actors.
    def decode(file,filters):
        return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',file,'-an',
            '-vf',filters,'-pix_fmt','gray','-f','rawvideo','-']),np.uint8)
    both=decode(original,'crop=2160:1920:0:112,scale=432:384:flags=area').reshape(frames,384,432)
    a,b=np.split(both.astype(np.int16),2,axis=2)
    diff=np.abs(a-b)
    top=diff[:,:112].mean((1,2))
    change=diff[:,176:].mean((1,2))
    dark=(b<17).mean((1,2))-(a<17).mean((1,2))
    print('Max background difference',top.max(),'peak dark area increase',dark.max(),
          'mean action area difference',change[[i-start for i in active]].mean(),flush=True)
    assert top.max()<2 and dark.max()<.005
    assert change[53:95].max()<1 and change[[i-start for i in active]].mean()>1
    run('-i',slow,'-f','null','-')
    run('-i',slow,'-vf','select=eq(n\\,141)','-frames:v','1','-q:v','2',here/'Pekning.jpg')

if __name__=='__main__':
    audit()
    build(False)
    build(True)
    verify()
