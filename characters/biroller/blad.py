"""Bygg modellbladen från de fem bilderna med ReportLab på macOS."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab import rl_config

rl_config.useA85 = False

folder = Path(__file__).parent / "sheets"
for family, file in [('Sans','Arial'),('Bold','Arial Bold'),('Heavy','Arial Black'),('Quote','Georgia Italic')]:
    pdfmetrics.registerFont(TTFont(family, f'/System/Library/Fonts/Supplemental/{file}.ttf'))

# Arbetsnamn, roll, spelidé, replik, tre spelposer, färgprover och utsnitt för ensemblen.
cast = [
    ('Kepsen', 'Tjejen i kön  /  22 år', 'Hon vill att kön ska röra på sig. Så fort Ingrid tar kortet har hon ett nytt problem. Det är ju hennes kort.',
     '”Jag har ett sånt här plastkort!”', '02:30',
     [('Mobilen', 'Tummen slutar skrolla ett ögonblick innan hon tittar upp.'),
      ('Sucken', 'Lyft skärmen på kepsen med hakan. Låt ryggsäcken sjunka med utandningen.'),
      ('Kortet', 'Räck fram kortet till Ingrid. Följ det med blicken när det börjar böjas.')],
     '302626 605640 da9541 b6352e', (258, 592, 302)),
    ('Baskern', 'Sjuksköterskestudent  /  Termin 2', 'Hon har väntat på att någon ska behöva det hon lärt sig. Nu hoppas hon att det räcker.',
     '”Jag läser på andra terminen av sjuksköterskeutbildningen.”', '02:18',
     [('I dörren', 'Kika ut från grannbåset. Håll kvar handen på karmen så länge det går.'),
      ('Lyssnar', 'Vrid örat mot Emma. Låt den stora ringen svänga färdigt i tystnaden.'),
      ('Anmäler sig', 'Räta på ryggen och lägg handen mot bröstet. Säg ”andra” med full övertygelse.')],
     '3a292b 6b362b 7f3b3b e9c197', (233, 561, 316)),
    ('Glasögonen', 'Kille 1  /  Svart jeansjacka', 'Han har sett någon göra det här en gång. Ju mindre han ser av låset, desto säkrare låter han.',
     '”Du måste vinkla det uppåt! Nej, mer uppåt!”', '02:37',
     [('Fri sikt', 'Skjut fram halsen förbi kompisens axel. Fötterna står kvar.'),
      ('Mer uppåt', 'Låt fingret leda första rådet. Ta ny sats på ”nej” och höj det en bit till.'),
      ('Reträtt', 'När vakten förklarar felet viker han in fingret. Titta på handen som om den tillhörde någon annan.')],
     '57362d 36373c 595354 4e4948', (253, 641, 355)),
    ('Mustaschen', 'Kille 2  /  Blå jeansjacka', 'Han vill gärna hålla med sin kompis. Helst utan att någon märker att han är med honom.',
     'En nick är det enda svar kompisen får.', '02:37',
     [('Upptagen', 'Håll hakan högt och blicken mot scenen. Låt musiken fånga honom en stund till.'),
      ('Medhåll', 'Snegla mot fingret. Nicka en gång, en halv takt efter det första rådet.'),
      ('Osynlig', 'Dra upp axlarna tills hakan försvinner i kragen. Sök en väg ut med blicken.')],
     '4d312a 404a61 4c596f f0cca7', (243, 626, 338)),
    ('Vakten', 'Ordningsvakt  /  45 år', 'Han är redan på väg till nästa ärende. Då får han syn på två burkar som baren aldrig har sålt.',
     '”Jackorna också. Kom här.”', '03:26',
     [('Låset', 'Visa dörren med tummen. Håll axlarna stilla och radion på hans högra sida.'),
      ('Burkarna', 'Stanna mitt i steget. Låt ögonen hitta ölen först och låt hakan följa efter.'),
      ('Två ”Mm”', 'Ge Emma en liten nick första gången. Andra gången får hon bara ljudet. Vänta ut henne.')],
     '2d2831 232b44 573446 fd9585', (245, 610, 364)),
]
images = sorted(folder.glob('0?-*.png'))
assert len(images) == len(cast)
w,h=1080,720
pdf=Canvas(str(folder/'Biroller.pdf'),pagesize=(w,h))
pdf.setTitle('Hipstermania  /  Toalettkön  /  Biroller')
pdf.setAuthor('Hipstermania')
ink,red,muted='#392332','#A7372D','#644D50'

def label(x,y,s,font='Sans',size=15,color=ink,align='left'):
    pdf.setFillColor(HexColor(color))
    pdf.setFont(font,size)
    {'left':pdf.drawString,'center':pdf.drawCentredString,'right':pdf.drawRightString}[align](x,h-y,s)

def wrap(y,s,font='Sans',size=15,leading=19):
    line=''
    for word in s.split():
        trial=(line+' '+word).strip()
        if pdfmetrics.stringWidth(trial,font,size)>264:
            label(784,y,line,font,size)
            y+=leading
            line=word
        else:
            line=trial
    label(784,y,line,font,size)
    return y

def start(n,name):
    pdf.bookmarkPage(str(n))
    pdf.addOutlineEntry(name,str(n))
    pdf.setFillColor(HexColor('#FFF1E1'))
    pdf.rect(0,0,w,h,fill=1,stroke=0)
    label(32,59,name,'Heavy',41)
    label(1048,50,'HIPSTERMANIA    /    TOALETTKÖN    •    05','Bold',14,ink,'right')
    pdf.setStrokeColor(HexColor('#D6BBAC'))
    pdf.line(32,48,1048,48)
    label(32,697,'BIROLLER     /     MODELL OCH SCENSPEL','Bold',11,muted)
    label(1048,697,f'{n:02d}   /   06','Bold',12,muted,'right')

start(1,'Toalettkön')
label(34,100,'Ett trasigt lås, fyra frivilliga och en som vet.','Quote',22)
x=32
for i,((name,role,_,__,___,actions,colors,(cx,base,high)),file,width) in enumerate(zip(cast,images,[186,192,190,192,232])):
    mid=x+width/2
    scale=high/(base-[30,30,16,24,30][i])
    # Clip the original source image in PDF space. Keep feet on a shared baseline.
    pdf.saveState()
    clip=pdf.beginPath()
    clip.rect(x,h-518,width,(base-1)*scale+10)
    pdf.clipPath(clip,stroke=0)
    pdf.drawImage(str(file),mid-cx*scale,h-508-(1086-base)*scale,1448*scale,1086*scale)
    pdf.restoreState()
    label(mid,549,name,'Heavy',19,ink,'center')
    label(mid,572,role.split('  /')[0],'Sans',14,muted,'center')
    pdf.linkRect('',str(i+2),(x,h-580,x+width,h-120),relative=0,thickness=0)
    x+=width+6
label(32,626,'SPELFÖRSLAG','Bold',13,red)
label(162,626,'Låt kön vakna en person i taget. När vakten säger ”ur funktion” hinner alla ångra sig i olika takt.','Sans',16)
label(32,654,'Längderna är förslag. Tiderna avser filmprov 5 med Pustervik. Klicka på en figur för att öppna dess blad.','Sans',13,muted)
pdf.showPage()
for i,((name,role,idea,quote,time,actions,colors,_),file) in enumerate(zip(cast,images)):
    start(i+2,name)
    pdf.drawImage(str(file),32,h-625,724,543)
    label(784,100,role,'Bold',15,red)
    y=wrap(134,idea,'Bold',17,21)
    assert y<222, (name,y)
    y=wrap(253,quote,'Quote',17,22)
    label(784,y+25,time+'    /    '+('TYST REAKTION' if i==3 else 'FILMPROV 5'),'Bold',11,muted)
    y=361
    for j,(title,act) in enumerate(actions):
        label(784,y,'0'+str(j+1)+'   '+title,'Bold',16,red)
        y=wrap(y+21,act,'Sans',14.5,17.5)+30
    assert y-30<655,(name,y)
    for j,(title,_) in enumerate(actions):
        label(32+(j+.5)*724/3,649,f'0{j+1}   {title}','Bold',14,ink,'center')
    for j,col in enumerate(colors.split()):
        pdf.setFillColor(HexColor('#'+col))
        pdf.circle(960+j*24,402,9,stroke=0,fill=1)
    pdf.linkRect('','1',(32,10,295,44),relative=0,thickness=0)
    pdf.showPage()
pdf.save()
