import json
from pathlib import Path
w=Path(__file__).resolve().parents[5]/'renders/faces04'
poses=json.loads((w/'pose.json').read_text())
timeline=json.loads((w/'tider.json').read_text())
turns=[]
for i,row in enumerate(poses):
 record={}
 for role,p in row.items():
  # Ease only the head's orientation. A voice, a blink or a contact stays on its frame.
  if not p:continue
  group=[]
  for j in range(max(0,i-3),min(len(poses),i+4)):
   q=poses[j].get(role)
   if q and abs(q[8]-p[8])<32 and abs(q[9]-p[9])<28 and abs(timeline[i][0]-timeline[j][0])<12:
    group.append((q,[8,6,3,1][abs(j-i)]))
  def mean(k):return sum(r[k]*wt for r,wt in group)/sum(wt for r,wt in group)
  record[role]=[round(mean(0),5),round(.5*p[5]+.5*mean(5),5)]
 turns.append(record)
(w/'turns.json').write_text(json.dumps(turns))
