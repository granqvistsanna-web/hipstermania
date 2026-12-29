"""Beräkna huvudrörelse och eftersläpning oberoende av renderingsordning."""
import json, math
from pathlib import Path
w=Path(__file__).resolve().parents[4]/'renders'
raw=json.loads((w/'polish9/pose.json').read_text())
clock=[row[1] for row in json.loads((w/'regi9/tider.json').read_text())]
assert len(raw)==len(clock)==6147
curves=[{} for _ in raw]
cuts={2722,3208,3261,4286,4304,4365,4924,4945,5707,5730,5751,5790}
def segment(role,i):
    a=raw[i-1].get(role)
    b=raw[i].get(role)
    return (a and b and i not in cuts and abs(clock[i-1]-clock[i])<5
            and abs(a['x']-b['x'])<32 and abs(a['y']-b['y'])<23)

def bound(t,r):
    return min(r,max(-r,t))

def take(role,lo,hi):
    def get(i):
        return raw[min(hi-1,max(lo,i))][role]
    ring=speed=tuft=0
    for i in range(lo,hi):
        p=get(i)
        def smooth(k,weights):
            return sum(get(i+d)[k]*weights[abs(d)] for d in range(1-len(weights),len(weights)))/(2*sum(weights)-weights[0])
        # Behåll anslaget i knackningarna och kväljningen. Inga ändringar i
        # handkontakter, munformer, blinkningar eller kroppens fästpunkter.
        action=2174<=i<=2210 or 2860<=i<=2885 or 3009<=i<=3045 or 3305<=i<=3333
        turn=[8,5,2,.5] if not action else [8,2]
        shape=[9,4,1] if not action else [12,1]
        q={k:smooth(k,turn) for k in ('yaw','headX')}
        q.update({k:smooth(k,shape) for k in ('angle','nod')})
        q.update({k:smooth(k,[6,2]) for k in ('look','down')})
        # Fart relativt nacken. Fasta gränser hindrar att slingorna når ögat.
        def delta(k,d):
            return p[k]-get(i-d)[k]
        def velocity(d):
            return (10*delta('yaw',d)+.34*delta('angle',d)+.23*delta('roll',d)+.12*delta('x',d))
        lag=velocity(3)
        tuft=.6*tuft+.4*bound(1.4*lag,6)
        q['tuft']=tuft
        q['drag']=bound(p.get('drag',0)-.86*lag,10)
        speed=.73*speed-.205*ring+.028*bound(velocity(1),4)
        ring=bound(ring+speed,.46)
        q['ring']=bound(ring-.012*(p['angle']+p['roll']),.53)
        assert all(math.isfinite(x) for x in q.values())
        curves[i][role]={k:round(v,5) for k,v in q.items()}

for role in ('E','I'):
    lo=0
    while lo<len(raw):
        hi=lo+1
        if role in raw[lo]:
            while hi<len(raw) and segment(role,hi):hi+=1
            take(role,lo,hi)
        lo=hi
(w/'polish9/kurvor.json').write_text(json.dumps(curves,separators=(',',':')))
