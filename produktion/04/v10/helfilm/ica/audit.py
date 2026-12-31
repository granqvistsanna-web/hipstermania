"""Measure projected bones, grip direction and elbow speed in every rendered pose."""
import json, math, sys
from pathlib import Path
from collections import defaultdict
from build import work,motion
def read(a,b):
    files=list(work.glob(f'rig-{a}-{b}-*.json'))
    assert files,(a,b)
    return sum([json.loads(f.read_text()) for f in files],[])
def run():
    data=read(0,5377)
    if '--retake' in sys.argv:
        for record in (work/'picture.txt').read_text().splitlines():
            if record.startswith("file 'film-"):
                a,b=map(int,record[11:-5].split('-'))
                data=[d for d in data if not a<=d[0]<b]+read(a,b)
    assert len(data)>6000
    cards={n for n,r,d,k,*v in data if k=='card'}
    beer={n for n,r,d,k,*v in data if k=='can' and r=='I' and 3496<=n<3700}
    assert cards.issuperset(range(3646,3700)) and beer.issuperset(range(3496,3700))
    for n,r,d,k,*v in data:
        if k=='card': assert (r,d)==('I',-1),(n,r,d)
        if k=='can' and r=='I' and 3496<=n<3700: assert d==1,(n,r,d)
    print('Right hand on ICA',len(cards),'frames. Left hand on beer or releasing',len(beer))
    last={}
    stats=defaultdict(list)
    for n,r,d,k,sx,sy,ex,ey,x,y,ax,delta in sorted(data,key=lambda d:d[0]):
        L=math.hypot(sx-ex,sy-ey)
        F=math.hypot(ex-x,ey-y)
        assert all(map(math.isfinite,(L,F,ax)))
        previous=last.get((r,d))
        speed=turn=0
        if previous and previous[0]==n-1 and n not in motion.cuts:
            speed=math.hypot(ex-previous[1],ey-previous[2])
            turn=abs((ax-previous[3]+180)%360-180)
        last[r,d]=(n,ex,ey,ax)
        stats[k].append((n,r,d,L,F,abs(delta or 0),speed,turn))
    print(len(data),'poses')
    for k,items in sorted(stats.items()):
        print(k,len(items))
        for j,test in [(3,lambda v:v>97),(4,lambda v:v<24 or v>92),(5,lambda v:v>55),(6,lambda v:v>25),(7,lambda v:v>40)]:
            flags=[it for it in items if test(it[j])]
            if flags:
                print(['','','','upper','forearm','palm','travel','rotation'][j],len(flags),
                    [(u[0],u[1],u[2],round(u[j],1)) for u in sorted(flags,key=lambda it:-abs(it[j]-60) if j==4 else -it[j])[:6]])
    for name in ['card','can']:
        x=[v for v in stats[name] if v[0]>=3700 and v[0]<4322]
        print(name,'door',len(x),'min lengths',min(v[3] for v in x),min(v[4] for v in x),'max deviation',max(v[5] for v in x))
if __name__=='__main__':run()
