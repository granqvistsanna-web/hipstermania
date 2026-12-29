"""Samla varje taltur en gång. Ljudet kommer från den färdiga stereomixen."""
import json,subprocess as sp,wave,html
from pathlib import Path
import numpy as np
base=Path(__file__).resolve().parent
D=base/'tajt'
W=base.parents[3]/'renders/helfilm10/tajt'
subs=json.loads((W/'text.json').read_text())
with wave.open(str(W/'mix.wav')) as w:
 sr=w.getframerate()
 mix=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)
assert sr==44100 and len(subs)==90
groups=[
 ('Emma','Emma-1','Emma 1',[2,4,6,(8,11),13,15,18,(19,20),(22,23),24,25,(27,29),(32,33),(34,35),36,38,43,45,(46,47),(49,52),55,62,69,73,77,80,(82,83),85,88,89]),
 ('Ingrid','Ingrid-Emma-2','Emma 2',[1,3,5,7,12,14,(16,17),21,26,(30,31),37,39,40,(41,42),44,48,53,54,56,(58,59),61,(63,65),75,78,87,90]),
 ('Övriga','Ovriga','Elin 1, Liam och Vakten 1',[57,60,(66,68),(70,71),72,74,76,79,81,84,86])]
names={57:('Tjejen med kortet','Elin 1'),60:('Killen med glasögon','Liam')}
notes={61:'Kontrollera uttalet av mansplaining',76:'Provisoriskt klipp',77:'Provisoriskt klipp'}
def clock(f):return f'{f//1440:02}:{f//24%60:02}'
def n(f):return round(f*sr/24)
used=[];sections=[];plain=[];index=[]
for j,(role,file,voice,items) in enumerate(groups,1):
 samples=[np.zeros((8820,2),dtype='<i2')]
 name=f'{j:02}-{file}.mp3'
 title=f'{role} · {voice}'
 plain.append(f'{title}\n')
 buttons=[]
 for m,num in enumerate(items,1):
  a,b=num if isinstance(num,tuple)else(num,num)
  used.extend(range(a,b+1))
  r,v=(role,voice)if j!=3 else names.get(a,('Ordningsvakten','Vakten 1'))
  first,last=subs[a-1][0],subs[b-1][1]
  sentence=' '.join(s[2] for s in subs[a-1:b])
  lead=min(3,first-(subs[a-2][1] if a>1 else 0))
  tail=min(4,(subs[b][0]if b<len(subs)else last+4)-last)
  x=mix[n(first-lead):n(last+tail)].copy()
  for block in (x[:200],x[-200:][::-1]):
   block[:]=np.rint(block*np.linspace(0,1,len(block))[:,None])
  start=sum(map(len,samples))/sr
  end=start+len(x)/sr
  samples.extend([x,np.zeros((21168,2),dtype='<i2')])
  label=f'{r} · {v}' if j==3 else ''
  desc=html.escape(sentence)
  extra=f'<small>{label}</small>' if label else ''
  if a in notes:extra+=f'<small class="note">{notes[a]}</small>'
  buttons.append(f'<button data-in="{start:.5f}" data-out="{end:.5f}"><i>▶</i><time>{clock(first)}</time><span>{extra}{desc}</span></button>')
  plain.append(f'{clock(first)}   {label+"   " if label else ""}{sentence}')
  index.append((r,v,first,last,sentence))
 plain.append('')
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-f','s16le','-ar',str(sr),'-ac','2','-i','-','-metadata','title='+title,'-metadata','album=Toalettkön • Röstlista','-c:a','libmp3lame','-b:a','192k',D/name],input=np.concatenate(samples).tobytes(),check=True)
 sections.append(f'<section id="g{j}"><h2>{role} <em>{len(items)}</em></h2><p>{voice} &nbsp; · &nbsp; <a href="{name}" download>Hämta MP3</a></p><audio src="{name}" controls preload="metadata"></audio>{"".join(buttons)}</section>')
 print(title,len(items),round(sum(map(len,samples))/sr,1))
assert sorted(used)==list(range(1,91))
(D/'Repliker.txt').write_text('\n'.join(plain))
(D/'Roster.html').write_text((base/'rostlista.html').read_text().replace('<!--ROLLER-->','\n'.join(sections)))
