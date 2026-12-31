# Hipstermania · Balkongen

Scen 05, Majorna hösten 2014. Speltid 2 min 9,5 s. Klippning B lämnar en halv sekund åt leendet innan det börjar surra.

[Spela lokalt](Balkongen.html) · [Film](Hipstermania-Balkongen.mp4) · [Svensk text i bild](Hipstermania-Balkongen-textad.mp4) · [SRT](Hipstermania-Balkongen.srt) · [Stereomix](Hipstermania-Balkongen.wav) · [Kontaktkarta](Kontaktkarta.jpg)

Öppna HTML-filen i Chrome eller Safari från samma mapp som filmerna. Klick på en bild pausar vid första rutan. Mellanslag spelar och pausar. Pil vänster och höger stegar en ruta. Skift och pil byter bild. Textknappen växlar fil med bibehållen position. Välj ½ × för halvfart.

## Klippning

Alla tider är minuter, sekunder och bildrutor vid 24 b/s. Räkningen börjar på noll. Ut är första rutan i nästa klipp. Klippgränserna följer rösterna, med bland annat ölrepliken i 08, Ingrids fråga i 14 och ”Du!” i 24.

| Bild | In | Ut | Första ruta | Antal |
| --- | --- | --- | ---: | ---: |
| 01 · Glöden | 00:00:00 | 00:03:00 | 0 | 72 |
| 02 · Om Johan frågar | 00:03:00 | 00:07:00 | 72 | 96 |
| 03 · Två kvar | 00:07:00 | 00:15:00 | 168 | 192 |
| 04 · Skickat 00.18 | 00:15:00 | 00:18:00 | 360 | 72 |
| 05 · Vill du gå? | 00:18:00 | 00:24:00 | 432 | 144 |
| 06 · Diskussionen | 00:24:00 | 00:35:00 | 576 | 264 |
| 07 · Citationstecknen | 00:35:00 | 00:38:07 | 840 | 79 |
| 08 · Hans öl | 00:38:07 | 00:45:00 | 919 | 161 |
| 09 · Bilden från elvan | 00:45:00 | 00:53:00 | 1080 | 192 |
| 10 · Samma burk | 00:53:00 | 00:57:00 | 1272 | 96 |
| 11 · Frågetecknet | 00:57:00 | 01:02:15 | 1368 | 135 |
| 12 · Det vet ju inte han | 01:02:15 | 01:07:00 | 1503 | 105 |
| 13 · Så bra på att förklara | 01:07:00 | 01:16:02 | 1608 | 218 |
| 14 · Vad skickade du? | 01:16:02 | 01:26:15 | 1826 | 253 |
| 15 · P3-klippet | 01:26:15 | 01:38:00 | 2079 | 273 |
| 16 · Rundeln | 01:38:00 | 01:43:00 | 2352 | 120 |
| 17 · I kör | 01:43:00 | 01:46:00 | 2472 | 72 |
| 18 · Leendet | 01:46:00 | 01:48:12 | 2544 | 60 |
| 19 · Svaret | 01:48:12 | 01:52:12 | 2604 | 96 |
| 20 · I köket | 01:52:12 | 01:55:12 | 2700 | 72 |
| 21 · Johan! | 01:55:12 | 01:58:12 | 2772 | 72 |
| 22 · Han kan väl komma ut? | 01:58:12 | 02:04:12 | 2844 | 144 |
| 23 · Varsågod | 02:04:12 | 02:06:11 | 2988 | 47 |
| 24 · Hälsa | 02:06:11 | 02:09:12 | 3035 | 73 |

Bild 16 har ett internt klipp från fimparna till ryggarna vid ruta 2383. Handtaget går ned före öppningen. I 17 börjar Johan på 2487 och båda rösterna på 2520. Det färdiga leendet ligger på 2564–2575. Surret börjar på 2576, ”Nu” på 2587 och lästiden är 2604–2699. Basisten visas först på 2700. Ingrid säger ”Hälsa” från 3088. Svart från 3101 till och med 3107 medan sista stavelsen klingar ut.

## Redigera

