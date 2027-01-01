"""Jämför samtliga bild- och ljudpaket med versionen före de två gesterna."""
from pathlib import Path
import sys
out=Path(__file__).resolve().parent
src=out.parent/'Kvallslys'
sys.path.insert(0,str(out.parent/'Finjustering'))
import kontroll as qa
qa.src,qa.out=src,out
def hashes(seq):
    return [p['data_hash'] for p in seq]
for name in ['003-Lista.mp4','003-Lista-utan-text.mp4']:
    a,b=[qa.packets(d/name,'v') for d in (src,out)]
    assert len(a)==len(b)==3242
    assert all(p['pts']==512*i and p['duration']==512 for i,p in enumerate(b))
    for start,end in [(0,2676),(2732,2958),(3047,3242)]:
        assert a[start:end]==b[start:end],(name,start,end)
    if name=='003-Lista.mp4':
        for clip,start,end in [('Intro',0,251),('Slutet',2815,3242),
                               ('Emma',2640,2760),('High-five',2958,3069)]:
            assert hashes(qa.packets(out/(clip+'.mp4'),'v'))==hashes(b[start:end])
    assert qa.packets(src/name,'a')==qa.packets(out/name,'a')
    print(name,len(b),'bilder, samma ljud och klipp',flush=True)
qa.captions()
print('OK')
