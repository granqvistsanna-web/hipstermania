"""Bygg seriens illustrerade A4-recept ur slutfilmerna, med ett tomt scenblad."""
from pathlib import Path
import tempfile, os, sys
import cv2
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.pagesizes import A4

root=Path(__file__).resolve().parents[3]
docs=root/'recept'
docs.mkdir(exist_ok=True)
temp=None if os.environ.get('D') else tempfile.TemporaryDirectory(prefix='HM-scenblad-')
cache=Path(os.environ['D'])/'foto' if temp is None else Path(temp.name)
cache.mkdir(exist_ok=True)
dest=cache.parent/'Hipstermania-recept.pdf' if os.environ.get('D') else docs/'Hipstermania-recept.pdf'
videos={'T':root/'002-TikTok-Tempo-v8-polerad.mp4','K':root/'002-TikTok-Dela-kort.mp4','A':root/'001-TikTok-Tempo-v9-polerad.mp4'}
if os.environ.get('D') and (cache.parent/videos['T'].name).exists():
    videos['T']=cache.parent/videos['T'].name
fonts=Path(os.environ.get('HM_FONT',Path.home()/'Library/Fonts'))
for key,face in [('head','BricolageGrotesque-ExtraBold'),('title','BricolageGrotesque-Bold'),
    ('txt','InstrumentSans-Regular'),('med','InstrumentSans-Medium'),('bold','InstrumentSans-Bold'),
    ('italic','InstrumentSans-Italic')]:
    pdfmetrics.registerFont(TTFont(key,fonts/(face+'.ttf')))
cv2.setNumThreads(1)
srcs={}
def photo(code):
    typ=code[0];index=int(code[1:])
    dst=cache/(code+'.jpg')
    src=videos[typ]
    if not src.is_file() and typ=='A':
        from arkivklipp import photo_source
        src,index=photo_source(docs/'Hipstermania.html','001  /  Tempo 9',index,cache)
    if not dst.exists() or dst.stat().st_mtime<src.stat().st_mtime:
        if src not in srcs:srcs[src]=cv2.VideoCapture(str(src))
        f=srcs[src]
        assert f.isOpened() and abs(f.get(cv2.CAP_PROP_FPS)-24)<.001,code
        f.set(cv2.CAP_PROP_POS_FRAMES,index)
        ok,fr=f.read()
        assert ok and round(f.get(cv2.CAP_PROP_POS_FRAMES))==index+1,code
        assert fr.shape[0]*9==fr.shape[1]*16
        mini=cv2.resize(fr,(504,896),interpolation=cv2.INTER_AREA)
        assert cv2.imwrite(str(dst),mini,[cv2.IMWRITE_JPEG_QUALITY,96])
    return str(dst)
W,H=A4
c=canvas.Canvas(str(dest),pagesize=A4,pageCompression=1,lang='sv-SE')
c.setTitle('Hipstermania • Recept för komisk tajming')
c.setAuthor('Hipstermania')
c.setSubject('Regi, bild, ljud och klippning för animerad dialog. Med ett ifyllbart scenblad.')
plum='#211527';paper='#FCF3DE';linen='#FFF9EA';ochre='#FFCB6A';red='#912C42'
blue='#162637';teal='#1E6055';ink='#261A28';muted='#625054';clay='#B54F38'
soft='#E8D8BD';gray='#C8B8BF'
M=36;R=W-M;B=R-M
def color(v):return HexColor(v)
def rect(x,y,w,h,col,r=0):
    c.setFillColor(color(col))
    if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
    else:c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def line(x,y,dx,dy,col,l=.8):
    c.setStrokeColor(color(col));c.setLineWidth(l);c.line(x,H-y,dx,H-dy)
def dot(x,y,r,col):
    c.setFillColor(color(col));c.circle(x,H-y,r,fill=1,stroke=0)
