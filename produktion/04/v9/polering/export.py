"""Kopiera ljud och text från Regi. Kontrollera alla paket före leverans."""
from pathlib import Path
import json
import subprocess as sp
import sys

D=Path(__file__).resolve().parent
W=D.parents[3]/'renders/polish9'
original=D.parent/'regi/Toalettkon-regi.mp4'
film=D/'Toalettkon-polerad.mp4'
comparison=D/'Fore-efter.mp4'
total=6147

def ff(*args):
    sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y',*map(str,args)],check=True)

def probe(path,*args):
    return sp.check_output(['ffprobe','-v','error',*args,'-of','json',path])

def check(path,n,size=(1920,1080)):
    streams=json.loads(probe(path,'-show_streams'))['streams']
    video=streams[0]
    assert (video['width'],video['height'])==size
    assert (video['avg_frame_rate'],video['codec_name'],video['pix_fmt'])==('24/1','h264','yuv420p')
    assert abs(float(video['duration'])-n/24)<.0001
    packets=json.loads(probe(path,'-select_streams','v','-show_entries','packet=pts_time'))['packets']
    assert len(packets)==n
    assert all(abs(j/24-t)<.00001 for j,t in enumerate(sorted(float(p['pts_time']) for p in packets)))
    return streams

def mux():
    src=W/f'film-0-{total}.mp4'
    check(src,total)
    temp=W/'master.mp4'
    ff('-i',src,'-i',original,'-map','0:v:0','-map','1:a:0','-map','1:s:0','-c','copy',
       '-disposition:s:0','0','-metadata','title=Hipstermania • Toalettkön • Regi 9, polerad',
       '-movflags','+faststart',temp)
    meta=check(temp,total)
    assert [s['codec_name'] for s in meta]==['h264','aac','mov_text']
    assert meta[1]['channels']==2 and abs(float(meta[1]['duration'])-total/24)<.001
    for track in ('a','s'):
        args=['-select_streams',track,'-show_packets','-show_entries','packet=pts,duration,data_hash','-show_data_hash','sha256']
        assert probe(temp,*args)==probe(original,*args),track
    temp.replace(film)
    print('6 147 rutor. Stereoljud och svensk text identiska med Regi.',flush=True)

# Samma utsnitt på båda sidor om skarven. Två visningar per originalruta.
scenes=[
    (465,519,468,'Tröjan', 'Blicken går ner före hakan.'),
    (1035,1087,240,'Efter citatet', 'Ingrid viker undan med blicken.'),
    (1966,1997,174,'Gilla', 'Tummen böjs och de andra fingrarna håller emot.'),
    (3149,3184,480,'Vid dörren', 'Ingrid vänder sig mot Emma.'),
    (4538,4583,432,'Plastkortet', 'Tummen håller kortet mot pekfingret.'),
    (4945,5035,276,'På tre', 'Två steg bakåt, en knäböj och ett avbrutet utfall.'),
    (5751,5790,240,'Våra', 'Ingrid tar vikten innan Emma släpper.'),
]

def heading(index):
    from PIL import Image,ImageDraw,ImageFont
    a,_,_,name,note=scenes[index]
    f='/System/Library/Fonts/HelveticaNeue.ttc'
    def font(n,bold=False):return ImageFont.truetype(f,n,index=int(bold))
    panel=Image.new('RGB',(1920,912),'#211924')
    d=ImageDraw.Draw(panel)
    white='#fff2dd'
    gold='#ffbc7f'
    def text(x,y,t,col=white,size=36,bold=False,right=False):
        d.text((x,y),t,font=font(size,bold),anchor='rm' if right else 'lm',fill=col)
    text(45,46,'Före',white,38,True)
    text(1007,46,'Efter',gold,38,True)
    text(918,46,'REGI 9','#dac4bb',24,True,True)
    text(1875,46,'HALVFART',gold,24,True,True)
    tc=f'{a//1440:02}:{a//24%60:02}'
    text(45,860,tc,gold,32,True)
    text(175,860,name,white,33,True)
    text(510,860,note,white,31)
    for k in range(len(scenes)):
        x=1620+37*k
        d.rectangle([x,858,x+25,863],fill=gold if k==index else '#644955')
    path=W/f'panel-{index}.png'
    panel.save(path)
    return path

def compare():
    files=[]
    for i,(a,b,x,name,_) in enumerate(scenes):
        part=W/f'par-{i}.mp4'
        seek=str(a/24-.001)
        chain=';'.join(f'[{k}:v]trim=end_frame={b-a},setpts=PTS-STARTPTS,crop=1434:1080:{x}:0,scale=956:720:flags=lanczos,setsar=1[v{k}]' for k in (0,1))
        chain+=(';[2:v]format=yuv420p[panel];[panel][v0]overlay=0:90:shortest=1[l];'
                '[l][v1]overlay=964:90:shortest=1,tpad=stop_mode=clone:stop=2,setpts=2*PTS,fps=24[v]')
        ff('-ss',seek,'-threads',3,'-t',(b-a+2)/24,'-i',original,
           '-ss',seek,'-threads',3,'-t',(b-a+2)/24,'-i',film,'-loop','1','-framerate',24,'-i',heading(i),
           '-filter_complex',chain,'-map','[v]','-frames:v',2*(b-a),'-an','-c:v','libx264',
           '-crf',15,'-preset','veryfast','-threads',4,'-pix_fmt','yuv420p',
           '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',part)
        check(part,2*(b-a),(1920,912))
        files.append(f"file '{part.name}'\nduration {(b-a)/12:.9f}\n")
        print(name,flush=True)
    (W/'par.txt').write_text(''.join(files))
    temp=W/'jamforelse.mp4'
    ff('-f','concat','-safe',0,'-i',W/'par.txt','-c','copy','-movflags','+faststart',temp)
    frames=2*sum(b-a for a,b,*_ in scenes)
    check(temp,frames,(1920,912))
    print(frames,'rutor',frames/24,'s')
    temp.replace(comparison)

if __name__=='__main__':
    if len(sys.argv)==1 or 'film' in sys.argv:mux()
    if len(sys.argv)==1 or 'jamfor' in sys.argv:compare()
