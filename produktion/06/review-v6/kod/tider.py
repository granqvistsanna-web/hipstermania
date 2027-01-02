from pathlib import Path
lines=(Path(__file__).resolve().parents[1]/'text.txt').read_text().splitlines()
rows=[line.split(' ',3) for line in lines]
frames=[round(float(row[0])*24) for row in rows]
length=frames[-1]
assert all(a<b for a,b in zip(frames,frames[1:]))
def new(n):return n
def source(n):return n
