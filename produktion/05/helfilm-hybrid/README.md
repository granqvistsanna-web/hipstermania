# Hipstermania · Balkongen · Hybrid

[Nya slutet med Johans röst](slut-johan/README.md) · [Arbetskopia före inspelningen](nytt-slut/README.md) · [Spelare med Hybrid och V3](Balkongen.html) · [Film](Hipstermania-Balkongen.mp4) · [Textad film](Hipstermania-Balkongen-textad.mp4) · [SRT](Hipstermania-Balkongen.srt) · [WAV](Hipstermania-Balkongen.wav) · [Kontaktkarta](Kontaktkarta.jpg)

Den här mappen har den äldre dialogen i slutet, inklusive Ingrids ”Nej”. [Nytt slut med Johan](slut-johan/Balkongen.html) har den nya inspelningen, läppsynk och en extra blick genom rutan. Behåll nytt-slut som underlag för det bygget.

Öppna Balkongen.html i Chrome eller Safari. Spela och pausa med mellanslag, stega med pilarna och byt bild med skift och pil. Välj halvfart i menyn. Växla mellan Hybrid och V3 på samma ruta med bibehållen hastighet och textning.

## Rigg och rörelse

[render.cjs](render.cjs) hämtar triangelnäten och scenkoden från helfilm-v3. Storyboardens frilagda händer, kläder, rekvisita och kroppar styrs i lokala leder. Närbilderna på fimparna, telefonen och överlämningen använder V3:s grepp. Regnet över den torra fonden, glasdropparna, räcket och burken kommer från samma version. Burkens höjd till locket är 1,89 gånger bredden. Färgen är storyboardens gröna.

Framifrån och i trekvart använder Emma och Ingrid samma grundrigg för huvudena från helfilm-v2. Hårets kontur bakom Emmas haka kommer från bob i produktion/04/v11/tiktok/acting.js. [huvud.js](huvud.js) och [match.js](match.js) kopplar riggen till kropp och blick. [hybrid.js](hybrid.js) styr spel och ärmar i bild 06–08. [troja.js](troja.js) och match.js ersätter remmen på Emmas axel med tröjans struktur. Se [jämförelsen av Emma](../prov-06-08-hybrid/Emma.jpg). Ryggar, beskurna huvuden och vissa detaljer i profil behåller storyboardens konturer. Vid stora vinkelskillnader kan skarven mellan tecknat huvud och kläder synas.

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

## Bygg och kontroll

Behåll mapparna helfilm-v2, helfilm-v3, bildmanus, karaktärsmaterialet och produktion/04 i projektet. Installera Node och Playwright med Chromium, Python 3 med Pillow, NumPy och SciPy, ffmpeg med libx264 samt ffprobe. Sätt NODE_PATH till node_modules om Playwright ligger utanför projektet. FONT kan ersätta macOS Arial Bold med en TTF-fil. Spelartester använder Google Chrome.

Kör från den här mappen för att ersätta de lokala exporterna. Bygget använder befintlig WAV, SRT, mun.json och klipp.json. Nytt slut byggs separat.

```sh
bash bygg.sh
bash kontroll-ordning.sh
node granska.cjs
```

Båda filmerna har 3 108 bildrutor vid 24 b/s i 1920 × 1080 med H.264 och AAC stereo 48 kHz. Körtiden är 129,5 sekunder. [Bildrutor.csv](Bildrutor.csv) redovisar munnycklar, trianglar, bildändring och kontakt mot läppen i bild 07. Båda exporterna avkodades. Sju svarta slutrutor, ljudkorrelation 0,99984 mot WAV. Med och utan ljud i normal fart samt i två delar med ljud i halvfart rapporterade Chrome inga tappade rutor. Spelaren testades med alla bildval, stegning, paus, text, halvfart och växling mot V3. Vid upprepad rendering i annan ordning gav alla 17 kontroller samma bild. De 58 kontrollsummorna för V2 och storyboarden stämde.

[Export](granskning/export.txt) · [Uppspelning](granskning/uppspelning.jsonl) · [Ritordning](granskning/ritordning.txt) · [Kontrollsummor](granskning/kallor.sha256)
