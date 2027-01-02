# Hipstermania · Emmas halsskugga i 001–003

| Film | Klippning | Undertext | Före ljusändringen |
| --- | --- | --- | --- |
| [001 Toalettkön](001-Toalettkon-v21.mp4) | Tempo 21 | [SRT](001-Toalettkon-v21.srt) | [Original](../001-TikTok-Tempo-v21-polerad.mp4) |
| [001 Toalettkön](001-Toalettkon-v20.mp4) | Tempo 20 | [SRT](001-Toalettkon-v20.srt) | [Original](../001-TikTok-Tempo-v20-polerad.mp4) |
| [001 Toalettkön](001-Toalettkon-v19.mp4) | Tempo 19 | [SRT](001-Toalettkon-v19.srt) | [Original](../001-TikTok-Tempo-v19-polerad.mp4) |
| [001 Toalettkön](001-Toalettkon-v16.mp4) | Tempo 16 | [SRT](001-Toalettkon-v16.srt) | [Original](../001-TikTok-Tempo-v16-polerad.mp4) |
| [001 · Toalettkön](001-Toalettkon.mp4) | Tempo 15 | [SRT](001-Toalettkon.srt) | [Original](../001-TikTok-Tempo-v15-polerad.mp4) |
| [002 · Balkongen](002-Balkongen.mp4) | Tempo 14 | [SRT](002-Balkongen.srt) | [Original](../002-TikTok-Tempo-v14-polerad.mp4) |
| [003 · Lista](../06/ljus-003/v10/003-Lista.mp4) | Klippning 10 | [SRT](../06/ljus-003/v10/003-Lista.srt) · [Film utan text](../06/ljus-003/v10/003-Lista-utan-text.mp4) | [Original](../06/review-v10/003-Lista.mp4) |

## 001 i sju delar

[Sju TikTok-klipp från Tempo 21](001-TikTok/README.md)  
[Omslag](001-TikTok/Omslag.jpg)  
[Inläggstexter](001-TikTok/Inlagg.txt)  
[Svenska undertexter](001-TikTok/Text/)

## 002 · Fem delar

[Två kvar](002-TikTok/002-01-Tva-kvar.mp4) · [Typ nio gånger](002-TikTok/002-02-Typ-nio-ganger.mp4) · [Bara en arm](002-TikTok/002-03-Bara-en-arm.mp4) · [Vad skickade du då?](002-TikTok/002-04-Vad-skickade-du-da.mp4) · [Hälsa](002-TikTok/002-05-Halsa.mp4)

[Text per del](002-TikTok/Text/) · [Omslag och tidigare versioner](../002-TikTok-v14/README.md). De fem delarna följer helfilmen från första till sista bildrutan. Varje del har kvar sin egen ljudström.

## 003 · Tre utdrag

[Djungeltrumman](../06/ljus-003/v10/Djungeltrumman.mp4) · [Emma 11](../06/ljus-003/v10/Emma-11.mp4) · [Anton](../06/ljus-003/v10/Anton.mp4)

## Följ kanten under hakan

[Se alla tre filmerna sida vid sida i normal fart och halvfart](Kakkontroll-001-003.mp4). Utsnitten kommer från de exporterade filmerna. Först syns kön i 001 Tempo 19, paketet i 002 Tempo 14 och pekningen i [003 Final Polish](../06/flow/lista-v9/Tempo/Final-Polish/003-Lista.mp4). Därefter syns vändningen, huvudlutningen och Emmas rörelse mot Ingrids axel i 003 klippning 10. Jämförelsen är ljudlös.

I 001 tar den målade skuggan över i ruta 2871. Den extra skuggan ska förbli avstängd genom vändningen. I 002 ska skuggan följa lutningen genom ruta 2749. [Testet](test_standard.py) följer båda förloppen med samma färgomvandling som MP4-exporten.

![Samma ruta före och efter i varje avsnitt](../recept/Hals-001-003.jpg)

Bilderna visar ruta 268, 120 och 2 940 i respektive film, räknat från noll vid 24 bilder/s. I 001 och 002 ändras ljuset på halsen. I 003 syns också [justeringen av färg och papperskorn](../recept/Ljus.md).

* I Tempo 15 av kön följer skuggan Emma när kameran flyttar sig. Vid 2:01,25 börjar hon vända sig. Då tar den målade skuggan över. Vid 2:12,29 går den gröna tuben framför halsen.
* På balkongen passerar paketet under hakan vid 0:12,33. Behåll färgen på locket. När Emma lutar huvudet vid 0:53,50 följer skuggans vinkel med.
* På Publik syns käkens kant vid 2:02,50. Behåll ljuset närmast kragen och låt skuggan försvinna in i den målade skuggan när Emma lutar sig mot Ingrid.

