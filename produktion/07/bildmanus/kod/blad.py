from manus import *
from PIL import Image,ImageDraw,ImageFont
a=Image.new('RGB',(1400,1164),'#23171f')
dr=ImageDraw.Draw(a)
def title(x,y,t,k='Arial Bold',size=20,color='#ffb776'):
 dr.text((x,y),t,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/'+k+'.ttf',size),fill=color)
title(30,26,'HIPSTERMANIA     /     004     KOSTYMBYXORNA                                      VASAPLATSEN     /     NOVEMBER 2014')
title(26,69,'Emma och Ingrid','Georgia Bold',50,'#fcf1da')
for i,(no,label,note) in enumerate([(1,'Grundposition','En cigarett var i ytterhanden'),(3,'Blosset','Ingrids fria hand i fickan'),(11,'Askan','Låt tystnaden ligga kvar'),(14,'Steget','Ingrid har fimpat')]):
 x=27+i*340
 a.paste(Image.open('rutor-C/%02d.jpg'%no).resize((324,576),Image.Resampling.LANCZOS),(x,157))
 title(x,751,label,'Georgia Bold',24,'#fcf1da')
 title(x,792,note,'Arial',20)
for x,head,rows in [(27,'EMMA    /    VÄNSTER',['Olivgrön bomberjacka, vinröd tröja och svart kjol.','Svarta strumpbyxor och svarta snörkängor.','Korallröd livmoder på ett ljust nålmärke.','Svart tygpåse med ljus knytnäve i kvinnotecknet.','Runda glasögon, plommonfärgat hår och fräknar.']),(710,'INGRID    /    HÖGER',['Längre än Emma, axlarna vända mot henne.','Jeansjacka med uppvikta ärmar och randig tröja.','Mörk denim, svarta boots och naturvit tygpåse.','Blond knut, lösa slingor, små ringar och fräknar.','Båda händerna i fickorna från och med ruta 13.'])]:
 title(x,867,head)
 for j,line in enumerate(rows):title(x,917+j*40,line,'Georgia',23,'#fcf1da')
a.save('Karaktarsblad.jpg',quality=96,subsampling=0)
out=['# Kostymbyxorna – bildprompter och kontinuitet','[Karaktärsblad](Karaktarsblad.jpg) för 004. Behåll även [Emmas modellblad](../../../characters/emma/sheets/01-Modell.png), [Ingrids modellblad](../../../characters/ingrid/sheets/01-Modell.png) och [ansiktsriggarna](../../../characters/ANSIKTEN.md).','De senare kostymbesluten gäller. Ingen halsduk på någon av dem. Låt märket på jackan skilja sig från trycket på påsen. Byxorna från Monki är kvar hemma. Ingen mobil eller återblick.','## Underlag','[Bildreferenser](referenser/README.md) och [bakgrundsprov A, B och C](Bakgrundsval.jpg). Bilderna av kroppar och kläder har genererats med inbyggda ImageGen. Cigarett och fingrar ligger tillsammans i förlagan. Rök, glöd, aska och spårvagn läggs till i kod. Behåll originalriggarna, det lätt höjda läget för Emmas ansikte och automatisk halsskugga. Figurerna använder polished. Lägg slutkorn på miljön utanför figurernas alfa.','## Miljöbeskrivning för nya bilder','Stående 9:16. Vasaplatsen, sen eftermiddag i november 2014. Snedregn, reflexer på våt asfalt, räls, varm belysning i kuren. Låt ansiktena bryta av mot stora mörka ytor. Håll bakgrunden stilla fram till ruta 13.','B / Skymning i dämpade plommonfärger, förenklade tak, ett fåtal tända fönster, tunna kontaktledningar. Skylt uppe till vänster.','C / Mörkt glas i kuren, en varm ljusremsa till höger, regn i ytterkanterna och en lutande takbalk. Rent mittfält.','## Bildinstruktioner per ruta','Rutorna är komponerade av återanvända figurlager. Följande instruktioner sammanfattar regi och utsnitt för nästa bildprov.']
for d in data:
 n=d['n']
 out.extend(['### '+n+'  '+d['title'],'[B](rutor/'+n+'.jpg) / [C](rutor-C/'+n+'.jpg)   '+d['clock'],'**'+d['shot']+'**  '+d['note']])
out+=['## Sparade originalprompter','De fyra första bildfilerna används i kompositionen. De sista tre är tidigare led i arbetet med kropparna.']
for name in ['Emma-marke','Emma-steg','Ingrid-ficka','Ingrid-gest-ficka','Emma','Ingrid','Ingrid-gest']:
 out+=['### ['+name+'](forlagor/'+name+'.png)','```text\n'+Path('forlagor/'+name+'.txt').read_text().strip()+'\n```']
Path('Bildprompter.md').write_text('\n\n'.join(out)+'\n')
