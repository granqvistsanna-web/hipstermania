import json,csv,glob,collections
C=json.load(open('full/time.json'));rows=list(csv.reader(open('full/list.csv'),delimiter=';'))[1:]
shots=collections.defaultdict(list)
for r in rows:
 for j in range(int(r[3]),int(r[4])):shots[j].append(r[10])
starts=sorted({int(r[3]) for r in rows if int(r[3])>=1017})
poses={};cams={};subs={};extra={}
for p in glob.glob('frames/poses-[0-9]*.json'):
 for r in json.load(open(p)):
  if r[0]=='head':poses[r[1],r[2]]=r
  if r[0]=='cam':cams[r[1]]=r[2:6]
  if r[0]=='text':subs[r[1]]=r[3:]
  if r[0] in ('guard','listener','mouth'):extra[r[1],r[0]]=r
mids=[(u+v)//2 for u,v in zip(starts,starts[1:]+[5529])]
if __name__=='__main__':
 print(len(starts),starts[:5]);print([next(r for (i,k),r in extra.items() if k==v) for v in ['guard','listener','mouth']])
 print('missing',[(j,C[j][0]) for j in mids if C[j][0] not in cams])
 print([C[j] for j in (1556,1581,3260,3327,4191,5180,5311,5340)])
 open('full/bgs','w').write(' '.join(str(round(C[j][0])) for j in mids if j<5180))
