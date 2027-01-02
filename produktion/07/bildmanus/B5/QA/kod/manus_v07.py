"""Den enda manusändringen från v07. Spara alltid oförändrad bas vid sidan."""
from pathlib import Path
import re
QA=Path(__file__).resolve().parents[1]
src=QA/'kallor/v00/Kostymbyxorna-B5-Flow.srt'
removed='Sitter hemma och tänker.'
lo,hi=2197,2235
def revision(name):
 return int(re.fullmatch('v([0-9]+)[a-z]?',name)[1])>=7
def updated():
 cards=src.read_text().strip().split('\n\n')
 assert len(cards)==71 and cards[44]=='45\n00:01:31,542 --> 00:01:33,125\nSitter hemma\noch tänker.'
 cards.pop(44)
 text='\n\n'.join(str(j)+'\n'+t.split('\n',1)[1] for j,t in enumerate(cards,1))+'\n'
 return text.encode('utf-8')
def subtitle(v):
 return updated() if revision(v) else src.read_bytes()
def copy():
 folder=QA/'manus-v07'
 folder.mkdir(exist_ok=True)
 for name,tag in [('manus-v13.txt','INGRID'),('Bildmanus-v3.md','**Ingrid**<br>')]:
  txt=((QA.parents[1] if name.endswith('.md') else QA.parents[2])/name).read_text()
  orig=tag+'\n'+removed+'\n\n'
  assert txt.count(orig)==1
  txt=txt.replace(orig,'')
  if name.endswith('.md'):
   txt=txt.replace('Låt svaret på ”Vadå?” komma helt sakligt.', 'Efter ”Vadå?” söker Ingrid efter ett ord. Svaret kommer sakligt i bild 10.')
  assert removed not in txt
  if name.endswith('.txt'):assert len(re.findall(r'^(EMMA|INGRID SOM LOVISA|INGRID)\n(.+)',txt,re.M))==39
  with (folder/name).open('x') as f:f.write(txt)
 with (folder/'Kostymbyxorna-004.srt').open('xb') as f:f.write(updated())
if __name__=='__main__':copy()
