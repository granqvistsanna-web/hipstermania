import json,csv,glob,collections
C=json.load(open('full/time.json'));rows=list(csv.reader(open('full/list.csv'),delimiter=';'))[1:]
shots=collections.defaultdict(list)
for r in rows:
 for j in range(int(r[3]),int(r[4])):shots[j].append(r[10])
starts=sorted({int(r[3]) for r in rows if int(r[3])>=1017})

p,c,s,x=json.load(open('full/poses.json'))
poses={(r[1],r[2]):r for r in p}
cams={float(i):v for i,v in c.items()}
subs={float(i):v for i,v in s.items()}
extra={(r[1],r[0]):r for r in x}
