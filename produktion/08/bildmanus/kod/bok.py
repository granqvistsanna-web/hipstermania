from pathlib import Path
import os,re,html,base64
from PIL import Image,ImageFont,ImageDraw
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
os.chdir(Path(__file__).resolve().parents[1])
font='/System/Library/Fonts/Supplemental/'
for k,v in [('B','Arial Bold'),('R','Arial'),('H','Georgia Bold'),('I','Georgia Italic')]:
 fm.registerFont(TTFont(k,font+v+'.ttf'))
script=Path('../manus.txt').read_text()
lines=re.findall(r'^(EMMA|INGRID)\n([^\n]+)',script,re.M)
titles=['Maja är sur','Fråga Mackan','I köket','På golvet','Ingefäran','Brorsan']
# Sista repliken i varje bild, föreslagen längd, utsnitt och spel.
cuts=[
(2,5,'Balkongen','Halvbild','Regn mot plåten. Emma har redan fått upp mobilen. Hon sneglar in mot soffan på ”nu”.'),
(3,2,'Högtalaren','Ovanifrån','Ingrid svarar utan att röra huvudet. Hon vet redan vem det handlar om.'),
(6,10,'Samlingsord','Nära Emma','Emma citerar Johan. Låt Ingrids ”Men fy fan” höras i luren innan Emma fortsätter.'),
(7,2,'För vilka?','Närbild','Ett litet lyft på ena brynet. Ingrid vill faktiskt veta.'),
(8,8,'Johans röst','Halvbild','Emma lånar Johans tonfall. Hon släpper blicken från fönstret när hon citerar honom.'),
(11,5,'Var han det?','Nära Ingrid','Ingrid hinner knappt ställa frågan innan Emma bryter in. Ligg kvar på Ingrid.'),
(14,5,'Mackan','Nära Emma','Svaret kommer direkt. Först efter ”Hans brorsa” tar Emma ett bloss.'),
(15,5,'En halvtimme','Halvbild','Tillbaka i öppningsbilden. Emma sänker ciggen och blåser ut mot gården.'),
(16,2,'Frågade ni?','Ovanifrån','Ingrid tittar mot mobilen. En kort väntan efter namnet.'),
(17,2,'Inte där','Närbild','Självklart för Emma. Hon har redan börjat tänka på vad Maja sa.'),
(19,6,'Genom glaset','Emmas blick','Maja sitter tätt intill Johan nu. Vi hör Emma återge samtalet i köket över bilden.'),
(20,7,'Ett brott','Halvbild','Emma håller kvar blicken inåt medan hon försvarar vad hon sa.'),
(22,5,'Lite snäll','Nära Ingrid','Håll kvar på Ingrid medan Emma härmar Maja. Ingrid drar efter andan.'),
(23,7,'På mig?','Nära Emma','Tryck på ”mig”. Emma väntar på medhåll. När svaret dröjer söker hon med blicken.'),
(25,4,'Ingrid?','Närbild','Ögonen går igen. Låt utandningen höras före Emmas fråga. Kropp och kamera är stilla.'),
(27,4,'Golvet','Helbild uppifrån','Första gången vi ser hela badrumsgolvet. Håll bilden en sekund efter Ingrids ”Ja”.'),
(29,6,'Handduken','Halvbild uppifrån','Ingrid drar in hörnet under kinden. Rösten är lika vardaglig som förut.'),
(31,5,'Häxkontot','Detalj','Klipp till muggen och skivorna i den. Ingrid behöver inte förklara vilket konto det är.'),
(32,4,'Vårdcentralen','Halvbild','Emma har sänkt ciggen. Nu pratar hon mjukare och väntar på ett svar.'),
(33,3,'Receptet','Närbild','Ingrid tittar mot telefonen. Låt ”du” få en liten betoning.'),
(34,4,'Båda','Nära Emma','En kort tystnad. Ett litet leende först när hon har svarat.'),
(35,3,'Pizzan','Detalj','Glöden slocknar i askkoppen. Rösten fortsätter över klippet.'),
(38,7,'Nyckeln','Ovanifrån','Ingrid lyssnar på Emmas ”Mm”. En liten paus. Hon kommer på en sak till. Frågan är uppriktig.'),
(39,5,'Brorsan','Halvbild','Handen stannar på handtaget. Emma ser på Johan. Vänta ett slag före svaret. Klipp till svart.')]
ink='#251b28';paper='#fbf4e7';red='#8f283f';teal='#236062';soft='#67575a'
def clock(t):return '%02d:%02d'%(t//60,t%60)
start=0;last=0;cards=[]
for j,(end,dur,title,shot,note) in enumerate(cuts,1):
 cards.append((j,title,shot,note,lines[last:end],clock(start),clock(start+dur),'rutor/%02d.jpg'%j))
 last=end;start+=dur
assert last==len(lines)==39
print('Längd',clock(start))
W,H=1008,794
pdf=Canvas('Brorsan.pdf',pagesize=(W,H))
pdf.setTitle('Hipstermania 005 – Brorsan | Bildmanus')
def txt(x,y,t,k='R',size=11,color=ink,right=False):
 pdf.setFont(k,size);pdf.setFillColor(color)
 (pdf.drawRightString if right else pdf.drawString)(x,H-y,t)
def rule(y):
 pdf.setStrokeColor('#c7b7a5');pdf.setLineWidth(.75);pdf.line(32,H-y,W-32,H-y)
def para(x,y,t,k,size,step,color,wide=221):
 words=t.split();row=''
 for w in words:
  if fm.stringWidth(row+' '+w,k,size)>wide:
   txt(x,y,row,k,size,color);y+=step;row=''
  row=(row+' '+w).strip()
 if row:txt(x,y,row,k,size,color)
 return y+step
for page in range(6):
 pdf.setFillColor(paper);pdf.rect(0,0,W,H,fill=1,stroke=0)
 txt(32,28,'HIPSTERMANIA    /    005     BRORSAN', 'B',10,red)
 txt(32,66,titles[page],'H',29)
 txt(W-32,29,'BILDMANUS     /     MANUS 4', 'B',10,soft,True)
 txt(W-32,63,cards[page*4][5]+'   –   '+cards[page*4+3][6], 'B',14,ink,True)
 rule(80)
 for col,(n,title,shot,note,dialog,ts,te,img) in enumerate(cards[page*4:page*4+4]):
  x=32+col*240
  txt(x,104,'%02d'%n,'B',14,red);txt(x+27,104,title,'B',13)
  txt(x+224,104,ts,'R',10,soft,True)
  pdf.drawImage(img,x,H-116-224*16/9,224,224*16/9)
  txt(x,535,shot.upper(),'B',9,teal)
  stop=para(x,553,note,'R',10.8,13.2,soft)
  assert stop<611,(n,stop)
  y=614
  for who,words in dialog:
   txt(x,y,who,'B',9,red if who=='EMMA' else teal)
   y=para(x,y+15,words.replace('*',''),'R',11.7,14,ink)+6
  assert y<774,(n,y)
 rule(753)
 txt(32,775,'Göteborg, november 2014     /     Majas balkong och Ingrids badrum','R',10,soft)
 txt(W/2+74,775,'Föreslagen speltid   '+clock(start),'R',10,soft)
 txt(W-32,775,str(page+1)+'   /   6','B',10,ink,True)
 pdf.showPage()
pdf.save()
# Översikt med samma numrering som i PDF och läsvy.
def typ(n,b='Arial Bold'):return ImageFont.truetype(font+b+'.ttf',n)
a=Image.new('RGB',(1536,2056),paper);draw=ImageDraw.Draw(a)
draw.text((35,23),'HIPSTERMANIA    /    005',font=typ(23),fill=red)
draw.text((32,54),'Brorsan',font=typ(62,'Georgia Bold'),fill=ink)
draw.text((1502,97),'BILDMANUS    /    24 RUTOR',font=typ(21),fill=soft,anchor='rm')
for n,title,shot,note,dialog,ts,te,img in cards:
 x=33+(n-1)%6*247;y=152+(n-1)//6*474
 a.paste(Image.open(img).resize((234,416),Image.Resampling.LANCZOS),(x,y))
 draw.text((x,y+427),'%02d'%n,font=typ(19),fill=red)
 draw.text((x+33,y+427),title,font=typ(19),fill=ink)
a.save('Oversikt.jpg',quality=93)
# Fristående läsvy med inbäddade rutor.
reader="""<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Brorsan – Hipstermania 005</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#211823;color:#fff4e3;font:17px/1.4 Arial,sans-serif}
main{width:min(1010px,94%);margin:auto}header,nav{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 0}
header{border-bottom:1px solid #6d595d}header b,small,strong{font:bold 12px Arial;letter-spacing:1.4px}small,header b{color:#f1bf89}article{display:grid;grid-template-columns: minmax(0,46%) 1fr;gap:5%;align-items:center;min-height:77vh;padding:14px 0}
article[hidden]{display:none}img{width:100%;height:76vh;object-fit:contain}h1{font: bold clamp(26px,4vw,47px) Georgia;margin:9px 0 23px}
p{margin:3px 0 16px;font-size:clamp(16px,2.4vh,24px)}strong{display:block;color:#ff9e92}strong.i{color:#9ed4c7}
aside{border-top:1px solid #6d595d;padding-top:16px;color:#dfcfc6;font-size:16px}nav{border-top:1px solid #6d595d}
button{color:#211823;background:#ffe8c8;font:bold 16px Arial;min-width:94px;padding:12px;border:0;border-radius:4px;cursor:pointer}
button:disabled{opacity:.42;cursor:default}#play{background:#9ed4c7}
@media(max-width:670px){article{display:block;padding:18px 0}img{height:45svh;margin-bottom:12px}nav{position:sticky;bottom:0;background:#211823}header b,small,strong{font-size:11px}h1{margin-bottom:13px}p{font-size:18px}button{min-width:80px}}
</style>
<main><header><b>HIPSTERMANIA  /  005</b><span>Brorsan</span><small id="count"></small></header>
<section aria-live="polite">"""
for n,title,shot,note,dialog,ts,te,img in cards:
 data=base64.b64encode(Path(img).read_bytes()).decode()
 reader+=f'<article data-time="{cuts[n-1][1]}" hidden><img alt="{title}" src="data:image/jpeg;base64,{data}"><div><small>{ts} – {te}　 /　 {shot.upper()}</small><h1>{title}</h1>'
 for who,words in dialog:
  words=re.sub(r'\*(.*?)\*',r'<em>\1</em>',html.escape(words))
  reader+=f'<strong class="{who[0].lower()}">{who}</strong><p>{words}</p>'
 reader+=f'<aside>{note}</aside></div></article>'
reader+="""</section><nav><button id="prev">Förra</button><button id="play">Spela utan ljud</button><button id="next">Nästa</button></nav></main>
<script>
const frames=[...document.querySelectorAll('article')],button=document.querySelector('#play'),prevBtn=document.querySelector('#prev'),nextBtn=document.querySelector('#next')
let i=0,playing=false,timer
function show(idx,run=false){
 clearTimeout(timer)
 frames[i].hidden=true
 i=Math.max(0,Math.min(idx,frames.length-1))
 const f=frames[i]
 f.hidden=false
 document.querySelector('#count').textContent=(i+1)+' / '+frames.length
 prevBtn.disabled=i===0
 nextBtn.disabled=i===frames.length-1
 playing=run
 button.textContent=playing?'Pausa':i===frames.length-1?'Från början':'Spela utan ljud'
 if(run)timer=setTimeout(()=>show(i+1,i<frames.length-1),Number(f.dataset.time)*1000)
}
prevBtn.onclick=()=>show(i-1)
nextBtn.onclick=()=>show(i+1)
button.onclick=()=>show(!playing&&i===frames.length-1?0:i,!playing)
document.onkeydown=e=>{
 if(e.key==='ArrowRight')nextBtn.click()
 if(e.key==='ArrowLeft')prevBtn.click()
 if(e.code==='Space'){e.preventDefault();button.click()}
}
show(0)
</script></html>"""
Path('Brorsan.html').write_text(reader)
