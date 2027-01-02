"""Granska bildtider, AAC-paket, SRT och utdrag efter export."""
import subprocess as sp
import json
from skugga import HERE, PROD, FILMS, CUTS
from utdrag import src, dst, intervals

def probe(file, stream, hashes):
    args = ['ffprobe','-v','error','-select_streams',stream,'-show_entries',
            'stream=time_base,duration_ts,width,height,color_space:packet=pts,duration,data_hash',
            '-of','json']
    if hashes:
        args += ['-show_data_hash','SHA256']
    info = json.loads(sp.check_output(args + [file]))
    return info['streams'][0], sorted((p['pts'],p.get('duration'),p.get('data_hash')) for p in info['packets'])


def check(before, after, master=None, count=None):
    v, times = probe(before, 'v', False)
    vv, pictures = probe(after, 'v', True)
    assert v == vv and times == [(t,d,None) for t,d,_ in pictures], (after,v,vv,len(times),len(pictures))
    # Sista AAC-paketets utfyllnad kan anges som discard_padding i MP4.
    # Kräv samma spårlängd, pakettider, kodade data och avkodade ljudprov.
    def audio(path):
        meta, packets = probe(path, 'a', True)
        pcm = sp.check_output(['ffmpeg','-v','error','-i',path,'-map','0:a',
                               '-c:a','pcm_f32le','-f','hash','-'])
        return meta, [(t,h) for t,_,h in packets], pcm
    assert audio(before) == audio(after), ('AAC',after)
    if master is not None:
        assert len(pictures) == count
        assert [p[2] for p in pictures] == master, ('Bild',after)
    else:
        if 'utan-text' not in before.name:
            assert before.with_suffix('.srt').read_bytes() == after.with_suffix('.srt').read_bytes()
    print(after.name,len(pictures),'OK',flush=True)
    return [p[2] for p in pictures]


if __name__ == '__main__':
    check(PROD/'001-TikTok-Tempo-v16-polerad.mp4', HERE/'001-Toalettkon-v16.mp4')
    # Tempo 19–21 delar klippgränser. Alla sju utdrag måste tillhöra samma helfilm.
    versions = [19,20,21]
    masters = {v: check(PROD/f'001-TikTok-Tempo-v{v}-polerad.mp4',
                        HERE/f'001-Toalettkon-v{v}.mp4') for v in versions}
    lista = check(src/'003-Lista.mp4',dst/'003-Lista.mp4')
    check(src/'003-Lista-utan-text.mp4',dst/'003-Lista-utan-text.mp4')
    for title,a,n in intervals:
        check(src/(title+'.mp4'),dst/(title+'.mp4'),lista[a:a+n],n)
    for i in [2,1]:
        version,name,count,_ = FILMS[i]
        if i==2:
            film = check(PROD/f'{i:03}-TikTok-Tempo-v{version}-polerad.mp4', HERE/f'{i:03}-{name}.mp4')
        folder = HERE/f'{i:03}-TikTok'
        originals = sorted((PROD/'002-TikTok-v14' if i==2 else folder).glob(f'{i:03}-*.mp4'))
        cuts = CUTS[i]
        assert len(originals) == len(cuts)+1
        for source,a,b in zip(originals,[0]+cuts,cuts+[count]):
            if i==1:
                # Ljudet för 001 är en separat mobilmix i varje utdrag.
                meta, packets = probe(source,'v',True)
                versions = [v for v in versions if [h for _,_,h in packets] == masters[v][a:b]]
                assert versions, source
                assert len(packets)==b-a and meta['time_base']=='1/24000'
                assert [t for t,_,_ in packets]==list(range(0,(b-a)*1000,1000))
                audio,_ = probe(source,'a',False)
                assert abs(audio['duration_ts']-(b-a)*44100/24)<=1
                assert (folder/'Text'/(source.stem+'.srt')).is_file()
                print(source.name,b-a,'OK',flush=True)
            else:
                check(source,folder/source.name,film[a:b],b-a)
                subtitle = 'Text/'+source.stem+'.srt'
                assert (source.parent/subtitle).read_bytes() == (folder/subtitle).read_bytes()
