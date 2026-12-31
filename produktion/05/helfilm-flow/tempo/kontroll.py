"""Läsbar kontroll av replikordning och exakt vilka pauser som kortats."""
from pathlib import Path
import csv, io, itertools
from schema import (np, read, base, prod, order, original, cache, here,
                    source, cues, stamp, subs, rest, kalltid)
from leverera import name
from export import digest

def table(file, rows):
    buf=io.StringIO()
    csv.writer(buf,delimiter='\t',lineterminator='\n').writerows(rows)
    text=buf.getvalue()
    (cache/file).write_text(text,encoding='utf-8-sig')
    if not (here/file).exists() or (here/file).read_bytes()!=(cache/file).read_bytes():
        (here/file).write_bytes((cache/file).read_bytes())

def verify():
    target=prod/(name+'.mp4')
    assert digest(target)==digest(cache/target.name)
    srt=prod/(name+'.srt')
    assert digest(srt)==digest(cache/'Tempo.srt')
    assert subs(srt)==[tuple(x) for x in cues]
    info=read(name+'.qa.json')
    assert info['rutor']==len(order) and info['storlek']==target.stat().st_size
    stats=read('verifierat.json')
    assert len(stats)==len(cues)==len(original)==89
    lines=[['Nr','Källa in','Källa ut','Tempo in','Tempo ut','Svensk text','Likhet med källa','Likhet med ljudmaster','Ljudkälla']]
    for j,((a0,b0,lines0),(a,b,lines1),checked) in enumerate(zip(original,cues,stats),1):
        take,a0,b0=kalltid(j)
        assert checked[:4]==[j,stamp(a),stamp(b),' '.join(lines1)]
        assert checked[4]>.964 and checked[5]>.985
        lines.append([j,stamp(a0),stamp(b0),*checked[1:4],*[str(x).replace('.',',') for x in checked[4:6]],take])
    pauses=[['Nr','Dela från','Dela till (exkl.)','Ny skarv i Tempo','Dela ruta från','Dela ruta till (exkl.)','Antal rutor','Tid i ms']]
    for j,k in enumerate(np.flatnonzero(np.diff(source)>1),1):
        a,b=source[k]+1,source[k+1]
        assert all(t not in source for t in range(a,b))
        pauses.append([j,stamp(a),stamp(b),stamp(k+1),a,b,b-a,round((b-a)*1000/24)])
    assert sum(line[-2] for line in pauses[1:])==len(base)-len(order)==399
    assert len(pauses)-1==len(rest)==45
    table('Repliker.tsv',lines)
    table('Pauser.tsv',pauses)
    print('Jämförelse sparad för',len(lines)-1,'textblock och',len(rest),'klipp.')
    print('Film',digest(target),'SRT',digest(srt))
if __name__=='__main__':verify()
