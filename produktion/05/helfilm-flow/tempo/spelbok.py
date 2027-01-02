"""Gör en lokal, fristående spelbar version av Hipstermanias regirecept."""
from pathlib import Path
import base64, json, os, subprocess, tempfile
here=Path(__file__).resolve().parent
prod=here.parents[2]
docs=prod/'recept'
docs.mkdir(exist_ok=True)
sources={
    'T':('002-TikTok-Tempo-v8-polerad.mp4','002  /  Tempo 8'),
    'A':('001-TikTok-Tempo-v9-polerad.mp4','001  /  Tempo 9')}
# Källrutor, inklusive första och exklusive sista. Tredje talet ger affischbilden.
clips=[('T',0,234,5),('T',966,1078,1035),('T',1171,1287,1225),
       ('T',1356,1690,1514),('T',1760,1913,1851),('T',2262,2349,2272),
       ('T',2299,2539,2470),('T',2538,2955,2741),('T',2955,3189,2975),('T',3349,3445,3414),
       ('A',1080,1248,1122),('A',3744,3918,3795),('A',4378,4501,4464),('A',4832,5065,5038)]
def sec(t):return f'{t/24:.9f}'
def run(*args):
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*args],check=True)
def b64(path):return base64.b64encode(path.read_bytes()).decode('ascii')
def excerpt(tmp,kind,a,b,poster):
    src,label=sources[kind]
    src=tmp.parent/src if (tmp.parent/src).is_file() else prod/src
    if not src.is_file():
        from arkivklipp import archived
        clip=archived(docs/'Hipstermania.html',label,a)
        assert (clip['first'],clip['last'])==(a,b-1)
        return clip
    tag=tmp/f'{kind}-{a}-{b}-{poster}'
    mp4=tag.with_suffix('.mp4')
    jpg=tag.with_suffix('.jpg')
    if not mp4.exists() or src.stat().st_mtime>mp4.stat().st_mtime:
        run('-threads','2','-ss',sec(a),'-i',src,'-t',sec(b-a),'-map','0:v:0','-map','0:a:0',
            '-map_metadata','-1','-vf','scale=468:832:flags=lanczos,setsar=1',
            '-af','afade=t=in:st=0:d=0.006,afade=t=out:st=%.6f:d=0.009'%((b-a)/24-.009),
            '-c:v','libx264','-preset','fast','-threads','2','-crf','20','-g','12','-pix_fmt','yuv420p',
            '-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-color_range','tv',
            '-b:a','112k','-c:a','aac','-ar','48000','-ac','2',
            '-movie_timescale','48000','-movflags','+faststart',mp4)
    if not jpg.exists() or src.stat().st_mtime>jpg.stat().st_mtime:
        run('-threads','2','-ss',sec(poster),'-i',src,'-frames:v','1',
            '-vf','scale=504:896:flags=lanczos','-q:v','2','-update','1',jpg)
    meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',mp4]))['streams']
    assert [s['codec_name'] for s in meta]==['h264','aac']
    assert int(meta[0]['nb_frames'])==b-a and all(abs(float(s['duration'])-(b-a)/24)<.001 for s in meta)
    print(label,a,b,b-a,'rutor',mp4.stat().st_size,flush=True)
    return dict(first=a,last=b-1,label=label,file='../'+src.name,poster=b64(jpg),film=b64(mp4))
def refs(tmp):
    # Små förhandsvisningar. Originalen och Flow-klippet ligger kvar
    # i filmens mapp. Spelboken spelar bara rörelsen, utan provljud.
    base=here/'hallen-flow'
    ref=[]
    for stem in ['H03-Hej','H04-Blicken']:
        out=tmp/(stem+'.jpg')
        run('-i',base/(stem+'.png'),'-vf','scale=360:640:flags=lanczos','-q:v','2','-frames:v','1','-update','1',out)
        ref.append(b64(out))
    out=tmp/'hallen.mp4'
    run('-i',base/'F12-Hallen-omtag.mp4','-map','0:v:0','-an','-vf','scale=360:640:flags=lanczos,setsar=1',
        '-threads','2','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',out)
    return ref+[b64(out)]
def pack(d):
    tmp=d/'exempel'
    tmp.mkdir(exist_ok=True)
    media=[excerpt(tmp,*part) for part in clips]
    # Hela filmerna är bildreferenser. De inbäddade klippen har äldre tidskoder.
    for clip in media:
        if clip['label'].startswith('001'):
            clip['file']='../ljus/001-Toalettkon-v16.mp4'
        else:
            clip['file']='../ljus/002-Balkongen.mp4'
    return media
if __name__=='__main__':
    with tempfile.TemporaryDirectory(prefix='HM-recept-') as name:
        d=Path(os.environ.get('D') or name)
        media=pack(d)
        with (here/'spelbok.html').open(encoding='utf-8') as template:
            payload=dict(media=media,hall=refs(d),look=b64(docs/'Ljus-001-003.jpg'),
                neck=b64(docs/'Emma-halsskugga.png'),p001=(docs/'001-prompt.txt').read_text(encoding='utf-8').strip(),
                p002=(docs/'002-pauser.txt').read_text(encoding='utf-8').strip(),
                mall=(docs/'grundprompt.txt').read_text(encoding='utf-8').strip())
            html=template.read()
            assert html.count('@@FILMER@@')==1
            html=html.replace('@@FILMER@@',json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
            dest=(d if os.environ.get('D') else docs)/'Hipstermania.html'
            dest.write_text(html,encoding='utf-8')
            print(dest,dest.stat().st_size,'byte')
