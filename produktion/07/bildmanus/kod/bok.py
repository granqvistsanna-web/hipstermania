from manus import *
import base64
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from html import escape
fonts=Path('/System/Library/Fonts/Supplemental')
faces={'Reg':'Georgia','Fet':'Georgia Bold','Kursiv':'Georgia Italic','Liten':'Arial','Etikett':'Arial Bold'}
for name,file in faces.items():pm.registerFont(TTFont(name,str(fonts/(file+'.ttf'))))
pm.registerFontFamily('Reg',normal='Reg',bold='Fet',italic='Kursiv',boldItalic='Fet')
def font(name,size):return ImageFont.truetype(str(fonts/(faces[name]+'.ttf')),size)
ink='#281b25';cream='#fdf2db';ochre='#ffb776';brick='#923f2a'
version=os.environ.get('VERSION')
b2=version in ('B2','B3','B4','B5')
versions=[('B','Taken i skymning','rutor',''),('C','Ljus från sidan','rutor-C','-C')]
output=Path('.')
if b2:
 from provb2 import intro
 for d in data:
  d['start']+=intro;d['end']+=intro;d['clock']=clock(d['start'])+' – '+clock(d['end'])
 total+=intro
 data.insert(0,dict(n='00',title='I regnet',part='Exteriör',shot='Vid bild',dialogue=[],note='Vi ser kuren på andra sidan spåren. Emma och Ingrid står tätt ihop i lä. Klipp in till dem på första ordet.',start=0,end=intro,clock='0:00,0 – '+clock(intro)))
 versions=[(version,'Regn över Vasaplatsen' if version in ('B3','B4','B5') else 'Taken i skymning',version+'/rutor','-'+version)]
 output=Path(version)
 if version=='B5':
  data[0].update(note='I kurens bortre ände väntar en äldre kvinna med en liten hund. Klipp in till Emma och Ingrid på första ordet.')
 if version=='B4':
  data[13].update(shot='Exteriör till halvbild',note='Vagnen kommer in från höger framför kuren. Ingrid fimpar i klippet. Tillbaka hos tjejerna när Ingrid säger ”Okej, nu är jag Lovisa”. Båda händerna i fickorna.')
  data[14].update(note='Ingrid tar ett kort steg mot dörrarna på spårsidan. Vänd mot Emma lånar hon Lovisas hjälpsamma min. Vagnen är utanför bild.')
