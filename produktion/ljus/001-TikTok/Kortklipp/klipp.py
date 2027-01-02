"""Korta TikTok-klipp från den färdiga ljusversionen av Toalettkön."""
from pathlib import Path
import json
import re
import subprocess as sp

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / '001-Toalettkon-v21.mp4'
LOOK = json.loads((SRC.parents[1] / 'character-look.json').read_text())
assert LOOK['default'] == 'polished' and LOOK['emmaNeckShadow']['enabled']
# Bildrutor räknas från noll, utpunkten ingår inte. Omslagsrutan ligger i helfilmen.
# Namn, in, ut, omslagsruta, vänsterkant, omslagstext, inläggstext
CUTS = [
    ('001-08-Trojan',98,346,284,64,'jag är pank','min kompis har stenkoll på min ekonomi'),
    ('001-09-En-lajk',1042,1174,1170,114,'han hade en','jag kollar aldrig vilka som har lajkat'),
    ('001-10-Ta-bort-den',1241,1454,1431,0,'bestäm själv','jag tänker absolut inte säga åt dig vad du ska göra'),
    ('001-11-Socialliberal',1717,1935,1740,161,'socialliberal','när ni har olika syn på blocköverskridande samarbete'),
    ('001-12-Basisten',2369,2589,2520,177,'vi känner varann','vad räknas egentligen som att känna nån?'),
    ('001-13-Harnalen',2975,3145,3127,115,'har du en hårnål?','allt i min tygpåse utom det du frågade efter'),
    ('001-14-Pa-tre',3711,3969,3820,218,'på tre','när man stått i toakön så länge att man bildat en insatsstyrka'),
    ('001-15-I-baren',4158,4390,4220,137,'i baren?','vi hade behövt kolla ölmenyn först'),
    ('001-16-Vems-ar-dom',4390,4534,4486,115,'vems är dom?','en halv sekund att bestämma om man är medskyldig 🫶'),
    ('001-17-Sejdeln',4828,5056,4896,119,'hellre hem','alla vägar på andra lång leder till samma ställe'),
]
def spans(cut):
    # Visa de två burkarna före vaktens fråga i 16.
    name,a,b,*_=cut
    return ([(4158,4174)] if name.startswith('001-16-') else []) + [(a,b)]

def frame(stamp):
    h,m,s,ms=map(int,re.split('[:,]',stamp))
    return round(((h*60+m)*60+s+ms/1000)*24)

def stamp(f):
    m,ms=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{ms//1000:02},{ms%1000:03}'

def cues(path):
    for block in path.read_text().strip().split('\n\n'):
        num,span,txt=block.split('\n',2)
        yield (*map(frame,span.split(' --> ')),txt)

def export(cut):
    name,a,b,*_=cut
    args,filters,parts,sub=[],[],[],[]
    offset=0
    for i,(a,b) in enumerate(spans(cut)):
        k=b-a
        for x,y,txt in cues(SRC.with_suffix('.srt')):
            if x<b and y>a:
                assert a<=x<y<=b, (name,x,y)
                sub.append(f'{len(sub)+1}\n{stamp(offset+x-a)} --> {stamp(offset+y-a)}\n{txt}\n')
        # Klipp på ljudets samplingsklocka och mjuka upp 5 ms vid varje kant.
        lo=(44100*a+12)//24
        count=(44100*k+12)//24
        args+=['-ss',f'{a/24:.9f}','-i',SRC,'-i',SRC]
        filters+=[f'[{2*i}:v]trim=end_frame={k},setpts=PTS-STARTPTS[v{i}]',
                  f'[{2*i+1}:a]atrim=start_sample={lo}:end_sample={lo+count},asetpts=PTS-STARTPTS,afade=t=in:ns=220,afade=t=out:ss={count-220}:ns=220[a{i}]']
        parts.append(f'[v{i}][a{i}]')
        offset+=k
    assert 120<=offset<=264 and sub
    (HERE/'Text'/(name+'.srt')).write_text('\n'.join(sub))
    filters.append(''.join(parts)+f'concat=n={len(parts)}:v=1:a=1[v][a]')
    sp.run(['ffmpeg','-nostdin','-v','error','-y',*args,'-filter_complex',';'.join(filters),
            '-map','[v]','-map','[a]',
            '-c:v','libx264','-preset','veryfast','-crf','12','-threads','5','-pix_fmt','yuv420p',
            '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac',
            '-b:a','256k','-metadata:s:a:0','language=swe','-movie_timescale','88200',
            '-video_track_timescale','24000','-movflags','+faststart',HERE/(name+'.mp4')],check=True)
    print(name,offset,flush=True)

if __name__=='__main__':
    (HERE/'Text').mkdir(exist_ok=True)
    for cut in CUTS:
        export(cut)
    (HERE/'Inlagg.txt').write_text('\n\n'.join(c[-1] for c in CUTS)+'\n')
