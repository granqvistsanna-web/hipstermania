"""A short, frame-matched review reel. Only the revised mix plays."""
import subprocess as sp
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.io import wavfile

here=Path(__file__).resolve().parent
work=here.parents[4]/'renders/finish10'
before=here.parent/'nyrigg/Toalettkon-nyrigg-9x16.mp4'
after=here/'Toalettkon-Finish-9x16.mp4'
labels=('BEFORE  /  NYRIGG','AFTER  /  FINISH')
chapters=[
 (233,329,'One subtitle holds its place across three shots'),
 (881,991,'Emma curls her fingers as her wrist lifts'),
 (1366,1477,'Ingrid lifts the can in one continuous motion'),
 (1704,1792,'The thumb clears the button sooner'),
 (2975,3064,'Emma hesitates before raising her hand'),
 (3686,3746,'The card catches on the door frame'),
 (3971,4153,'Ingrid nods first. Emma follows three frames later.'),
 (4369,4515,'The audience spots the cans before the question'),
 (4691,4763,'Ingrid shares the blame and takes her beer'),
 (5077,5160,'A last look before the door shuts')
]
def font(size,bold=0):
    return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',size,index=bold)
def layout(a,title):
    bg=Image.new('RGB',(1152,1176),'#201521')
    d=ImageDraw.Draw(bg)
    ivory='#fff3d9'
    for x,label,col in [(288,labels[0],'#e7caba'),(864,labels[1],'#ffb361')]:
        d.text((x,33),label,font=font(25),fill=col,anchor='mm')
    d.text((40,1132),f'{a//1440:02}:{a//24%60:02}',font=font(30),fill='#ffb361',anchor='lm')
    d.text((171,1132),title,font=font(34,2),fill=ivory,anchor='lm')
    assert d.textlength(title,font=font(34,2))<960
    bg.save(work/f'frame-{a}.png')

def run(*opts):
    sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y',*opts],check=True)
def build():
    sr,mix=wavfile.read(work/'mix.wav')
    snips=[]
    clips=[]
    for a,b,title in chapters:
        print(a,title,flush=True)
        layout(a,title)
        v=work/f'clip-{a}.mp4'
        # An input seek is sample accurate on decode. Both sources have the same 24 Hz timebase.
        i=f'{a/24:.8f}'
        run('-threads','3','-ss',i,'-i',before,'-threads','3','-ss',i,'-i',after,
            '-loop','1','-framerate','24','-i',work/f'frame-{a}.png','-filter_complex_threads','3','-filter_complex',
            '[0:v]scale=576:1024:flags=lanczos,setsar=1[l];[1:v]scale=576:1024:flags=lanczos,setsar=1[r];'
            '[l][r]hstack=inputs=2[p];[2:v]format=yuv420p[bg];'
            '[bg][p]overlay=0:64:shortest=1[out]',
            '-map','[out]','-an','-frames:v',str(b-a),'-pix_fmt','yuv420p','-colorspace','bt709',
            '-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','16','-threads','4',v)
        clips.append(f"file '{v.name}'\nduration {(b-a)/24:.10f}\n")
        x=mix[round(a*sr/24):round(b*sr/24)].astype('float32')
        env=np.sin(np.linspace(0,np.pi/2,1200))[:,None]**2
        x[:1200]*=env
        x[-1200:]*=env[::-1]
        snips.append(x)
    (work/'parts.txt').write_text(''.join(clips))
    wavfile.write(work/'reel.wav',sr,np.rint(np.concatenate(snips)).astype('<i2'))
    assemble()

def assemble():
    reel=work/'Before-After.mp4'
    run('-f','concat','-safe','0','-i',work/'parts.txt','-i',work/'reel.wav',
        '-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',reel)
    run('-i',reel,'-f','null','-')
    n=int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-of','csv=p=0','-show_entries','stream=nb_frames',reel]))
    assert n==sum(b-a for a,b,_ in chapters)
    reel.replace(here/reel.name)
    print(n,n/24)
if __name__=='__main__':
    build()
