"""Make the print storyboard from the actual film poses in the web player."""
from pathlib import Path
import subprocess,tempfile,os,sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fonts
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
here=Path(__file__).resolve().parent
os.chdir(here)
at=[20,51,96,144,320,349,422,686,722,961,1211,1375,1548,1603,1657,1712,1757,1772,1842,1875,2202,2331,2504,2893,3007,3184,3352,3444,3582,3740,3959,4008,4325,4388,4552,4902]
titles=['Två burkar','Folkpartiet','Kön rör sig','Ingen svarar','Räddningsförsöket','Jackorna också']
notes=[row.split('|') for row in Path('regi.txt').read_text().splitlines()]
assert len(at)==len(notes)==36
titles.append('Kontinuitet')
at.extend([396,1660,2228,3663,3813,3945])
notes.extend([
 ('Ljus över publiken','Följ det röda ljuset över siluetterna. Varken kö eller publik ska börja om vid ett klipp.'),
 ('Tre bås','Längst till vänster sitter hjärtat under låset. Båset längst till höger öppnas. Kön flyttar sig sist.'),
 ('Samma lås','Jämför med bild 17. Det har gått en minut och plastfönstret lyser fortfarande rött.'),
 ('Båda burkarna','Ingrids händer är fria för kortet. Stanna kvar på de två röda diagonalerna ett ögonblick.'),
 ('Lyssna','Emma lutar sig mot dörren med båda burkarna kvar i händerna. Låt det bli tyst innan hon pratar.'),
 ('Vakten kliver in','Den mörkblå axeln kommer från vänster. Jämför med bild 31 där hela gruppen har stannat upp.')
])
v2='--v2' in sys.argv
if v2:
 rows=[row.split('|') for row in Path('../v2/regi.txt').read_text().splitlines()]
 assert len(rows)==48
 at=[int(row[0]) for row in rows]
 notes=[row[1:] for row in rows]
 titles=['Burkarna','Folkpartiet','Centralen','Av vem?','Dörren','Bara en gång','Kortet','Ölen']
fontdir=Path('/System/Library/Fonts/Supplemental')
for name,file in [('display','Georgia Bold'),('regular','Arial'),('bold','Arial Bold')]:
 fonts.registerFont(TTFont(name,str(fontdir/(file+'.ttf'))))
paper='#FAEEDB'
ink='#2B1520'
red='#9E312C'
def label(x,y,string,size=10,font='regular',color=ink,right=False):
 c.setFont(font,size);c.setFillColor(HexColor(color))
 (c.drawRightString if right else c.drawString)(x,y,string)
def rule(y):
 c.setLineWidth(.65);c.setStrokeColor(HexColor(ink));c.line(31,y,609,y)
with tempfile.TemporaryDirectory() as out:
 subprocess.run(['node','../../../scenes/film/proof.cjs',out,*(['--v2'] if v2 else []),*map(str,at)],check=True)
 c=Canvas('../v2/Bildmanus-v2.pdf' if v2 else '../Toalettkon-2D-bildmanus.pdf',pagesize=(640,843),pageCompression=1)
 c.setTitle('Hipstermania   /   Toalettkön   /   Bildmanus')
 for pg in range(len(titles)):
  c.setFillColor(HexColor(paper));c.rect(0,0,640,843,fill=1,stroke=0)
  label(31,811,'HIPSTERMANIA     /     TOALETTKÖN     /     '+('MANUS 2' if v2 else '2D'),10,'bold',red)
  label(609,811,'BILDMANUS     %02d   /   %02d'%(pg+1,len(titles)),9,'bold',red,True)
  label(30,777,titles[pg],26,'display')
  rule(764)
  for j in range(6):
   z=pg*6+j
   f=at[z]
   seq='4A' if f<381 else '4B' if f<1686 else '4C' if f<4332 else '4F'
   if v2:seq='4A' if f<381 else '4B' if f<2264 else '4C' if f<3875 else '4F'
   t='%02d:%02d:%02d'%(f//1440,f//24%60,f%24)
   x,y=31+j%2*298,596-(j//2)*229
   c.drawImage(out+'/'+str(f)+'test.png',x,y,280,157.5)
   title,desc=notes[z]
   label(x,y-17,('%02d'%(z+1) if v2 or pg<6 else chr(65+j)),10,'bold',red)
   label(x+20,y-17,title,11,'display')
   label(x+280,y-17,seq+'    '+t,8.5,'bold',red,True)
   lines=simpleSplit(desc,'regular',9.6,277)
   assert len(lines)<=3
   for k,line in enumerate(lines): label(x,y-32-k*11.7,line,9.6)
  rule(37)
  label(31,20,'Regi för bild, spel och ljud',9,'bold')
  label(609,20,'Minuter, sekunder och bildrutor    /    24 bilder per sekund',8.5,'regular',ink,True)
  c.showPage()
 c.save()
