"""Två genomspelningar per scen, varje gång i normalfart."""
import subprocess as sp, wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from komik import D,W,B,V,A,OUT,n,pos,SR,wav,ff
scenes=[
 ('Tröjan',329,493),
 ('86 likes',1288,1367),
 ('Kryddan',2296,2405),
 ('Nedräkningen',3890,4153),
 ('Burkarna',4369,4519)]
width,height,head=540,960,104
font=lambda size:ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',size,index=1)
def strip(i,title,alternative):
    bar=Image.new('RGB',(width,head),'#211622')
    draw=ImageDraw.Draw(bar)
    accent='#ffc280' if alternative else '#c1cfe0'
    draw.text((25,51),title,font=font(37),anchor='lm',fill='#fff5df')
    draw.text((width-25,51),'B   PROV' if alternative else 'A   V10 TAJT',font=font(24),anchor='rm',fill=accent)
    for j in range(len(scenes)):
        x=width*j//len(scenes)
        draw.rectangle((x+1,head-5,x+width//len(scenes)-2,head),fill=accent if i==j else '#5f4755')
    return bar.tobytes()

def export():
    src=A if A.exists() else V/'tajt/film-0-5368.mp4'
    audio=[wav(B/'mix.wav'),wav(W/'mix.wav')]
    video=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-s',f'{width}x{height+head}','-pix_fmt','rgb24','-r','24','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',W/'val.mp4'],stdin=sp.PIPE)
    frames=0
    sounds=[]
    chapters=[';FFMETADATA1']
    for i,(title,a,b) in enumerate(scenes):
        print(title,round(frames/24,2),flush=True)
        for alt in (0,1):
            u,v=(pos(a),pos(b)) if alt else (a,b)
            first=u-9 if not alt and src!=A and u>1750 else u
            header=strip(i,title,alt)
            clip=sp.Popen(['ffmpeg','-nostdin','-v','error','-xerror','-threads','3','-ss',str(first/24),'-i',OUT if alt else src,'-an','-frames:v',str(v-u),'-vf','scale=540:960:in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
            for _ in range(v-u):
                pixels=clip.stdout.read(width*height*3)
                assert len(pixels)==width*height*3
                video.stdin.write(header+pixels)
            assert clip.wait()==0
            x=audio[alt][n(u):n(v)].copy()
            ramp=np.linspace(0,1,650)[:,None]
            x[:650]*=ramp
            x[-650:]*=ramp[::-1]
            gap=11 if alt else 7
            label='B • Prov' if alt else 'A • V10 Tajt'
            chapters.extend(['[CHAPTER]','TIMEBASE=1/24',f'START={frames}',f'END={frames+v-u+gap}',f'title={title}  /  {label}'])
            frames+=v-u+gap
            sounds.extend([x,np.zeros((n(gap),2),'f')])
            for _ in range(gap):video.stdin.write(header+bytes([33,22,34])*(width*height))
    video.stdin.close()
    assert video.wait()==0
    with wave.open(str(W/'val.wav'),'wb') as out:
        out.setparams((2,2,SR,0,'NONE','NONE'))
        out.writeframes(np.rint(np.vstack(sounds)*32768).astype('<i2').tobytes())
    (W/'kapitel.txt').write_text('\n'.join(chapters)+'\n')
    mux_comparison()
    print(frames,frames/24)

def mux_comparison():
    ff('-i',W/'val.mp4','-i',W/'val.wav','-f','ffmetadata','-i',W/'kapitel.txt','-map','0:v','-map','1:a','-map_chapters','2','-metadata:s:a:0','language=swe','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','-metadata','title=Toalettkön • Fem komikprov',D/'Fem-komikprov.mp4')

if __name__=='__main__':export()