def width(s,style,size):return pdfmetrics.stringWidth(s,style,size)
def txt(x,y,s,style='txt',size=12,col=ink,align='l',cap=None,track=0):
    ww=width(s,style,size)+max(0,len(s)-1)*track
    if cap and ww>cap+.1:print('Lång rad',page,round(ww-cap,1),s,flush=True)
    if align=='r':x-=ww
    if align=='c':x-=ww/2
    if x<0 or x+ww>W+.1 or y>H:print('Utanför',page,x,y,s)
    a=c.beginText(x,H-y);a.setFont(style,size);a.setCharSpace(track);a.setFillColor(color(col));a.textOut(s);a.setCharSpace(0);c.drawText(a)
    return x+ww
def small(x,y,s,col=red,align='l',cap=None):
    return txt(x,y,s,'bold',9.4,col,align,cap,1.08)
def wrap(s,style,size,w):
    out=[]
    for p in s.split('\n'):
        row=''
        for word in p.split():
            test=(row+' '+word).lstrip()
            if width(test,style,size)>w and row:
                out.append(row);row=word
            else:row=test
        out.append(row)
    return out
def para(x,y,s,w,style='txt',size=12.4,leading=16.5,col=ink,limit=None):
    for row in wrap(s,style,size,w):
        txt(x,y,row,style,size,col,cap=w);y+=leading
    if limit and y-leading>limit:print('För hög',page,round(y-leading-limit,1),s[:45])
    return y
def shot(code,x,y,w,r=8):
    h=w*16/9
    c.saveState()
    p=c.beginPath();p.roundRect(x,H-y-h,w,h,r);c.clipPath(p,stroke=0)
    c.drawImage(photo(code),x,H-y-h,w,h)
    c.restoreState()
    return y+h
def cue(x,y,mark,detail,w,shade=red):
    txt(x,y,mark,'bold',10.8,shade,cap=w)
    return para(x,y+18,detail,w,'med',11.1,14.4,ink)
def start(n,title,category,dark=False):
    global page,bg,fg,sub,accent,border
    page=n;bg=plum if dark else paper;fg=paper if dark else ink
    sub=gray if dark else muted;accent=ochre if dark else red
    border='#584052' if dark else '#D2C0A2'
    rect(0,0,W,H,bg)
    c.bookmarkPage('p'+str(n));c.addOutlineEntry(title,'p'+str(n),level=0)
    dot(M+4,35,3.8,accent);dot(M+15,35,3.8,accent)
    small(M+27,38,'HIPSTERMANIA',fg)
    small(R,38,category,accent,'r')
    line(M,54,R,54,border)
    line(M,794,R,794,border)
    small(M,815,'RECEPT FÖR KOMISK TAJMING',sub)
    txt(R,816,'%02d   /   11'%n,'bold',10.3,accent,'r')
def finish():c.showPage()
def head(s,lead,sz=39):
    txt(M,106,s,'head',sz,fg,cap=B)
    para(M,136,lead,B,'med',14.2,19.5,fg,159)
def step(x,y,num,title,body,w,limit,sz=13):
    txt(x,y,num,'bold',11.5,accent)
    txt(x+30,y,title,'title',17,fg,cap=w-30)
    return para(x+30,y+22,body,w-30,'txt',sz,sz*1.35,fg,limit)
# 1. Kall öppning, avslöjande, varm slutbild.
start(1,'Låt blicken hinna före','REGI   /   ANIMATION   /   KLIPPNING',True)
txt(M-2,129,'Låt blicken','head',70,linen,cap=B)
txt(M-2,193,'hinna före.','head',70,ochre,cap=B)
para(M,229,'Toalettkön och Balkongen. Behåll rösterna och låt det roliga hända medan någon pratar.',B-9,'med',16,21.5,paper,254)
sw=(B-20)/3
for j,(code,mark,title) in enumerate([('T5','00:00','Löftet'),('T333','00:14','Invändningen'),('T3414','02:22','Vänskapen')]):
    x=M+j*(sw+10)
    bottom=shot(code,x,283,sw)
    small(x,bottom+23,mark,ochre)
    txt(x,bottom+48,title,'title',18,linen,cap=sw)
