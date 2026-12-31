"""Läs varenda kroppstagning ur monteringsloggen. Märk de omvända rörelserna."""
import itertools, json, os, sys, csv
from pathlib import Path
out=Path(sys.argv[1]).resolve();out.mkdir(exist_ok=True,parents=True)
os.chdir(Path(__file__).resolve().parents[1]/'Montage');sys.path.insert(0,str(Path.cwd()))
import numpy as np
from typotempo import N,ms,timeline
from cache import root
import source720
from collections import defaultdict, Counter

use=defaultdict(list)
from poser import read_poses
for q,j,poses in read_poses(out):
 assert timeline[q]==j
 for k,t,r,z,x,y in poses:
  u=source720.rawnumber(k,t)
  use[k,r].append((q,j,t,u,r,z,x,y))
allclips=[]
for (k,role),log in use.items():
 log.sort()
 for id,rows in itertools.groupby(enumerate(log),key=lambda p:p[1][0]-p[0]):
  data=[x[1]for x in rows]
  allclips.append((data[0][0],k,role,data))
with open(out/'Tagningar.csv','w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Tagning','Figur','In','Ut (exkl.)','Första hållpunkt','Sista hållpunkt','Rutor','Från råbild','Till råbild','Steg i råmaterialet','Längsta vilan i bildrutor'])
 for _,k,role,data in sorted(allclips):
  q,j=data[0][:2];z,v=data[-1][:2]
  u=[r[3]for r in data];du=np.diff(u)
  cnt={int(i):int(j)for i,j in Counter(du).items()}
  longs=max([len(list(r))for _,r in itertools.groupby(u)])
  w.writerow([k,role,ms(q),ms(z+1),j,v,len(u),u[0],u[-1],str(cnt),longs])
  if len(cnt)>1 or (cnt and list(cnt)[0]not in (0,-1,1)):print(k,j,v,len(u),u[0],u[-1],cnt,'vila',longs)
