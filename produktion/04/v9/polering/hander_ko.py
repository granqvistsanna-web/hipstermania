"""Byt bara berörda bildgrupper. Behåll den polerade filmen som referens."""
from export import D,W,ff,film,check,probe,total
import json
from PIL import Image,ImageDraw,ImageFont

after=D/'Toalettkon-hander-ko.mp4'
compare=D/'Hander-ko-fore-efter.mp4'
cuts=[163,520,4945,5036,5169,5204]

def mux():
    packets=json.loads(probe(film,'-select_streams','v','-show_entries','packet=pts_time,flags'))['packets']
    assert set(cuts)<={round(float(v['pts_time'])*24) for v in packets if 'K' in v['flags']}
    ff('-i',film,'-map','0:v','-c','copy','-avoid_negative_ts','disabled','-f','segment','-segment_frames',','.join(map(str,cuts)),
       '-reset_timestamps',1,W/'grepp-%d.mp4')
    parts=[]
    for i,(a,b) in enumerate(zip([0]+cuts,cuts+[total])):
        name=f'film-{a}-{b}.mp4' if i%2 else f'grepp-{i}.mp4'
        check(W/name,b-a)
        parts.append(f"file '{name}'\nduration {(b-a)/24:.9f}\n")
    (W/'grepp.txt').write_text(''.join(parts))
    tmp=W/'hander-ko.mp4'
    ff('-f','concat','-safe',0,'-i',W/'grepp.txt','-i',film,'-map','0:v','-map','1:a','-map','1:s',
       '-c','copy','-disposition:s:0',0,'-metadata','title=Hipstermania • Toalettkön • Händer och kö',
       '-movflags','+faststart',tmp)
    check(tmp,total)
    for stream in ('a','s'):
        args=['-select_streams',stream,'-show_packets','-show_entries','packet=pts,duration,data_hash','-show_data_hash','sha256']
        assert probe(tmp,*args)==probe(film,*args)
    tmp.replace(after)
    print('Bildtider, ljud och text verifierade.',flush=True)

# Samma bildrutor och beskärning till vänster och höger, 50 procent fart.
clips=[
    (163,206,64,406,1100,'Greppet om kanten'),
    (245,305,144,0,1580,'Närbild på händerna'),
    (472,508,100,468,1000,'Emma släpper taget'),
    (4945,5036,0,0,1760,'Kön ger plats'),
    (5169,5204,0,0,1760,'Efter avbrottet')
]

def panel(name,a):
    img=Image.new('RGB',(1920,768),'#211924')
    draw=ImageDraw.Draw(img)
    for x,y,t,c,s,anchor in [(36,44,'Före','#fff4e5',38,'lm'),(1002,44,'Efter','#ffc184',38,'lm'),
            (36,717,name,'#fff4e5',36,'lm'),(1884,717,f'{a//1440:02}:{a//24%60:02}   /   HALVFART','#ffc184',28,'rm')]:
        draw.text((x,y),t,c,font=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',s,index=1),anchor=anchor)
    img.save(W/'handpanel.png')

def pairs():
    parts=[]
    for j,(a,b,x,y,w,name) in enumerate(clips):
        panel(name,a)
        h=2*round(w*576/952/2)
        assert h+y<=1080
        src=[]
        for path in (film,after):
            src+=['-ss',a/24-.001,'-t',(b-a+2)/24,'-threads',3,'-i',path]
        graph=';'.join(f'[{i}:v]trim=end_frame={b-a},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale=952:576:flags=lanczos,setsar=1[v{i}]' for i in (0,1))
        graph+=(';[2:v]format=yuv420p[panel];[panel][v0]overlay=0:88:shortest=1[l];'
                '[l][v1]overlay=968:88:shortest=1,tpad=stop_mode=clone:stop=2,setpts=2*PTS,fps=24[v]')
        part=W/f'hands-{j}.mp4'
        ff(*src,'-loop','1','-framerate',24,'-i',W/'handpanel.png','-filter_complex',graph,
           '-map','[v]','-frames:v',2*(b-a),'-an','-c:v','libx264','-preset','veryfast','-threads',4,
           '-crf',14,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',part)
        check(part,2*(b-a),(1920,768))
        parts.append(f"file '{part.name}'\nduration {(b-a)/12:.9f}\n")
        print(name,flush=True)
    (W/'hands.txt').write_text(''.join(parts))
    ff('-f','concat','-safe',0,'-i',W/'hands.txt','-c','copy','-movflags','+faststart',compare)
    check(compare,sum(2*(b-a) for a,b,*_ in clips),(1920,768))
    for j,frame,file in [(2,489,'Greppet'),(3,4983,'Kon')]:
        ff('-ss',(frame-clips[j][0])/12-.001,'-i',W/f'hands-{j}.mp4','-frames:v',1,'-q:v',1,D/(file+'.jpg'))

if __name__=='__main__':
    mux()
    pairs()