line(M,656,R,656,border)
small(M,681,'BÖRJA MED TRE FRÅGOR',ochre)
para(M,714,'Vad säger de? Vad ser vi? Vad gör den ena i slutet som den andra förstår utan en förklaring?',B-7,'title',21.8,27,linen,771)
finish()
# 2. Ett exempel med ett mätbart uppehåll.
start(2,'Klipp på tanken','01   /   DIALOG OCH PAUSER')
head('Klipp på tanken.','Lyssna igenom scenen utan bild. Markera när någon får ny information. Där har du ett möjligt klipp, även mitt i en mening.')
small(M,196,'002    /    FRÅGAN SOM TRÄFFAR',red)
for j,(code,stamp0,title,body) in enumerate([
    ('T2272','1:34,67','Frågan','Ingrid vet redan vad Emma har gjort. Stanna på henne tills frågan är färdig.'),
    ('T2296','1:35,67','Tvekan','Emma hinner titta ner. Låt det vara tomt där svaret annars skulle ha stått.'),
    ('T2334','1:37,25','Erkännandet','Nu får hon förklara sig. När hon nämner Rummet ser vi länken.')]):
    w=(B-24)/3;x=M+j*(w+12)
    bottom=shot(code,x,210,w)
    txt(x,bottom+21,stamp0,'bold',11,red)
    txt(x,bottom+45,title,'title',19,ink)
    para(x,bottom+64,body,w-2,'txt',11.5,15,ink,625)
line(M,631,R,631,border)
txt(M,666,'15 rutor utan text','title',22,ink)
txt(R,665,'24 BILDER/S','bold',10.3,red,'r')
for j in range(15):
    w=(B-14*4)/15
    rect(M+j*(w+4),682,w,18,red if j<3 else teal,2)
txt(M,721,'3 på Ingrid','bold',11.2,red)
txt(M+3*(w+4),721,'12 på Emma','bold',11.2,teal)
para(M,752,'Frågan försvinner 1:35,25. Nästa text börjar 1:35,88. I en kort paus kan publiken hinna gissa svaret. Testa med ljud innan du kortar den.',B,'med',12.4,16.3,ink,775)
finish()
# 3. Låt betoning, fingrar och minspel dela klocka.
start(3,'Låt fingrarna citera','02   /   RÖST OCH GEST')
head('Låt fingrarna citera.','Ingrid visar hur Johan sa ett enda ord. Låt oss först se gesten, sedan hur lite hon själv förstår av den. Frågan blir roligare när hon har slutat härma.')
small(M,194,'002    /    ”VAD BETYDER ENS DET?”')
for j,(code,time0,label,detail) in enumerate([
    ('T1225','0:51,04','Böj','Första slaget på ordet.'),
    ('T1231','0:51,29','Öppna','Fingrarna fjädrar upp igen.'),
    ('T1236','0:51,50','Böj igen','Det andra slaget fullbordar citatet.'),
    ('T1272','0:53,00','Fråga','Nu spelar ögonbrynen resten.')]):
    w=(B-27)/4;x=M+j*(w+9)
    b=shot(code,x,211,w)
    txt(x,b+19,time0,'bold',10.7,red)
    txt(x,b+41,label,'title',17,ink)
    para(x,b+60,detail,w-5,'txt',11.4,14,ink,524)