Från Tempo 16 kommer vändningen och tuben 1,75 sekunder tidigare. Spåraren läser de färdigklippta bilderna.

## Automatisk spårning

[Se sju sekunder utan och med automatisk skugga](Kaksparning-001-003.mp4). Vänster sida visar förlagan. Följ vändningen i 001, paketet framför halsen i 002 och lutningen mot Ingrids axel i 003.

I nya filmer hittar [spåraren](../emmajaw.py) käken i själva bilden. Inga tidskoder eller CSV-filer behövs. Använd Python 3 med NumPy och OpenCV. Kör från projektroten. Anropa funktionen en gång per oskuggad bild när glasögonen är på plats. Lägg på rekvisita och beskär efteråt.

```python
from produktion.characterlook import shade_emma_neck
from produktion.emmajaw import Tracker

tracker = Tracker()
for image in frames:
    shade_emma_neck(image, tracker=tracker)
```

Funktionen ändrar bilden på plats. Använd ett eget spår per bildföljd. För en stillbild eller rutor som renderas i valfri ordning räcker `shade_emma_neck(image)`. Skicka vid behov `visible=alpha` med värden från 0 till 1 för synlig hud. Om ansiktet har en ny vinkel som inte känns igen kan du ange `x, y, width` i pixlar och `tilt` i radianer för just den rutan. En negativ bredd spegelvänder skuggan.

För en renderare som levererar oskuggad MP4 kan bygget använda samma spårning via FFmpeg och ffprobe. Välj ett nytt filnamn. Underlaget ska ha fast bildfrekvens, start på noll, BT.709 med begränsat omfång och yuv420p. Bilden kodas om när skuggan tillkommer. Ljud och undertexter kopieras. Hoppa över steget för redan ljussatta klipp.

```sh
python3 -B produktion/ljus/skugga.py in.mp4 ut.mp4
python3 -B produktion/ljus/test_standard.py
```

[Formproven](emma.npz) innehåller tio små utsnitt av grönkanalen, 61 × 49 pixlar. Förlagorna är 001 Tempo 15 (ruta 268, 4972 och 1968), 002 Tempo 14 (120 och 1297) och 003 (upprätt, lutning mot axeln i ruta 4 och 20, handen vid kinden och vila mot axeln i ruta 26). De två sista poserna hjälper spåraren att känna igen en täckt hals. Kontrollera att skuggan sitter kvar under hakan vid rörelse och att den släpper när den målade skuggan tar över.

## Bygg och kontrollera

[Figurinställningen](../character-look.json) slår på Emmas halsskugga i det polerade utförandet. I 001 och 002 utgår spårningen från separata underlag utan tillägg. Ljusversionen behåller originalets ljud och texttider. I 003 får figuren skuggan direkt på sitt lager. Gör samma sak i nya avsnitt med [den gemensamma funktionen](../characterlook.py).

Kör från projektroten med Python 3, NumPy, OpenCV, FFmpeg och ffprobe. Använd de angivna originalen. För att bygga om hela 003 följer du [instruktionen för klippning 10](../06/ljus-003/README.md) före utdragen.

```sh
python3 -B produktion/ljus/skugga.py 1
python3 -B produktion/ljus/skugga.py 2
python3 -B produktion/ljus/002-TikTok/Kortklipp/klipp.py
python3 -B produktion/ljus/utdrag.py
python3 -B produktion/ljus/kontroll.py
```

De tidigare mätningarna för [001](001-v15.csv) och [002](002-v14.csv) finns kvar för jämförelse. Renderaren hittar käken utan att läsa dessa filer. Varje rad anger bildruta, käkhörnets x och y i 360 × 640, halsbredd i samma skala, lutning i radianer och styrka. Negativ bredd spegelvänder skuggan. Rutor utan tillägg saknar rad. [Skuggan](skugga.py) följer käken och avgränsas med hudfärgen.

[Kontrollen](kontroll.py) jämför alla bildtider, AAC-paketens innehåll och starttider, avkodat ljud och separata undertexter med respektive original. Den jämför dessutom varje kodat bildpaket i de sju delarna av 001, de fem delarna av 002 och de tre utdragen ur 003 med respektive helfilm. De tre separata kortklippen i 002 har egna klippgränser och ljudtoningar.
