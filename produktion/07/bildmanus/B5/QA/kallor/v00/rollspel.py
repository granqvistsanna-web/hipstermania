"""B5 och utdraget 7D delar manus, textbrytningar och klocka."""
import os
os.environ['KUR']='1'
from provb2 import *

def subtitles():
 texts=json.loads((temp/'texter.json').read_text())
 for offset,name in [(-intro,'Kostymbyxorna-B5'),(data[12]['start'],'Rollspel-7D')]:
  items=[]
  for a,b,n,who,s in track:
   if not s or a<offset:continue
   rows=texts[str(a)][-1]
   assert ' '.join(rows)==s.replace('|',' ')
   items.append(str(len(items)+1)+'\n'+stamp(a-offset-intro)+' --> '+stamp(b-offset-intro)+'\n'+'\n'.join(rows)+'\n')
  (Path('B5')/(name+'.srt')).write_text('\n'.join(items))
 excerpt=raw.split('7D Kostymbyxorna\n\n',1)[1]
 Path('B5/Rollspel-7D.txt').write_text('Hipstermania 004 – Kostymbyxorna\nManus 13 / 7D Kostymbyxorna\n\n'+excerpt)

if __name__=='__main__':subtitles()