line(M,536,R,536,border)
step(M,569,'01','Lyssna efter betoningen.','Markera de två slagen när du lyssnar på rösten. Visa hela gesten mellan dem. Här går det elva rutor från första böjningen till den andra.',B,617,12.4)
step(M,649,'02','Låt resten av kroppen hjälpa till.','Börja i blicken. Låt armbågarna leda när händerna går upp. Håll sedan axlarna lugna så att publiken ser vad fingrarna gör.',B,697,12.4)
step(M,729,'03','Flytta rytmen till fönstret.','Emmas knogar träffar glaset vid 2:03,96 och 2:04,21. En bild räcker. Böj den vid handleden och låt handen fjädra tillbaka. Se hur Johan reagerar.',B,778,12.4)
finish()
# 4. Tre bildpar med varsin dramatisk funktion.
start(4,'Vem är roligast just nu?','03   /   KAMERA OCH BERÄTTELSE',True)
head('Vem är roligast just nu?','Rösten kan fortsätta över ett bildbyte. Gå dit en ny tanke blir synlig. Här är tre sätt att hålla ett längre samtal levande.',37)
for j,(left,right,mark,title,body,verb) in enumerate([
    ('T1035','T1064','0:43   /   HALLEN','Följ den som lyssnar.','Vinkningen stannar av. Hon tittar på honom. Han stoppar ner handen i fickan. Rita de två lägena först och låt Flow fylla i rörelsen.','Behåll berättarens röst över minnet.'),
    ('T1803','T1851','1:15   /   GÅRDEN','Backa på motsägelsen.','Ingrid vill inte verka som om hon står och väntar. Från gården ser vi exakt hur hon står och väntar. En råtta stannar och nosar på plåtlisten.','Pröva en helbild när någon förnekar något.'),
    ('T2429','T2470','1:41   /   MOBILEN','Visa hur det gick.','Emma förklarar hur kort klippet är. Låt Johan starta klippet och pausa vid 0:01 av 4:00. Nu kommer poängen medan hon fortfarande pratar.','Ge ögat tid att läsa båda tiderna.')]):
    y=188+j*199
    for m,code in enumerate([left,right]):shot(code,M+m*105,y,97,5)
    x=M+225
    small(x,y+15,mark,ochre)
    txt(x,y+44,title,'title',19.1,linen,cap=R-x)
    para(x,y+67,body,R-x,'txt',12.15,16.3,linen,y+131)
    para(x,y+156,verb,R-x,'bold',11.7,14,ochre,y+172)
    if j<2:line(M,y+185,R,y+185,border)
finish()
# 5. Ett och samma foto, på berättelsens villkor.
start(5,'Låt publiken leta','04   /   BILDEN I BILDEN')
head('Låt publiken leta.','Vi väntar på basisten. Ett foto visar att han sitter på elvan. Hinner vi upptäcka den andra armen innan Ingrid berättar vems den är?')
small(M,196,'002    /    ETT FOTO I TRE UTSNITT')
for j,(code,mark,title,body) in enumerate([
    ('T1514','1:03,08','Hela inlägget','Håll fotot stilla genom ”Hmm…” och frågan. Ser du armen till vänster om basisten?'),
    ('T1550','1:04,58','”Vänta.”','Gå nära på ordet. Låt stolpen och handen leda ögat ner mot triangeln.'),
    ('T1566','1:05,25','”Hans ex?”','Ju säkrare Ingrid låter, desto sämre blir bilden. Visa sedan hur enkel tatueringen är.')]):
    w=(B-24)/3;x=M+j*(w+12)
    b=shot(code,x,210,w)
    txt(x,b+21,mark,'bold',11,red)
    txt(x,b+45,title,'title',18.8,ink,cap=w)
    para(x,b+64,body,w-2,'txt',11.5,15,ink,629)
line(M,639,R,639,border)
txt(M,671,'När får vi gå nära?','title',21,ink)
txt(R,670,'24 BILDER/S','bold',10.3,red,'r')
for a,b,title,shade in [(0,51,'51 rutor   /   Leta',blue),(51,63,'12   /   Zoom',teal),(63,79,'16   /   Pixlar',red)]:
    xx=M+a/79*B
    w=(b-a)/79*B-2
    rect(xx,688,w,32,shade,4)
    txt(xx+w/2,708,title,'bold',10.9,linen,'c',cap=w-3)
