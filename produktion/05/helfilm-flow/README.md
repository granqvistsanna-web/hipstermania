# Balkongen med hela Flow-figurer

Balkongen-Flow.mp4 är en separat provklippning av helfilm-hybrid/slut-johan. Ljudet ligger kvar i original och svensk text går att välja. Bildfrekvensen är 24 bilder/s i 1920 × 1080.

- Jamforelse.mp4 visar originalet överst och provet underst. Fyra utdrag täcker alla fem rörelser.
- Balkongen-18.mp4 visar bild 17–19 med leendet, mobillyftet och sms:et.
- frilagt innehåller fem 4-sekunders QuickTime-filer med alfakanal i 360 × 640. De har tomma ansikten för återanvändning. Ansiktsdragen ritas först i respektive scen, synkroniserade till replikerna.

| Bild | Rörelse och regi |
| --- | --- |
| 02–03 | Emma håller paketet, öppnar och visar två cigaretter. Rörelsen går baklänges för att stänga paketet. Ingrid håller cigaretten. |
| 05 | Ingrid sänker mobilen. |
| 06 | Emma tar ett bloss vid talpausen. Ingrid håller kvar cigaretten i handen. |
| 08–09 | Ingrid lyfter mobilen igen. Emma lutar sig fram. I 09 är Emmas axel i förgrunden kvar från originalet. |
| 12 | Emma står stilla och Ingrid håller mobilen uppe. |
| 14–15 | Emma håller cigaretten, tar ett kort bloss och sänker handen. Ingrid har armarna nere i 15. |
| 18 | Ingrid tar upp mobilen. Emma lutar sig fram efter ”Nu”. |

Huvud, frisyr, kropp, händer och rekvisita följer källklippen. Riggen lägger på ögon, bryn, Emmas glasögon, näsa, fräknar och mun. För 12 och 14 används viloposer i stället för de tidigare handgesterna. I 03 stannar paketet vid bröstet. Vid klippet från 06 till 07 flyttar cigaretten från Ingrids hand till munnen utan mellanrörelse. Framför allt hår och fingrar blir mjukare än de ritade ansiktsdragen i närbild.

## Bygg om

Kör `./bygg.sh` med Node, Playwright med Chromium, Python 3, ffmpeg och ffprobe. Ange NODE_PATH om Playwright ligger utanför projektet. Med `./bygg.sh --frilagg` återskapas först alfaklippen och huvudspårningen från flow-balkongen/klipp. Detta kräver även NumPy och OpenCV. Inga anrop görs till Flow.

scen.js anger utsnitt, rörelse och tidsstyrning. render.cjs återanvänder hybridfilmens motor. klipp.py sammanfogar scenerna. kontroll.py kontrollerar ljudströmmen och jämför alla bildrutor nedskalade till 256 × 144.

## Ingrid, ansiktsprov

I `ingrid/Ingrid.mp4` visas bild 05 och 18 i följd. I `ingrid/Balkongen-Ingrid.mp4` har bild 02, 03, 05, 06, 08, 09, 12, 15 och 18 den nya Ingrid-riggen. Övriga scener är desamma som i Balkongen-Flow.mp4 och har därmed kvar den äldre näsan där Ingrid syns.

`ingrid.js` styr ögon, fräknar, näsa och läppar. Lyftet och avståndet mellan ögonen utgår från modellbladet och bildmanuset. Läppfärgen och reflexen följer Ingrid i produktion/001.mp4. `har.js` följer det spårade huvudet med en skarp kontur, en pappersyta från knuten, hårslingan framför ögat samt örhängen.

Kör `./bygg.sh --ingrid` för provversionen. Före- och efterbilden jämför mot Balkongen-Flow.mp4 i samma katalog. `./bygg.sh` bygger fortfarande den första versionen.

## Näsa A–F

`ingrid/Nasor.jpg` visar de sex formerna i bild 05. `ingrid/Nasor-18.mp4` visar samtidigt hur alla sex följer huvudet i bild 18. Ingrid.mp4 och Balkongen-Ingrid.mp4 använder A. I ingrid.js ligger alla sex formerna i samma koordinatsystem med den uppdaterade ögonplaceringen. En variant kan väljas vid rendering med exempelvis `NASA=B ./bygg.sh --ingrid`. Läget `NASA=alla` är endast till för jämförelsen i render.cjs med bild 05 och 18.

### B och B+

B+ har samma vinkel och linjebredd som B. Banan är 15 procent längre och bredare, med oförändrad höjd på mittpunkten. `ingrid/Ingrid-B-plus.mp4` visar bild 05 och 18 med B+. I `ingrid/B-och-B-plus-18.mp4` syns B till vänster och B+ till höger. För render.cjs väljer `NASA=B+` den större formen och `NASA=par` jämförelsen.

## Finputsning av Ingrid med B+

Senaste versionen ligger i `ingrid/finputs`. `Ingrid.mp4` visar bild 05 och 18. `Jamforelse.mp4` visar samma utdrag med föregående B+ till vänster och den putsade versionen till höger. `Balkongen-Ingrid.mp4` innehåller ändringarna i de nio Flow-bilderna med Ingrid. Övriga bilder använder tidigare material.

Ögonlocken täcker nu pupillen under blinkningen. Bryn och blick får egna rörelser. Läpparnas mungipor följer med från sluten till öppen mun och reflexen följer underläppen. B+ och ögonens inbördes avstånd har samma mått som i föregående prov. Örhängen, hårslinga och övergången vid hakan är också justerade.

`./bygg.sh --ingrid` renderar i den nya katalogen med B+ som standard. För jämförelsevideon behövs tidigare `ingrid/Ingrid-B-plus.mp4`. De äldre provklippen ligger kvar.

## Emma och Ingrid

I `emma/Balkongen-Emma-Ingrid.mp4` har Emma den nya riggen i bild 02, 03, 06, 08, 12, 14, 15 och 18. Ingrid behåller B+. `emma/Jamforelse.mp4` visar fyra utdrag med förra versionen till vänster och den nya till höger.

Emmas röda läppar, kupidobåge och reflex på underläppen utgår från närbilderna i produktion/001.mp4. I `emma.cjs` följer läpparna samma taldata som tidigare, och ögonlocken täcker pupillerna vid blinkning. I `emma-har.js` följer den ritade hårkonturen huvudspåret. Ytan kommer från Flow-klippet. Handen, cigaretten och paketets lock ligger framför håret.

Kör `./bygg.sh --emma` för den nya versionen. Förutom de vanliga lokala filmfilerna behövs `ingrid/finputs/Balkongen-Ingrid.mp4` för jämförelsen. Masterfilmen och WAV-mixen hämtas från `../helfilm-hybrid/slut-johan/Hipstermania-Balkongen`. MP4 och MOV är lokala filer som projektet undantar från Git.
