"""001 med lugnare spel och 36 bildrutor kortare öppning."""
import re
import subprocess as sp
from edit import ROOT, FPS, RATE, sample, file
from finish import probe, EPISODE

work = ROOT/'renders/001-lugn'
out = ROOT/'produktion'/EPISODE
start = 36
street = 96
duration = (street-start)/FPS

def encode(*args):
    sp.run(['ffmpeg','-v','error','-y',*args],check=True)

def earlier(match):
    h,m,s,ms = map(int,match.groups())
    seconds,ms = divmod(((h*60+m)*60+s)*1000+ms-round(start*1000/FPS),1000)
    assert seconds >= 0
    return f'{seconds//3600:02}:{seconds//60%60:02}:{seconds%60:02},{ms:03}'

def export():
    # Koda bara om gatubilden. Kopiera de färdiga scenerna från korridoren och framåt.
    intro = work/'gata.mp4'
    encode('-ss',str(start/FPS),'-i',ROOT/'renders/tiktok11/0-96.mp4',
           '-an','-c:v','libx264','-preset','fast','-crf','14','-tune','animation',
           '-g','48','-keyint_min','1','-threads','4','-video_track_timescale','12288',intro)
    assert int(probe(intro)[0]['nb_frames'])==street-start
    lines=(work/'lugn.ffconcat').read_text().splitlines()
    assert lines[1].endswith("/0-96.mp4'")
    lines[1:3]=["file 'gata.mp4'",f'duration {duration:.9f}']
    listing=work/'avsnitt.ffconcat'
    listing.write_text('\n'.join(lines)+'\n')
    temp=work/'avsnitt.mp4'
    encode('-f','concat','-safe','0','-i',listing,'-i',ROOT/'renders/tiktok11/Helfilm.wav',
           '-map','0:v:0','-map','1:a:0','-map_metadata','-1',
           '-c:v','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
           '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
           '-video_track_timescale','24000','-movie_timescale','352800',
           '-af',f'atrim=start_sample={sample(start)},asetpts=PTS-STARTPTS,afade=t=in:d=0.055',
           '-c:a','aac','-b:a','256k','-ac','2','-ar',str(RATE),'-metadata:s:a:0','language=swe',
           '-metadata','title='+EPISODE,'-metadata','artist=Hipstermania',
           '-metadata','album=Hipstermania '+EPISODE,'-movflags','+faststart+write_colr',temp)
    v,a=probe(temp)
    n=int(probe(ROOT/'produktion/001-lugn.mp4')[0]['nb_frames'])-start
    assert (int(v['nb_frames']),int(v['duration_ts']),int(a['duration_ts']))==(n,n*1000,sample(n))
    assert float(v['start_time'])==float(a['start_time'])==0
    text=file('Helfilm').with_suffix('.srt').read_text()
    srt=re.sub(r'(\d\d):(\d\d):(\d\d),(\d{3})',earlier,text)
    temp.with_suffix('.srt').write_text(srt)
    print(n,n/FPS,srt.count('-->'),flush=True)
    temp.with_suffix('.srt').replace(out.with_suffix('.srt'))
    temp.replace(out.with_suffix('.mp4'))

if __name__=='__main__':
    export()