para(M,750,'Prova utan ljud. Om du missar handen, vänta med zoomen. Flytta den ett par rutor åt gången tills du hinner upptäcka armen precis före Ingrid.',B,'med',12.4,16.3,ink,778)
finish()
# 6. Arbetsfärger, ljud och text.
start(6,'Ljus, text och ljud','05   /   UTTRYCK OCH TEKNIK')
head('Ljus, text och ljud.','Se till att det ögat söker är lättast att hitta. Ge en enda sak i taget starkast ljus, tydligast rörelse eller en egen ljudaccent.')
w=191;shot('T1407',M,186,w)
x=M+w+23
small(x,199,'002    /    ELVAN I REGNET')
txt(x,227,'Polerade figurer.','title',21,ink)
para(x,249,'Dämpa kornet på figurerna. Behåll fräknar, matta kanter och miljöns korn. Låt det varma ljuset möta blå skuggor. Jämför de tre rummen på sidan 10.',R-x,'txt',12.4,16.4,ink,319)
txt(x,343,'En färg på alla ord.','title',18.5,ink,cap=R-x)
para(x,365,'Välj högst två rader. I 002 ligger textens mitt vid x 501 och y 302. Börja med Helvetica Neue Bold i 65–77 px. Sätt alla ord och räknestreck i samma varmvita ton.',R-x,'txt',12.4,16.4,ink,436)
rect(x,451,R-x,55,'#1B1020',8)
txt(x+(R-x)/2,485,'en bild från elvan.','bold',21,'#FFF7E7','c')
for j,(col,title,code) in enumerate([('#FFF7E7','Text','FFF7E7'),('#FFCB6A','Lampljus','FFCB6A'),('#1B1020','Textplatta','1B1020'),('#162637','Natt','162637')]):
    x0=M+j*(B+4)/4
    rect(x0,550,34,32,col,4)
    if j==0:
        c.setStrokeColor(color(soft));c.setLineWidth(.9);c.roundRect(x0,H-582,34,32,4,fill=0,stroke=1)
    txt(x0+42,562,title,'bold',11.7,ink)
    txt(x0+42,578,'#'+code,'med',10.3,muted)
line(M,610,R,610,border)
txt(M,643,'Vad hör hon i ett pling?','title',20,ink)
para(M,666,'Vid 1:56,50 får basistens sms en änglakör. Låt plinget höras genom klangen. Prova i mono på låg volym. Hörs också nästa svar?',B,'txt',12.6,16.8,ink,711)
rect(M,729,B,44,blue,6)
txt(M+15,756,'1080 × 1920     /     24 bilder/s     /     H.264     /     AAC-stereo     /     Svensk SRT','bold',12.3,linen,cap=B-26)
finish()
# 7. En replik kan få sitt svar flera rutor senare.
start(7,'Mina. Våra.','06   /   001  •  TOALETTKÖN')
head('Mina. Våra.','Emma tar på sig skulden. Ingrid delar den. Håll kvar båda i bild så att vi hinner se hur en replik blir ett beslut.')
small(M,194,'001    /    TEMPO 9 POLERAD    /    BILDEN EFTER ORDET')
for j,(code,mark,title,body) in enumerate([
    ('A4444','3:05,17   /   4444','Ordet','Ingrid säger ”Våra”. Emma håller fortfarande båda burkarna. Låt oss hinna undra om Ingrid menar det.'),
    ('A4464','3:06,00   /   4464','Greppet','Händerna möts kring en burk. Följ kanten med fingrarna. Emma kan släppa så fort Ingrid håller.'),
    ('A4480','3:06,67   /   4480','En var','Nu syns svaret även utan ljud. Klipp tillbaka till vakten först när vi sett båda med varsin öl.')]):
    w=(B-24)/3;x=M+j*(w+12)
    b=shot(code,x,208,w)
    txt(x,b+22,mark,'bold',10.9,red)
    txt(x,b+47,title,'title',19.4,ink)
    para(x,b+68,body,w-1,'txt',11.7,15.2,ink,637)
