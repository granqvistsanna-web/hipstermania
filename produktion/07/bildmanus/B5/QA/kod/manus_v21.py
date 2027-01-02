"""V21 och framåt. Ta endast bort första 'Du, ' i textkort 61."""
from manus_v07 import QA,subtitle as baseline,revision
from functools import lru_cache
import sys,re,os,json
folder=QA/'manus-v21'
oldform='Du, Emma, kan inte du'
newform='Emma, kan inte du'
def change(q):
 assert q.count(oldform)==1
 return q.replace(oldform,newform)
def new(v):return int(re.fullmatch('v([0-9]+)[a-z]?',v)[1])>=21
def subtitle(v):
 q=baseline(v)
 return change(q.decode('utf-8')).encode('utf-8') if new(v) else q
def save():
 for name in ['manus-v13.txt','Bildmanus-v3.md','Kostymbyxorna-004.srt']:
  value=change((QA/'manus-v07'/name).read_text())
  if name.endswith('.md'):value=value.replace('](../manus-v13.txt)','](manus-v13.txt)')
  target=folder/name
  if not target.is_file():target.write_text(value)
  else:assert target.read_text()==value
  if name.endswith('.srt'):assert subtitle('v21')==target.read_bytes()
def prepare():
 from spel_v1 import Act,apply,sp4,pose
 if not (QA/'prov/v21/ansikten.json').is_file():
  data=json.loads((folder/'kort61.json').read_text())
  assert [data['in'],data['out'],data['caption']]==[3020,3062,newform]
  act=Act('v21')
  act.direct(False,3020,3062,[],mouth={3020+i:v for i,v in enumerate(data['lips'])})
  act.save()
 else:apply('v21')
 for k in range(3012,3098):
  for e in [True,False]:
   state=sp4.positions[str(k)][0 if e else 1][1:]
   src=pose(k,e)
   if e or not 3020<=k<3062:assert state==src
   else:assert state[:-3]==src[:-3]
@lru_cache(1)
def title():
 from film import cv
 p=cv.imread(str(folder/'t2960.png'),-1)
 assert p.shape==(440,1080,4)
 # I bild 14 ligger texten 76 bildpunkter högre i B5.
 p=p.copy();p[:-76]=p[76:].copy();p[-76:]=0
 a=p[:,:,3].astype('f')/255.
 return p[:,:,:3].copy(),a,1-a
def scene(use_take):
 import lovisa_v21 as lov
 import oronsmycken_v20 as gold
 if not use_take:gold.prepare(13)
 def result(n,k,t):
  if 3020<=k<3062:t=title()
  return lov.scene(n,k,t) if use_take else gold.scene(n,k,t)
 return result
def build(v):
 import film
 save()
 prepare()
 assert v in ['v21','v22','v22a','v22b']
 film.render('prov/'+v+'/13.mp4',3012,3098,scene(v!='v21'),15 if v=='v21' else 14)
if __name__=='__main__':build(sys.argv[1])
