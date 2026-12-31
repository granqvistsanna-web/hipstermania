"""Mux för alla tre klippningarna. Videon kodas en enda gång, även i kortfilmen."""
import argparse, json, subprocess as sp
from pathlib import Path
from edit import WORK, CUTS, RATE,FPS,frames,file,master,sample,segments
from captions import subtitles,write

EPISODE = '001'

# Utdragen följer precis samma bildklocka och stereomix som helfilmen.
EXCERPTS={
    'Kortet':(3510,3965),
    'Pakommen':(3043,3280),
    'Telefonen':(1422,1670),
    'Knackningarna':(2520,2903),
    'Vara':(4692,4869)
}

def probe(path):
    data=sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',path])
    return json.loads(data)['streams']

def selections(cut):
    # Äldre tagningar kan ligga kvar i arbetsmappen. Använd bara
    # klippgränserna från just den här tidslinjen.
    ready={a:(b,WORK/f'{a}-{b}.mp4') for a,b in segments()}
    for a,b in ([EXCERPTS[cut]] if cut in EXCERPTS else CUTS[cut]):
        start=a
        while start<b:
            stop,path=ready[start]
            if not start<stop<=b:raise ValueError(f'Bryt vid {b} i {path}')
            video=probe(path)[0]
            count=master(stop)-master(start)
            assert int(video['nb_frames'])==count,(path,video['nb_frames'],count)
            yield start,stop,path,count
            start=stop

def assemble(cut,preview,sound):
    cues=subtitles()
    wraps={}
    rows=[]
    for a,b,path,count in selections(cut):
        rows.extend([f"file '{path.name}'",f'duration {count/FPS:.9f}'])
        for record in json.loads((WORK/('poses-'+path.stem+'.json')).read_text()):
            if record[0]=='text'and int(record[1])==record[1]:
                wraps[int(record[1])]='\n'.join(record[-1])
    script=WORK/(cut+'.ffconcat')
    script.write_text('ffconcat version 1.0\n'+'\n'.join(rows)+'\n')
    output=(WORK/('Prov-'+cut) if preview else file(cut)).with_suffix('.mp4')
    if cut in EXCERPTS:
        first,last=EXCERPTS[cut]
        count=master(last)-master(first)
        start=sample(master(first)-master(CUTS['Helfilm'][0][0]))
        length=sample(count)
        fades=(f'atrim=start_sample={start}:end_sample={start+length},asetpts=PTS-STARTPTS,'
               f'afade=t=in:ns=360:curve=hsin,afade=t=out:ss={length-5250}:ns=5250:curve=hsin')
        audio=['-i',sound/'Helfilm.wav','-af',fades]
        title='Toalettkön · '+{'Pakommen':'Påkommen','Vara':'Våra'}.get(cut,cut)
        if not preview:output=WORK/(cut+'-full.mp4')
    else:
        count=frames(cut)
        audio=['-i',sound/(cut+'.wav')]
        title=EPISODE if cut=='Helfilm' else 'Toalettkön'
    temp=output.with_suffix('.partial.mp4')
    sp.run(['ffmpeg','-hide_banner','-v','warning','-y','-f','concat','-safe','1','-i',script,
        *audio,'-map','0:v:0','-map','1:a:0','-map_metadata','-1',
        # Sätt samma BT.709-värden i H.264 och MP4. Ta inte med
        # webbläsarens ICC-profil från de tillfälliga JPEG-bilderna.
        '-c:v','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
        '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
        '-video_track_timescale','24000','-movie_timescale','352800',
        '-c:a','aac','-b:a','256k','-ac','2','-ar',str(RATE),'-metadata:s:a:0','language=swe',
        '-metadata','title='+title,'-metadata','artist=Hipstermania','-metadata','album=Hipstermania '+EPISODE,
        '-movflags','+faststart+write_colr',temp],check=True)
    v,a=probe(temp)
    assert int(v['nb_frames'])==count
    assert int(v['duration_ts'])==count*1000,(cut,v['duration_ts'])
    assert abs(float(a['duration'])-count/FPS)<.001
    assert all(v.get(k)=='bt709'for k in ('color_space','color_transfer','color_primaries'))
    if not preview:assert (v['width'],v['height'])==(1080,1920)
    # Ta radbrytningarna från den aktuella filmen även när vi
    # exporterar en enda kortversion.
    if cut in CUTS and not preview:write(cues,wraps,[cut])
    temp.replace(output)
    print(cut,v['width'],v['height'],v['nb_frames'],v['duration'],a['duration'],output.stat().st_size)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--preview',action='store_true')
    ap.add_argument('--sound',type=Path,default=WORK)
    ap.add_argument('cuts',nargs='*')
    args=ap.parse_args()
    for name in args.cuts or CUTS:assemble(name,args.preview,args.sound)
