"""Bygg srt och kontrollera att samtliga repliker har ljud från rätt roll."""
from tider import *
from pathlib import Path
import re, json,sys
base=Path(__file__).resolve().parents[1]
def clock(frame):
 t=round(frame*1000/24)
 return f'{t//3600000:02}:{t//60000%60:02}:{t//1000%60:02},{t%1000:03}'
mouths=json.loads((Path(sys.argv[1])/'mun.json').read_text())
srt=[]
cues=[]
for row,start,stop in zip(rows,frames,frames[1:]):
 if len(row)<4:continue
 who=row[2]
 line=row[3].replace('|','\n')
 srt.append(f'{len(srt)+1}\n{clock(start)} --> {clock(stop)}\n{line}\n')
 cues.extend((who,w,start,stop) for w in line.split())
(base/'003-Lista.srt').write_text('\n'.join(srt))
takes=re.findall('^(EMMA|INGRID)\n(.+)$',(base/'manus-v8.txt').read_text(),re.M)
assert len(takes)==38
count={'E':0,'I':0}
report=[]
for name,dialog in takes:
 who=name[0]
 count[who]+=1
 n=len(dialog.split());chunk,cues=cues[:n],cues[n:]
 assert all(who==c[0] for c in chunk) and dialog==' '.join(c[1] for c in chunk)
 start,stop=chunk[0][2],chunk[-1][-1]
 hits=sum(mouths[int(who=='I')].get(str(i),'-')!='-' for i in range(start,stop))
 assert hits>=3,(who,dialog,hits)
 report.append(f'{who}{count[who]:02}  {clock(start)}  {hits:3}  {dialog}')
assert not cues
print(count,len(srt))
(Path(sys.argv[1])/'repliker.txt').write_text('\n'.join(report))
