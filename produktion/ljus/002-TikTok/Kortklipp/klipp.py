from pathlib import Path
import subprocess as sp
import re, json

here = Path(__file__).resolve().parent
src = here.parents[1] / '002-Balkongen.mp4'
look = json.loads((src.parents[1] / 'character-look.json').read_text())
assert look['default'] == 'polished' and look['emmaNeckShadow']['tracking'] == 'auto'
# Ljusmastern innehåller både text och halsskugga. Bildintervall från noll, slut exkluderat.
cuts = [
 ('002-06-Det-vet-ju-inte-han', [(1659,1880)], 'han behöver ju inte veta hur länge jag stått här'),
 ('002-07-Vill-du-ga', [(420,585)], 'jag när min kompis faktiskt föreslår att vi går hem'),
 ('002-08-Absolut', [(12,104),(2618,2732)], 'när man för en gångs skull har pratat ihop sig'),
]
def stamp(f):
    m,ms=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{ms//1000:02},{ms%1000:03}'
def frame(t):
    h,m,s,ms = map(int,re.split('[:,]',t))
    return round((h*3600+m*60+s+ms/1000)*24)
def export(name, ranges, *, dest=here, hold_tails=None):
    """Håll sista bilden över ett kort inklipp, utan att förkorta repliken."""
    hold_tails = hold_tails or [0] * len(ranges)
    assert len(hold_tails) == len(ranges)
    args,filters,parts,cues=[],[],[],[]
    offset=0
    for i,(a,b) in enumerate(ranges):
        args+=['-ss',f'{a/24:.9f}','-i',str(src)]
        k=b-a
        hold = hold_tails[i]
        assert 0 <= hold < k
        pad = f',tpad=stop_mode=clone:stop={hold}' if hold else ''
        filters.extend([f'[{i}:v]trim=end_frame={k-hold},setpts=PTS-STARTPTS{pad}[v{i}]',
                        f'[{i}:a]atrim=end_sample={2000*k},asetpts=PTS-STARTPTS,afade=t=in:ns=240,afade=t=out:ss={2000*k-240}:ns=240[a{i}]'])
        parts.append(f'[v{i}][a{i}]')
        for block in src.with_suffix('.srt').read_text().strip().split('\n\n'):
            _,time,lines=block.split('\n',2)
            x,y=map(frame,time.split(' --> '))
            if x<b and y>a:
                assert a<=x<y<=b
                cues.append(f'{len(cues)+1}\n{stamp(offset+x-a)} --> {stamp(offset+y-a)}\n{lines}\n')
        offset+=k
    filters.append(''.join(parts)+f'concat=n={len(parts)}:v=1:a=1[v][a]')
    sp.run(['ffmpeg','-loglevel','error','-y',*args,'-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-preset','fast','-crf','15','-colorspace','bt709','-c:a','aac','-b:a','224k','-metadata:s:a:0','language=swe','-movie_timescale','48000','-movflags','+faststart',dest/(name+'.mp4')],check=True)
    (dest/'Text'/(name+'.srt')).write_text('\n'.join(cues))
def covers():
    from PIL import Image, ImageDraw, ImageFont
    import io
    strip = Image.new('RGB',(816,480),'white')
    for j,((name,_,_),f,label) in enumerate(zip(cuts,[198,145,145],['väntar du?','vill du gå?','absolut.'])):
        data=sp.check_output(['ffmpeg','-loglevel','error','-ss',str(f/24),'-i',here/(name+'.mp4'),'-frames:v','1','-vf','crop=846:1504:116:416,scale=1080:1920:flags=lanczos','-f','image2pipe','-c:v','png','-'])
        im=Image.open(io.BytesIO(data)).convert('RGB')
        pen=ImageDraw.Draw(im)
        font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Black.ttf',95)
        a,b,c,d=pen.textbbox((0,0),label,font=font)
        w=(c-a)//2+36
        pen.rounded_rectangle((540-w,1265,540+w,1415),radius=23,fill=(5,5,5))
        pen.text((540-(c+a)//2,1340-(b+d)//2),label,font=font,fill='white')
        im.save(here/'Omslag'/(name[:6]+'.jpg'),quality=96,subsampling=0)
        strip.paste(im.resize((270,480),Image.Resampling.LANCZOS),(273*j,0))
    strip.save(here/'Omslag.jpg',quality=92)

if __name__=='__main__':
    for name,ranges,_ in cuts:
        export(name,ranges)
    (here/'Inlagg.txt').write_text('\n\n'.join(c[2] for c in cuts)+'\n')
    covers()