line(M,645,R,645,border)
small(M,670,'JÄMFÖR MED ASKEN I 002    /    2:20,08')
para(M,699,'Vad delar de egentligen?',B,'title',20,24,ink,706)
para(M,724,'Vi ser att det bara finns en cigg kvar innan Emma frågar om de ska dela. I kön kommer ordet först. På balkongen ser vi föremålet först.',B,'med',12.4,16,ink,748)
txt(M,773,'Prova båda ordningarna i nästa scen. När förstår vi vad vänskapen kostar?','bold',11.6,teal,cap=B)
finish()
# 8. Samma beslut i två olika filmer.
start(8,'Från kö till balkong','07   /   001  +  002  •  REGI',True)
head('Från kö till balkong.','Tre sätt att låta publiken komma på skämtet. Välj ett som passar repliken. Prova först med två stillbilder och rösten kvar.')
for j,(left,right,mark,title,body,verb) in enumerate([
    ('A1122','T2446','001   0:46,75     /     002   1:41,92','Låt oss räkna.','”Typ hundra” visar sig vara 86. Ett jättebra klipp på fyra minuter får en sekund av Johan. Visa siffran där vi redan tittar. Ge oss sedan en blick att läsa.','Hinner du läsa siffran på mobilen?'),
    ('A3795','T1035','001   2:38,13     /     002   0:43,13','Avbryt en rörelse.','Två lyfta ben väntar på ”Tre”. En hand är på väg upp för att vinka. Låt oss förstå vad de tänker göra innan någon kommer emellan.','Behåll både handen och den som ser den.'),
    ('A4950','T1851','001   3:26,25     /     002   1:17,13','Låt platsen svara.','Efter vägran att gå till Sejdeln står glasen redan på bordet. Från gården ser vi hur Ingrid väntar. Klipp förbi beslutet eller backa tills vi ser hela situationen.','Vilken förklaring kan bilden ersätta?')]):
    y=188+j*199
    for m,code in enumerate([left,right]):shot(code,M+m*105,y,97,5)
    x=M+225
    small(x,y+15,mark,ochre)
    txt(x,y+44,title,'title',19.1,linen,cap=R-x)
    para(x,y+67,body,R-x,'txt',12.15,16.3,linen,y+131)
    para(x,y+156,verb,R-x,'bold',11.7,14,ochre,y+172)
    if j<2:line(M,y+185,R,y+185,border)
finish()
# 9. En stillbild med ansiktsriggar. Visa samma utsnitt genom hela svaret.
start(9,'När ansiktena räcker','08   /   001  •  SEJDELN')
head('När ansiktena räcker.','Emma går hellre hem än till Sejdeln. Klipp till glasen på bordet och huvudet i handen. Posen har redan avslöjat hur det gick.')
small(M,190,'001    /    TEMPO 9    /    135 RUTOR MED SAMMA POSE')
w=220
bottom=shot('A5038',M,205,w)
x=M+w+20
for j,(code,mark,label) in enumerate([
    ('A4921','3:25,04','Båda tittar ner mot glasen.'),
    ('A4950','3:26,25','Emma möter blicken och talar.'),
    ('A5006','3:28,58','Ingrid blinkar före sitt ”Mm”.')]):
    y=205+j*135
    # Beskär de färdiga filmrutorna i PDF:en. Blick och mun går att följa i tryck.
    h=91
    c.saveState()
    clip=c.beginPath();clip.roundRect(x,H-y-h,R-x,h,5);c.clipPath(clip,stroke=0)
    shot_width=(R-x)*1080/804
    c.drawImage(photo(code),x-133*shot_width/1080,H-y-shot_width*(1920-798)/1080,shot_width,shot_width*16/9)
    c.restoreState()
    txt(x,y+h+18,mark,'bold',10.7,red)
    txt(x+57,y+h+18,label,'med',11.4,ink,cap=R-x-57)
line(M,617,R,617,border)
step(M,646,'01','Pröva rösten på en stillbild.','Välj en pose där händerna redan har landat. Om en burk måste byta hand som på sidan 7, animera själva överlämningen.',B,702,12.1)
step(M,722,'02','Lås bilden och spela ansiktena.','Fäst riggarna i rätt höjd. Synka munnen med rösten. Ge lyssnaren en egen reaktion. Kontrollera i halvfart att glasögon, händer, ljus och kamera står stilla.',B,783,12.1)
finish()
# 10. Ljus och yta i de granskade klippen.
start(10,'Samma figurer i tre rum','09   /   LJUS OCH PAPPERSKORN',True)
head('Samma figurer i tre rum.','Följ Emmas tröja och Ingrids hår från kön till kafébordet. Vad kommer från pappret och vad kommer från ljuset?')
height=B*1076/1624
c.drawImage(str(docs/'Ljus-001-003.jpg'),M,H-179-height,B,height)
for col,stamp in enumerate(['001   0:04 / 0:32,25','002   0:05 / 0:11','003   0:08 / 0:11']):
    small(M+(col+.5)*B/3,549,stamp,sub,'c')
