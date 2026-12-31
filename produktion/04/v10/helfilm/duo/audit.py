"""Measure runtime changes against the prior cut, keeping contact and framing checks separate."""
from build import here,work,motion
from importlib.util import spec_from_file_location,module_from_spec
from collections import Counter
import json,math
spec=spec_from_file_location('ica_checks',here.parent/'ica/audit.py')
checks=module_from_spec(spec);spec.loader.exec_module(checks)
def load(folder,prefix):
    def read(a,b):
        files=list(folder.glob(f'{prefix}-{a}-{b}-*.json'))
        assert files,(a,b)
        return sum([json.loads(f.read_text()) for f in files],[])
    data=read(0,5377)
    if folder!=work and (folder/'picture.txt').exists():
        for record in (folder/'picture.txt').read_text().splitlines():
            if record.startswith("file 'film-"):
                a,b=map(int,record[11:-5].split('-'))
                data=[d for d in data if not a<=d[0]<b]+read(a,b)
    return sorted(data,key=lambda d:d[0])
def check():
    checks.run()
    original=load(work.parent/'ica10','rig')
    rig=load(work,'rig')
    poses=load(work,'poses')
    faces={(n,r):values for n,r,k,*values in poses if k in ['point','peace','wave']}
    assert all(all(math.isfinite(x) for x in v[2:]) for v in faces.values())
    fingers={(n,r) for n,r,k,*_ in poses if k in ['talk','palm']}
    print('Character-frames',Counter(r for _,r in faces),'free hands',Counter(r for _,r in fingers))
    cuts=motion.cuts
    coverage=[]
    for a,b in zip(cuts,cuts[1:]):
        coverage.append([a,b,*[sum((n,r) in faces for n in range(a,b)) for r in 'EI'],sum((n,r) in fingers for n in range(a,b) for r in 'EI')])
    print('Shots with new face keys',sum(bool(m+n)for a,b,m,n,h in coverage),'/',len(coverage))
    print('Shots without new face keys',[(a,b)for a,b,m,n,h in coverage if not m+n])
    def targets(rows):
        return {(n,r,d,k):[x,y] for n,r,d,k,sx,sy,ex,ey,x,y,*_ in rows if k in ('can','card','knock')}
    a,b=targets(original),targets(rig)
    assert a.keys()==b.keys()
    for kind in ['can','card','knock']:
        displacements=[(round(math.dist(a[i],v),4),i[0]) for i,v in b.items() if i[3]==kind]
        print(kind,'max change from prior cut',max(displacements),'in',len(displacements),'poses')
        assert max(displacements)[0] < .01, kind
    art=[]
    for kind in ['rest','talk']:
        last={}
        for n,r,d,k,sx,sy,ex,ey,x,y,ax,_ in rig:
            if k!=kind:continue
            u,l=math.dist((ex,ey),(sx,sy)),math.dist((x,y),(ex,ey))
            diff=last.get((r,d))
            if diff and diff[0]==n-1 and n not in cuts and ((n,r) in fingers or (n-1,r) in fingers):
                art.append([n,r,k,round(abs((ax-diff[1]+180)%360-180),3),round(u,2),round(l,2)])
            last[r,d]=(n,ax)
    print('New gestures, largest angular steps:',sorted(art,key=lambda x:-x[3])[:8])
    print('New gestures, shortest forearms:',sorted(art,key=lambda x:x[5])[:5])
    (work/'coverage.json').write_text(json.dumps(coverage))
if __name__=='__main__':check()
