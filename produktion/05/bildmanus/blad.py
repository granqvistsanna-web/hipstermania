from pathlib import Path
import re, json, os, zipfile
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fonts
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
os.chdir(Path(__file__).parent)
for name,font in [('display','Georgia Bold'),('regular','Arial'),('bold','Arial Bold')]:
    fonts.registerFont(TTFont(name,'/System/Library/Fonts/Supplemental/'+font+'.ttf'))
timings=re.findall(r'^\| (\d\d) \| (\d\d:\d\d)–(\d\d:\d\d)',Path('../Storyboard.md').read_text(),re.M)
notes=Path('regi.txt').read_text().splitlines()
assert len(notes)==len(timings)==24
data=[]
paper='#FAEEDB'
ink='#2B1520'
red='#9E312C'
def label(x,y,string,size=10,font='regular',color=ink,right=False):
 c.setFont(font,size);c.setFillColor(HexColor(color))
 (c.drawRightString if right else c.drawString)(x,y,string)
def rule(y):
 c.setLineWidth(.65);c.setStrokeColor(HexColor(ink));c.line(31,y,609,y)
c=Canvas('Balkongen.pdf',pagesize=(640,843),pageCompression=1)
c.setTitle('Hipstermania   /   Balkongen   /   Bildmanus')
for pg,title in enumerate(['Om Johan frågar','Frågetecknet','Länken','Hälsa']):
 c.setFillColor(HexColor(paper));c.rect(0,0,640,843,fill=1,stroke=0)
 label(31,811,'HIPSTERMANIA     /     BALKONGEN     /     SCEN 5',10,'bold',red)
 label(609,811,'BILDMANUS     %02d   /   04'%(pg+1),9,'bold',red,True)
 label(30,777,title,26,'display')
 rule(764)
 for j in range(6):
   z=pg*6+j
   idx,start,end=timings[z]
   seq='5A' if z<7 else '5B' if z<16 else '5C'
   x,y=31+j%2*298,596-(j//2)*229
   c.drawImage('rutor/'+idx+'.png',x,y,280,157.5)
   sub,desc=notes[z].split('|')
   data.append(dict(idx=idx,start=start,end=end,seq=seq,title=sub,desc=desc))
   label(x,y-17,idx,10,'bold',red)
   label(x+20,y-17,sub,11,'display')
   label(x+280,y-17,seq+'    '+start+'–'+end,8.5,'bold',red,True)
   lines=simpleSplit(desc,'regular',9.6,277)
   assert len(lines)<=3
   for k,line in enumerate(lines): label(x,y-32-k*11.7,line,9.6)
 rule(37)
 label(31,20,'Majorna, Göteborg     /     Hösten 2014',9,'bold')
 label(609,20,'Föreslagna tider i minuter och sekunder     /     24 bilder per sekund',8.5,'regular',ink,True)
 c.showPage()
c.save()
Path('Balkongen.html').write_text(Path('mall.html').read_text().replace('##DATA##',json.dumps(data,ensure_ascii=False)))
with zipfile.ZipFile('Balkongen-24.zip','w',zipfile.ZIP_STORED) as out:
 for p in sorted(Path('rutor').glob('*.png')):out.write(p)
 for p in ['Balkongen.html','Balkongen.pdf']:out.write(p)
