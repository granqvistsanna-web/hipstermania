"""Frys en separat läsande kopia av renderaren. Mata alla skrivningar genom QA."""
from pathlib import Path
src=Path(__file__).resolve().parents[1]/'kallor/v00'
d=src.parents[1]/'kod/bas'
d.mkdir(exist_ok=True)
def write(name,s):
 f=d/name
 assert f.resolve().parent==d
 f.write_text(s)
def read(n):return (src/n).read_text()
s=read('byggregi.py')
s=s[:s.index('root=')]+"""QA=Path(__file__).resolve().parents[2]
root=QA/'kallor/v00'
katalog=QA.parents[1]/'kod'
"""+s[s.index('os.environ.update'):]
s=s.replace("sys.path.insert(0,str(root.parents[1]/'kod'))","sys.path.insert(0,str(Path(__file__).resolve().parent))")
s=s.replace("dst=root/'montage'\ndst.mkdir(exist_ok=True)","dst=QA/'prov'")
s=s[:s.index('# Tre olika')]+s[s.index('def matrix'):]
s=s[:s.index('@lru_cache(1)\ndef idlebase')]+s[s.index('# Flytta bara'):]
s=s[:s.index('# Håll första')]+s[s.index('@lru_cache(1)\ndef setupc'):]
s=s.replace('{j:a for j,a in read(\'C\') if j in js}','{}')
s=s[:s.index('def correction')]+"""def frame(n,k,t):
 if n==0 and k<60:
  pic=v.still(0).copy();dog(pic,k)
  return v.weather(pic,0,k,t)
 return v.draw(n or -1,k,t)
"""
write('byggregi.py',s)
s=read('omtag.py').split('def film():')[0]
s=s.replace('from matny import measure','').replace(' from sparny import transforms\n','')
s=s.replace("root/'kontroll'","root/'matning'").replace(' if not p.exists():np.save(p,transforms(code))',' assert p.is_file()').replace(' if not q.exists():np.save(q,measure(code))',' assert q.is_file()')
write('omtag.py',s)
s=read('bygg.py').split('def rain(')[0]
s=s.replace('here=Path(__file__).resolve().parent',"here=Path(__file__).resolve().parents[4]/'kod'").replace('cache.mkdir(exist_ok=True)','assert cache.exists()')
s+="\noption=int(os.environ.get('PLATS','2'))\n"
write('bygg.py',s)
write('kur.py',read('kur.py'))
write('spel004.py',read('spel004.py'))
s=read('manus.py').replace('os.chdir(Path(__file__).resolve().parents[1])','os.chdir(Path(__file__).resolve().parents[4])')
write('manus.py',s)
write('provb2.py',read('provb2.py').split('def stamp')[0])
s=read('vader.py').split('def proofs')[0].replace("(dest/'rutor').mkdir(exist_ok=True,parents=True)","")
write('vader.py',s)
print('Läsning',src,'Kod',d,'Utdata',src.parents[1]/'prov',sep='\n')