- [tider.py](tider.py) läser klipplistan, rösternas tidslinje och originaltexten. Den skapar [klipp.json](klipp.json) och 55 textblock. Regin använder ursprungliga bildrutor i 130-sekundersversionen. B tar bort källrutorna 2568–2579 i en tyst del av dialogen. Samma omräkning gäller bild, ljud, spelare och text.
- [scen.js](scen.js) väljer scen med en absolut bildklocka. [rum.js](rum.js) bygger separata lager för kök, vått och avtorkat glas, dörr, regn, räcke och burk i 816 × 459 scenenheter. Slutbilden ritas på en 1920 × 1080 Canvas. Slumpen för väder, papper och ljud har fasta frön.
- [rigg.cjs](rigg.cjs) hämtar huvudena från Toalettkön, glasögonmaterial från originalcellerna, studions fräknar, V11c:s kostym och filmens munformer. [bild.js](bild.js) sköter överkropp, närbilder och mobil. [kontakt.js](kontakt.js) håller handleden vid rekvisitan och beräknar armbågen från axel, handled och önskad böjning. Höger och vänster avser bilden.
- [dialog.js](dialog.js) regisserar 01–15. [slut.js](slut.js) sköter ryggar, avtorkning, kök, överlämning och slutljus. [spel.js](spel.js) innehåller Johan, samspelet i 17–19 och provets specialritade munspår. Inga storyboardrutor ingår i renderingen.
- [tal.py](tal.py) förenar manuella frasankare och förenklade uttalsföljder med nivå och diskant i den befintliga rösten. [mun.json](mun.json) innehåller roll, öppning, halvbredd, tänder och tunga. B markerar läppslut, F kontakt med underläppen. Snabba stavelser delar ibland munform. Enstaka repliker har särskilda nycklar.
- [ljud.py](ljud.py) använder originalmixen från 40 tagningar, inklusive Kalle som Johan. Råtagning 36 har redan trimmats i originalmixen. Kökssorlet kommer från projektets korridor.wav. Regn, stad, kläder, ärm, bloss, burk, kartong, handtag och vibration skapas lokalt. Ingen musik eller ny röstgenerering. Mixen är 48 kHz, stereo, 16-bitars PCM med 6 216 000 sampel per kanal och 2 000 sampel per bildruta. Uppmätt nivå är −15,0 LUFS integrerat och −0,7 dBTP.
- [render.cjs](render.cjs) matar JPEG-bildrutor från Chromium direkt till FFmpeg per klipp. [export.py](export.py) sammanfogar klippen, lägger till AAC och skapar ett separat svenskt textlager för den textade MP4-filen. Båda använder H.264, yuv420p, BT.709, 1920 × 1080, 24 b/s och AAC-stereo 48 kHz. [spelare.mall](spelare.mall) och [spelare.py](spelare.py) bygger den lokala HTML-filen.

## Bygg i projektet

Behåll katalogstrukturen med originalen i characters, scenes och produktion/04 samt syskonmapparna i produktion/05. Använd Node, Playwright med installerad Chromium, Python 3 med NumPy, SciPy och Pillow samt FFmpeg med libx264 och ffprobe. Verifierat på macOS med Node 24, Playwright 1.49.1, NumPy 2.0.2, SciPy 1.13.1, Pillow 11.3 och FFmpeg 9.1. Text och kontaktkarta använder Arial Bold från macOS. Miljövariabeln FONT kan ange en annan TTF-fil.

Kör från den här mappen. Bygget skriver om leveransfilerna i aktuell mapp, visar diskutrymme och rensar sin temporära katalog efter godkänd kontroll. För att behålla flera versioner, kopiera först hela mappen till en ny syskonmapp. Alternativ A byggs där med `PAUS=A bash bygg.sh` och har 24 rutors leende. Klipptabellen ovan gäller B.

```sh
export NODE_PATH="$(cat ../../../renders/en-blick/node-path)/node_modules:$PWD/../../../node_modules"
bash bygg.sh
```

Med en egen Playwright-installation kan NODE_PATH i stället peka på dess node_modules. För enskilda rutor i B och verifiering av spelaren med lokalt installerad Google Chrome används följande kommandon.

```sh
export D="$(mktemp -d /tmp/balkongen-granskning.XXXXXXXX)"
node render.cjs still 33 218 895 1317 2522 2569 2645 3006 3100
node kontroll.cjs
node kontroll.cjs play
bash kontroll-ordning.sh
```

JPEG och skärmdumpar hamnar i D. En isolerad omrendering kan göras med exempelvis `node render.cjs film 6 7`. Samtliga 24 klipp måste finnas i D för `python3 export.py`. Kör därefter `python3 qa.py` för kontroll och kontaktkarta.

## Genomförd kontroll

- Jämfört 24 separata storyboardbilder, båda klippningarna av provet och de redigerbara riggarna. Lyssnat på hela originaldialogen och den färdiga mixen. De två rösterna i ”Nä” ligger kvar tillsammans. Ingen tonhöjds- eller tempoförändring av de inspelade rösterna.
- Granskat hela filmen med bildserier och närmare utsnitt av bland annat glöden, paketet, citattecknen, burken, avtorkningen, blickriktningen före surret, handbytet och sista stavelsen. Kört automatisk uppspelning i Chrome från start till slut vid 1 ×, ½ × och 1 × utan ljud. Alla tre passerade 24 bilder utan rapporterade avbrott eller tappade videorutor. Bildgranskningen bygger på urval och mätningar. Snabbt tal har förenklad läppsynk och händerna byter tecknad pose vid vissa grepp.
- Flyttat paketet ut från glasögonen, särat fingrarna i citattecknen, korrigerat ärmarnas riktning och Johans entré, gjort basistens mobil tydligare samt dämpat metall och tyg. Ett test i omvänd renderingsordning hittade en kantrest i bild 06 och 07. Båda fick nytt utsnitt och ny rendering. Kontrollen av 17 rutor i två olika ordningar gav sedan byte-identiska JPEG-filer. Spelat de ändrade klippen igen med samma tre hastighets- och ljudval.
- Avkodat båda filmerna och kontrollerat antal rutor, varaktighet, bildvariation i varje klipp, sms-ytans stabilitet, svartklipp och överensstämmelse mellan WAV och AAC. [qa.py](qa.py) utför kontrollerna och bygger kontaktkartan ur filmen. [kontroll.cjs](kontroll.cjs) provar alla bildval, stegning, paus, textväxling och hastighet i den lokala spelaren.
