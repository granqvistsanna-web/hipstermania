from pathlib import Path
lines=(Path(__file__).resolve().parents[1]/'text.txt').read_text().splitlines()
rows=[line.split(' ',3) for line in lines]
frames=[round(float(row[0])*24) for row in rows]
length=frames[-1]
assert all(a<b for a,b in zip(frames,frames[1:]))

# Ny inspelning av Emma 11. Övriga tagningar och ansiktsmarkeringar följer v9.
begin=round(75.54*24)
resume=round(82.13*24)
extra=13*24
assert length==3324+extra
def new(n):return n+extra if n>=resume else n
def source(n):
 if n<begin:return n
 if n<resume+extra:return begin+(n-begin)*(resume-begin)//(resume+extra-begin)
 return n-extra
