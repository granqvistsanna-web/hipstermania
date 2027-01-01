"""Kontrollera klipp, ljud, text och de tagningar som ska vara orörda."""
from pathlib import Path
import sys
out=Path(__file__).resolve().parent
src=out.parent/'Andning'
sys.path.insert(0,str(out.parent/'Finjustering'))
import kontroll as qa
qa.src,qa.out=src,out
for name in ['003-Lista.mp4','003-Lista-utan-text.mp4']:
    a,b=[qa.packets(d/name,'v') for d in (src,out)]
    assert len(a)==len(b)==3242
    assert all(p['pts']==512*i and p['duration']==512 for i,p in enumerate(b))
    for start,end in [(0,58),(1376,1433),(2536,2593),(2676,2732),(3069,3142),(3234,3242)]:
        assert a[start:end]==b[start:end],(name,start,end)
    if name=='003-Lista.mp4':
        assert qa.packets(out/'Intro.mp4','v')==b[:251]
        assert [p['data_hash'] for p in qa.packets(out/'Slutet.mp4','v')]==[p['data_hash'] for p in b[2815:]]
        sample=b[:251]+b[2184:2254]+b[2760:2894]
        assert [p['data_hash'] for p in qa.packets(out/'Smakprov.mp4','v')]==[p['data_hash'] for p in sample]
    assert qa.packets(src/name,'a')==qa.packets(out/name,'a')
    print(name,len(b),'bilder, samma ljud och klipp',flush=True)
qa.captions()
print('OK')
