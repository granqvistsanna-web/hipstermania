"""Läs in de faktiska teckenlagren och ansiktena som finns i B5-prov. Inga ändringar i originalen."""
import json,concurrent.futures as cf,hashlib
from pathlib import Path
q=Path(__file__).resolve().parents[1]
src=q.parents[1]/'kod/prov'
files=[src/'spel.json',*sorted(src.glob('t[0-9]*.png')),*sorted((src/'ansikten').glob('*.bin'))]
def hash1(p):return hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(Path('../..')/p.relative_to(q.parents[1]))+'\n'
with cf.ThreadPoolExecutor(5) as pool, (q/'kontroll/b5-v00.sha256').open('x') as out:
 for line in pool.map(hash1,files):out.write(line)
print(len(files))
