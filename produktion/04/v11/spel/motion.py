from pathlib import Path
import math,json,collections,numpy as np
w=Path('renders/spel11')
s=Path('produktion/04/v10/helfilm/finish/motion.py').read_text()
cuts=eval(s.split('cuts=')[1].split('def analyze')[0].strip(),{'N':5377})+[4038,4058,3646,3700]
def logs(path,prefix):
 by={}
 for p in path.glob('rig-0-'+prefix+'-*.json'):
  for r in json.loads(p.read_text()):by[tuple(r[:3])]=r
 return by
old=logs(w.parent/'v11','5371')
new=logs(w,'5517')
assert new
t=json.load(open(w/'tid.json'))
figs=collections.defaultdict(list)
for i,((n,*_),(k,*_)) in enumerate(zip(t,t[1:])):
 if any(n<c<=k for c in cuts) or not n<k<n+5:continue
 for role in 'EI':
  for d in [-1,1]:
   key=(n,role,d);nxt=(k,role,d)
   if not all(key in x and nxt in x for x in [old,new]):continue
   for m,l in [(6,'elbow'),(8,'hand'),(10,'turn')]:
    def step(data):
     a=data[key];b=data[nxt]
     return abs((a[m]-b[m]+180)%360-180) if m==10 else math.dist(a[m:m+2],b[m:m+2])
    if not 3646<=n<3700:figs[l].append((round(step(new),2),round(step(old),2),i,n,role,d,new[key][3]))
for l,rows in figs.items():
 seen=[]
 for r in sorted(rows,reverse=True):
  if any(abs(q[2]-r[2])<16 for q in seen):continue
  seen.append(r)
 print(l,'max',seen[:7])
 xx=np.array([r[:2]for r in rows])
 print('motion new/old',xx.sum(axis=0).round(),'outliers',np.sum(xx>20,axis=0))
for region in [(940,972),(1938,1956),(2034,2103),(2370,2401),(2654,2748),(2938,2970),(2971,3296),(4689,4763)]:
 print(region,'joint peaks new/old',*[np.max(np.array([r[:2]for r in rows if region[0]<=r[3]<region[1]]),axis=0) for l,rows in figs.items()])
h=[r for p in w.glob('head-0-5517-*.json')for r in json.loads(p.read_text())]
for who in 'EI':
 a=np.array([r[3:11]for r in h if r[2]==who and not 3242<=r[0]<3280],float)
 print(who,'RMS angle/nod/headX/roll before - after:',np.sqrt(np.mean(a*a,axis=0)).round(2))
eyes=[(f,role,look,down,lid) for f,n,role,*_,look,down,lid in h if 3255<=f<=3269]
print('gaze',len(eyes))
assert len(eyes)==30 and all((look>.8 and down<0 if role=='E' else look<-.8 and down>0) and lid<.1 for _,role,look,down,lid in eyes)
