"""Omklippning av Dela. Intervall i omtagets bildnummer, exklusive sista rutan.
Varje ruta i nya filmen har en enda motsvarighet i den gamla. Ingen tidsstretch.
"""
from pathlib import Path
import json, os, re, sys, itertools
import numpy as np
here=Path(__file__).resolve().parent
prod=here.parents[2]
sys.path.insert(0,str(here.parent/'dela'))
from klipp import v5, playlist, cache, read

# Lyssna först. Klipp vid en ny blick, en motbild eller ett ljud i rummet.
# Behåll utrymme för läsning av sms, de två citationstecknen och tystnaden
# efter ”Vad skickade du då?”. Exakt samma ord ligger kvar i samma ordning.
rest=[
 (148,153),(174,192),                   # direkt till Ingrids nick och Emmas invändning
 (326,329),(414,418),(442,448),(486,488),
 (513,517),(571,577),
 (645,653),(696,702),(724,728),         # trygg här? → Vill du gå? → Nä
 (836,848),(937,945),(1054,1074),       # imitation och andning
 (1275,1288),(1319,1324),(1386,1391),  # hallen
 (1452,1463),(1518,1526),(1571,1579),(1603,1614),
 (1708,1712),(1737,1749),(1821,1847), # elvan, en askning, sedan direkt till fotot
 (1943,1949),(2003,2007),(2058,2074), # Ingrids tvärsäkra svar
 (2163,2169),(2232,2236),(2273,2278),(2312,2321),
 (2486,2492),(2514,2524),(2697,2701),
 (3114,3145),(3205,3237),          # ”Ja.”, vändning, handen på glaset, dörren
 (3324,3337),(3405,3412),             # plinget bryter blicken
 (3578,3584),(3606,3614),(3663,3679),
 (3816,3824),(3841,3846),(3875,3880),
 (3921,3927)
]

# Separata delar för långa scener. Andra siffran är alltid scen i grundriggen.
units={
  6:[(6,733,947),(61,947,1207),(62,1207,1391)],
  12:[(12,1948,2144),(121,2144,2321)],
  15:[(15,2728,2876),(151,2876,3120)]
}
base=[i for _,_,a,b in playlist('Balkongen') for i in range(a,b)]
assert len(base)==3919
lookup={i:t for t,i in enumerate(base)}
omit=set(i for a,b in rest for i in range(a,b))
order=[f for f in base if f not in omit]
out={f:t for t,f in enumerate(order)}
source=[lookup[f] for f in order]
def clk(s):
    h,m,s,ms=map(int,re.split('[:,]',s))
    return round(24*(3600*h+60*m+s+.001*ms))
def stamp(n):
    v=round(n*1000/24)
    return f'{v//3600000:02}:{v//60000%60:02}:{v//1000%60:02},{v%1000:03}'
def subs(path):
    ans=[]
    for j,block in enumerate(path.read_text().strip().split('\n\n'),1):
        num,clock,*lines=block.splitlines()
        a,b=map(clk,clock.split(' --> '))
        assert int(num)==j and a<b and 1<=len(lines)<=2
        ans.append((a,b,lines))
    return ans
original=subs(prod/'002-TikTok-Dela.srt')
assert len(original)==89
cues=[]
for number,(a,b,lines) in enumerate(original,1):
    ids=[out[base[i]] for i in range(a,b) if base[i] in out]
    assert ids and len(ids)>=12,(number,a,b,ids)
    assert ids==list(range(ids[0],ids[-1]+1)),number
    cues.append([ids[0],ids[-1]+1,lines])
assert all(b<=d for (_,b,_),(d,_,_) in zip(cues,cues[1:]))
def segments():
    for k,n,a,b in playlist('Balkongen'):
        for idx,start,stop in units.get(k,[(k,a,b)]):
            frames=[out[i] for i in range(start,stop) if i in out]
            assert frames and frames==list(range(frames[0],frames[-1]+1))
            yield [idx,n,frames[0],frames[-1]+1]
parts=list(segments())
assert [j for k,n,a,b in parts for j in range(a,b)]==list(range(len(order)))
def write():
    (cache/'tempo.json').write_text(json.dumps(dict(order=order,source=source,parts=parts,cues=cues),ensure_ascii=False))
    (cache/'Tempo.srt').write_text(''.join(f'{num}\n{stamp(a)} --> {stamp(b)}\n'+'\n'.join(lines)+'\n\n' for num,(a,b,lines) in enumerate(cues,1)))
    print('Dela',len(base),'Tempo',len(order),'rutor',round(len(order)/24,3),'sekunder',len(cues),'textblock')
    for k,n,a,b in parts:print(k,n,a,b,order[a],order[b-1],round(a/24,3))
if __name__=='__main__':write()