for v,sub,folder,suffix in versions:
 def src(d):return Path(folder)/(d['n']+'.jpg')
 a=Image.new('RGB',(1164,2228),ink)
 dr=ImageDraw.Draw(a)
 dr.text((24,23),f'HIPSTERMANIA    /    004                                     MANUS {revision}     /     VASAPLATSEN     /     NOVEMBER 2014',font=font('Etikett',19),fill=ochre)
 dr.text((22,51),'Kostymbyxorna',font=font('Fet',54),fill=cream)
 dr.text((1137,100),v+'    /    '+sub,font=font('Reg',26),anchor='rs',fill=cream)
 pdf=Canvas(str(output/('Kostymbyxorna'+suffix+'.pdf')),pagesize=(960,680))
 pdf.setTitle('Hipstermania 004 – Kostymbyxorna / '+v)
 def label(x,y,t,k='Etikett',size=13,col=ink,right=False):
  pdf.setFillColor(HexColor(col));pdf.setFont(k,size)
  (pdf.drawRightString if right else pdf.drawString)(x,y,t)
 def para(t,y,k='Reg',size=19,leading=24,col=ink):
  p=Paragraph(re.sub(r'\*(.*?)\*',r'<i>\1</i>',escape(t)),ParagraphStyle('sty',fontName=k,fontSize=size,leading=leading,textColor=HexColor(col)))
  w,h=p.wrap(513,620)
  y-=h;p.drawOn(pdf,414,y)
  return y
 for j,d in enumerate(data):
  if b2:j-=1
  x=24+282*(j%4);y=140+520*(j//4)
  im=Image.open(src(d));assert im.size==(1080,1920)
  if j>=0:a.paste(im.resize((270,480),Image.Resampling.LANCZOS),(x,y))
  if j>=0:dr.text((x,y+488),d['n'],font=font('Etikett',17),fill=ochre)
  if j>=0:dr.text((x+34,y+486),d['title'],font=font('Fet',18),fill=cream)
  pdf.setFillColor(HexColor('#fcf5e9'));pdf.rect(0,0,960,680,fill=1,stroke=0)
  pdf.setFillColor(HexColor(ink));pdf.rect(0,0,382,680,fill=1,stroke=0)
  pdf.drawImage(str(src(d)),20,36,342,608)
  label(414,625,'HIPSTERMANIA    /    004     Kostymbyxorna','Etikett',13,brick)
  label(925,625,d['n']+'   /   16',right=True)
  pdf.setStrokeColor(HexColor('#dac9ba'));pdf.line(414,609,925,609)
  label(414,578,d['part'],'Etikett',14,brick)
  label(925,578,d['clock'],'Liten',14,right=True)
  label(414,528,d['title'],'Fet',36)
  y=496
  for role,line in d['dialogue']:
   label(414,y-10,role,'Etikett',12,brick)
   y=para(line,y-16)-15
  y=min(y,178);pdf.line(414,y,925,y)
  label(414,y-27,'REGI    /    '+d['shot'],'Etikett',13,brick)
  assert para(d['note'],y-38,'Liten',16,21)>41,(j,y)
  label(414,29,f'Manus {revision}    /    Preliminära tider','Liten',12)
  label(925,29,v+'    /    '+sub,'Liten',12,right=True)
  pdf.showPage()
 pdf.save()
 a.save(output/('Kontaktkarta'+suffix+'.jpg'),quality=94,subsampling=0)
 print(v,'PDF och kontaktkarta',flush=True)
# Självbärande bläddrare med två synkrona uppsättningar av bilder
def jpg(folder,n):return 'data:image/jpeg;base64,'+base64.b64encode((Path(folder)/(n+'.jpg')).read_bytes()).decode()
frames=[dict(d,t=d['start']/24,B=jpg(version+'/rutor',d['n'])) for d in data] if b2 else [dict(d,t=d['start']/24,B=jpg('rutor',d['n']),C=jpg('rutor-C',d['n'])) for d in data]
mall=Path('../../06/bildmanus/mall.html').read_text()
mall=mall.replace('Lista · Hipstermania 003','Kostymbyxorna – Hipstermania 004').replace('003 &nbsp; Lista','004 &nbsp; Kostymbyxorna').replace('Alla 24 rutor','Alla 16 rutor').replace(' / 24',' / 16').replace('n===23','n===15').replace('n,23','n,15').replace('145',str(total/24)).replace('2:25','2:13').replace('·','/').replace('repeat(6','repeat(4')
mall=mall.replace('</style>','''header{flex-wrap:wrap}.variants{display:flex;gap:6px;flex-wrap:wrap}.variants button[aria-pressed=true]{color:#2c1520;background:#ffbc83;border-color:#ffbc83}#cue{color:#d9bbae;font-size:14px;margin:9px 0;font-variant-numeric:tabular-nums}#grid small{letter-spacing:.1px}#hero{cursor:zoom-in}dialog{border:none;background:none;padding:0;max-height:99vh;max-width:99vw}dialog::backdrop{background:#140f14f0}dialog img{max-height:96svh;max-width:96vw;display:block;cursor:zoom-out}#lines{max-height:42vh}
@media(max-width:850px){header{gap:7px}.variants{width:100%;order:3}header button{font-size:12px;padding:7px 10px;min-height:35px}#grid{grid-template-columns:repeat(2,1fr)}#lines{max-height:none}#hero{max-width:100%;object-fit:contain}}
</style>''')
mall=mall.replace('<button id="all">','''<div class="variants"><button id="B" aria-pressed="true">B &nbsp; Taken i skymning</button><button id="C" aria-pressed="false">C &nbsp; Ljus från sidan</button></div><button id="all">''').replace('<h1 id="heading">','<div id="cue"></div><h1 id="heading">')
mall=mall.replace('<script>', '<dialog id="zoom"><img alt="Förstorad bildruta"></dialog><script>\nlet v="B"').replace('d.src','d[v]').replace("q('hero').alt=d.note","q('hero').alt=d.note;q('cue').textContent=d.shot+'    /    '+d.clock")
mall=mall.replace('p.append(b,line);',"""p.append(b);line.split('*').forEach((piece,h)=>{if(h%2){const it=document.createElement('i');it.textContent=piece;p.append(it)}else p.append(piece)});""")
mall=mall.replace('show(0)\n</script>',"""for(const id of ['B','C'])q(id).onclick=()=>{v=id;for(const k of ['B','C'])q(k).setAttribute('aria-pressed',String(k===v));i=-1;show(t);Array.from(q('grid').children).forEach((b,j)=>b.firstChild.src=frames[j][v])}
q('hero').onclick=()=>{pause();q('zoom').firstChild.src=frames[i][v];q('zoom').showModal()}
q('zoom').onclick=()=>q('zoom').close()
show(0)
</script>""").replace("document.onkeydown=e=>{","document.onkeydown=e=>{if(q('zoom').open)return;")
if b2:
 mall=mall.replace('Alla 16 rutor','Översikt').replace('n===15','n===16').replace('n,15','n,16').replace('2:13','2:24' if current else '2:16').replace('d.dialogue.length?d.dialogue:[[d.who,d.line]]','d.dialogue')
 mall=re.sub('<div class="variants">.*?</div>', f'<small>{version} &nbsp; / &nbsp; Manus {revision}</small>',mall)
 mall=mall.replace("for(const id of ['B','C'])","for(const id of [])")
 mall=mall.replace("d.n+' / 16'","d.n==='00'?'Exteriör':d.n+' / 16'")
(output/(f'Kostymbyxorna-{version}.html' if b2 else 'Kostymbyxorna.html')).write_text(mall.replace('/*STORY*/',json.dumps(frames,ensure_ascii=False)))
