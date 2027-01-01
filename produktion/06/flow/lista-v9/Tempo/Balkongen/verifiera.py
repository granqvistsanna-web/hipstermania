"""Jämför samtliga bild- och ljudpaket med 003 före ansiktsprovet."""
from pathlib import Path
import sys
out=Path(__file__).resolve().parent
src=out.parent/'Gest'
sys.path.insert(0,str(out.parent/'Finjustering'))
import kontroll as qa
qa.src,qa.out=src,out
def hashes(seq):
    return [p['data_hash'] for p in seq]
for name in ['003-Lista.mp4','003-Lista-utan-text.mp4']:
    a,b=[qa.packets(d/name,'v') for d in (src,out)]
    assert len(a)==len(b)==3242
    assert all(p['pts']==512*i and p['duration']==512 for i,p in enumerate(b))
    cuts=[0,58,167,209,251,274,352,415,514,564,587,665,773,896,941,1021,
          1077,1159,1240,1271,1376,1433,1529,1622,1677,1772,1840,1898,1933,
          2019,2062,2131,2147,2184,2194,2254,2331,2374,2461,2512,2536,2593,
          2640,2676,2732,2760,2815,2894,2933,2958,2999,3024,3047,3069,3142,
          3164,3234,3242]
    ingrid={1,3,4,6,8,10,12,13,14,16,17,18,20,22,23,25,27,29,31,32,34,
            36,38,39,41,42,44,46,48,49,50,51,55}
    changed=ingrid | ({53} if '--nytt-sms' in sys.argv else set())
    for i,(start,end) in enumerate(zip(cuts,cuts[1:])):
        assert (a[start:end]!=b[start:end])==(i in changed),(name,i,start,end)
    if name=='003-Lista.mp4':
        if '--nytt-sms' in sys.argv:
            assert hashes(qa.packets(out/'Tva-sms.mp4','v'))==hashes(b[2958:])
        assert hashes(qa.packets(out/'Smakprov.mp4','v'))==hashes(b[:251]+b[2184:2254]+b[2760:2894])
        for clip,start,end in [('Intro',0,251),('Slutet',2815,3242),
                               ('Emma',2640,2760),
                               ('Blick',1159,1271),('Fragan',2461,2536),('High-five',2958,3069)]:
            assert hashes(qa.packets(out/(clip+'.mp4'),'v'))==hashes(b[start:end])
    assert qa.packets(src/name,'a')==qa.packets(out/name,'a')
    print(name,len(b),'bilder, samma ljud och klipp',flush=True)
qa.captions()
print('OK')