line(M,570,R,570,border)
step(M,600,'01','Hitta ljuskällan.','I kön faller en sval strimma från dörren. På balkongen syns köket mot den blå gården. På Publik lyser pendlarna över bordet.',B,654,12)
step(M,667,'02','Titta på kinden och väggen.','Välj polished. Dämpa kornet på figurerna. Maska bort miljöns sista kornlager över hår, hud och kläder före beskärning. Spara fräknar och sömmar.',B,721,12)
step(M,734,'03','Klipp från tvåbild till närbild och gest.','Emmas halsskugga följer käken automatiskt och slutar före kragen. När hon vilar i handen finns skuggan redan i bilden.',B,780,12)
finish()
# 11. Ett utskrivbart scenblad med redigerbara AcroForm-fält.
start(11,'Ditt scenblad','10   /   KOPIERA PER SCEN')
head('Ditt scenblad.','Gör en kopia per vändning. Fyll i den här sidan i en PDF-läsare eller skriv ut den. Börja med den exakta repliken och det vi ska upptäcka.')
def field(name,label,x,top,w,h=32,lines=False,info=None):
    txt(x,top,label,'bold',11.6,ink,cap=w)
    c.acroForm.textfield(name=name,tooltip=info or label,
       x=x,y=H-top-h-8,width=w,height=h,fillColor=color(linen),borderColor=color('#C6B391'),
       textColor=color(ink),borderWidth=.75,borderStyle='solid',fontName='Helvetica',
       fontSize=11,maxlen=161 if lines else (82 if w>300 else 37),
       fieldFlags='multiline' if lines else '')
col=(B-14)/2
field('avsnitt','Avsnitt och scen',M,194,col,27)
field('kalla','Källfil och tid från / till',M+col+14,194,col,27)
field('replik','Vem säger precis vad? Vilket ord eller andetag bär poängen?',M,251,B,40,True)
field('vilja','Vad vill personen få oss att tro?',M,321,col,30)
field('upptackt','Vad ser publiken?',M+col+14,321,col,30)
field('fore','Före    /    Räcker en blick? Vad ska röra sig och vad ska stå stilla?',M,381,B,29)
field('pa','På ordet    /    Vilken bild och vilket ljud träffar här?',M,439,B,29)
field('efter','Efter    /    Vem reagerar? Vad behöver vi hinna fatta innan vi klipper?',M,497,B,40,True)
field('foremal','Vem har föremålet först och sist?',M,568,col,29)
field('aterkomst','Vad återkommer i slutbilden?',M+col+14,568,col,29)
field('text','Hur bryter du texten? När får svaret komma?',M,627,B,35,True)
field('ljuskalla','Varifrån kommer ljuset?',M,695,col,27)
field('korn','Vilka rutor visar kind och vägg?',M+col+14,695,col,27)
for j,(key,label) in enumerate([('ljud','Alla ord hörs'),('bild','Bilden bär utan ljud'),('mobil','Läsbart på mobil')]):
    x=M+[0,154,351][j]
    c.acroForm.checkbox(name=key,tooltip=label,x=x,y=H-771,size=15,
        checked=False,buttonStyle='check',textColor=color(teal),borderColor=color('#AB9779'),
        borderWidth=.85,borderStyle='solid',fillColor=color(linen),fieldFlags='')
    txt(x+22,768,label,'med',12.2,ink,cap=R-(x+22))
finish()
c.save()
for f in srcs.values():f.release()
if temp is not None:temp.cleanup()
print(dest)
