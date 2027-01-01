from pathlib import Path
import base64, json, os, re, html
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
os.chdir(Path(__file__).parent)
def clock(t):return f'{t//60}:{t%60:02}'
script=re.findall(r'^(EMMA|INGRID)\n(.+)',Path('../manus-v2.txt').read_text(),re.M)
assert len(script)==44
ends=[1,3,7,12,13,14,16,20,25,28,29,31,37,38,38,40,40,41,41,41,41,41,42,44]
data=[]
for i,line in enumerate(Path('regi.txt').read_text().splitlines()):
 t,src,title,who,line,note=line.split('|')
 n=f'{i+1:02}'
 part='6A · Vi ses där' if i<7 else '6B · Basisten' if i<14 else '6C · En fråga'
 data.append(dict(n=n,t=int(t),clock=clock(int(t)),part=part,title=title,who=who,line=line,note=note,dialogue=script[ends[i-1] if i else 0:ends[i]],src='data:image/jpeg;base64,'+base64.b64encode(Path(f'rutor/{n}.jpg').read_bytes()).decode()))
assert len(data)==24
Path('Lista.html').write_text(Path('mall.html').read_text().replace('/*STORY*/',json.dumps(data,ensure_ascii=False)))
for name,file in [('book','Georgia Bold'),('b','Arial Bold'),('r','Arial')]:
 pdfmetrics.registerFont(TTFont(name,'/System/Library/Fonts/Supplemental/'+file+'.ttf'))
doc=Canvas('Lista.pdf',pagesize=(960,680),pageCompression=1)
doc.setTitle('Hipstermania 003   /   Lista   /   Bildmanus')
ink,red,paper='#321b26','#95362a','#fbf0dc'
def label(x,y,s,size=10,font='b',color=ink,right=False):
 doc.setFillColor(HexColor(color));doc.setFont(font,size)
 (doc.drawRightString if right else doc.drawString)(x,y,s)
sections=['Fredag på Café Publik','Hur mår du?','Vår basist','Är vi portade?','Han frågar ju','Ska du också på Rio?']
for j,sec in enumerate(sections):
 doc.setFillColor(HexColor(paper));doc.rect(0,0,960,680,fill=1,stroke=0)
 label(29,649,'HIPSTERMANIA     /     003    LISTA',11,'b',red)
 label(931,649,'BILDMANUS     •     MANUS 2      /      %02d   AV   06'%(j+1),10,'b',red,True)
 label(28,610,sec,29,'book')
 label(931,610,'31 OKTOBER 2014     /     ANDRA LÅNGGATAN',10,'b',ink,True)
 for k in range(4):
  i=j*4+k;d=data[i];x=29+229*k
  doc.drawImage('rutor/'+d['n']+'.jpg',x,211,215,382.22)
  label(x,191,d['n']+'   /   '+d['title'],12,'b',red)
  label(x+215,191,d['clock'],11,'b',red,True)
  label(x,168,d['who'].upper(),9,'b')
  y=149
  for line in simpleSplit(d['line'],'book',12,214):
   label(x,y,line,12,'book');y-=15
  y-=7
  for line in simpleSplit(d['note'],'r',11.4,214):
   label(x,y,line,11.4,'r');y-=14
  assert y>19,(i,y)
 doc.setLineWidth(.6);doc.setStrokeColor(HexColor(ink));doc.line(29,35,931,35)
 label(29,16,'CAFÉ PUBLIK     /     GÖTEBORG',9)
 label(931,16,'9:16     /     24 RUTOR     /     PRELIMINÄR LÄNGD  2:25',9,'b',ink,True)
 doc.showPage()
doc.save()
