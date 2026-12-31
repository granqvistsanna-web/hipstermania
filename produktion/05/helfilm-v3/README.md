# Hipstermania · Balkongen · V3

[Se filmen](Hipstermania-Balkongen.mp4) · [Med svensk text](Hipstermania-Balkongen-textad.mp4) · [Spelare med V2 och V3](Balkongen.html) · [Kontaktkarta](Kontaktkarta.jpg) · [SRT](Hipstermania-Balkongen.srt) · [WAV](Hipstermania-Balkongen.wav)

Öppna Balkongen.html i Chrome eller Safari från den här mappen. Tryck mellanslag för att spela eller pausa. Pil vänster och höger stegar en ruta. Skift och pil går till föregående eller nästa bild. Klicka på en bild i listan för att pausa vid första rutan. **Visa V2** och **Visa V3** behåller samma tid, textval och hastighet. Jämförelsen kräver att syskonmappen helfilm-v2 ligger kvar.

## Titta särskilt på

- Bild 01 och 03 visar den mötande glöden och de två cigaretterna i paketet.
- Bild 07 har en egen rigg för fingrar, handleder och ärmslut. Jämför ruta 869, 899 och 911 för förberedelse, böjning och släpp.
- Bild 10 och början av 16 visar kontakten med burken. Den har fått ett avsmalnande lock, öppningsflik, fot och en förenklad Mariestads-etikett. Höjden till locket motsvarar 1,89 gånger bredden utifrån fotot. Den gröna grundfärgen följer storyboarden.
- Bild 17–19 har samma ljud och pauser som V2. Bild 23 har separata lager för händerna, tummen och den enda cigaretten.

## Hur V3 är byggd

[render.cjs](render.cjs) läser originalen i ../bildmanus/rutor. [mesh.js](mesh.js) triangulerar de frilagda delarna och samplar källans färger och papper i Canvas. [poser.js](poser.js) och [scener.js](scener.js) innehåller masker i originalets 816 × 459, lokala leder, grepp, blickar och regi. [figur.js](figur.js) styr ansikten och tyngdöverföring. [lager.js](lager.js) och [spel.js](spel.js) bygger vidare på provet för 07. [insatser.js](insatser.js) hanterar mobil, askning, kök och överlämning. Figurerna är sammansatta av flera lager. Bakom händer och ansikten används förlängda pappersytor och kompletterande ritade former. Vissa övergångar, särskilt vid ärmar och fingrar, kan fortfarande se kantiga ut.

[rum.js](rum.js) bygger en torr fond för varje utsnitt. Gaturegn, glidande droppar på glas, stänk och droppar under räcket följer bildklockan. Räckets material, glans och spår efter avtorkningen ligger kvar. Enstaka ljusa källpixlar kan finnas kvar längs de frilagda konturerna. De olika storyboardperspektiven flyttar fasta föremål i bild mellan klippen.

[film.js](film.js) kopplar ihop 24 utsnitt. [klipp.json](klipp.json), [mun.json](mun.json), SRT och WAV är identiska med V2. Källrutorna 2568–2579 utgår i klippning B. Munformerna följer de befintliga nycklarna och hörbar dialog. Formen anpassas till varje ansikts skala och vinkel. Några snabba språkljud delar bildruta. Bild 17 och 18 använder egna nycklar för Johan, ”Nä” och ”Nu”. Inga nya röster eller ny musik. 48 kHz stereo ger 2 000 sampel per kanal och bildruta.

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

## Bygg från den här mappen

Använd Node, Playwright med installerad Chromium, Python 3 med Pillow, NumPy och SciPy, FFmpeg med libx264 samt ffprobe. Sätt NODE_PATH till katalogen node_modules med Playwright om den ligger utanför projektet. För text och kontaktkarta används Arial Bold från macOS. FONT kan peka på en annan TTF-fil. Spelartestet använder Google Chrome. Bygget skriver om båda MP4-filerna, spelaren, kontaktkartan och Bildrutor.csv i aktuell mapp. V2 och storyboarden lämnas orörda.

```sh
bash bygg.sh
```

För enstaka provrutor eller en ny manuell export kan du använda följande kommandon. Behåll samma D tills alla 24 delarna är exporterade. För en delrendering anges bildnumren efter film. Det fullständiga bygget ovan rensar sin arbetsmapp vid godkänd kontroll.

```sh
export D="$(mktemp -d /tmp/balkongen-v3-prov.XXXXXXXX)"
node render.cjs still 33 239 869 899 911 1316 2522 2564 3005 3090
node render.cjs film
python3 export.py
python3 qa.py
python3 rutor.py
node kontroll.cjs
node kontroll.cjs play
node kontroll.cjs 07
bash kontroll-ordning.sh
```

## Egen granskning

1. **Placering och form.** Jag kontrollerade poser, fria konturer och rekvisita mot storyboardens 24 utsnitt. Jag tog bort kvarvarande fingertoppar i bilden bakom greppet, korrigerade en avklippt ärm och justerade skarven under Emmas hår.
2. **Rörelse och kontakt.** Jag gick igenom hela filmen i miniatyrserier och närgranskade valda rutor. [Bildrutor.csv](Bildrutor.csv) sparar mätningar per ruta med klippmarkering, antal trianglar, ändring i gråvärde och spårade munöppningar i lokala enheter. Tomt fält betyder att ingen mun mättes. I 07 mäts avståndet mellan cigarettens bas och Ingrids mungipa i bildpunkter. Ruta 886–908 har kontakt. Den andra kontrollen av renderingsordning gav identiska JPEG-filer för 17 rutor efter att kantpixlar i en arbetsyta hade nollställts.
3. **Sammanhang och läsbarhet.** Jag kontrollerade särskilt blickbytet, dörren, de fyra sekunderna med svaret på skärmen, överlämningen och klippet till svart. Den tekniska granskningen avkodar båda exporterna och kontrollerar 3 108 rutor, sju svarta slutrutor, 129,5 sekunder, H.264 i 1920 × 1080 vid 24 b/s och AAC-stereo 48 kHz. Bildkontrollen kombinerar automatiska mätningar, översikter och utvalda förstoringar. Ingen oberoende granskare har bedömt filmen.

### Rig Hero

Jämförelserna gäller två utsnitt ur ruta 899. De är stöd för visuell bedömning. Värdena mäter enskilda egenskaper hos utsnitten och säger inget om läppsynk eller skådespeleri.

| Referens | Likhet | Tillförlitlighet | Tolkning |
| --- | ---: | --- | --- |
| [Balkongen 07](granskning/pose.json) | 80,32 | 65, medel | Händerna sitter i samma område. Böjda fingrar ändrar konturen. Litet referensutsnitt och synlig bakgrund påverkar jämförelsen. |
| [Toalettkön V11c](granskning/stil.json) | 38,29 | 75, medel | Pappersdetaljerna ligger närmare referensen än färgerna. Det varma balkongljuset och fonden ger stor palettskillnad. Palett och detaljmängd räcker inte för en säker bedömning av stil. |

[riggtest.cjs](riggtest.cjs) frilägger Emma i 07 mot transparent bakgrund och mäter helt inneslutna genomskinliga områden i alla 79 rutor. Största området minskade från 533 till 9 px². Gränsen var 12 px². En avsiktligt skadad ruta utlöste kontrollen. Denna mätning gäller bara Emmas siluett i 07. [Mätvärden](granskning/Emma-07.json) · [Godkänd kontroll](granskning/gate.json) · [Avsiktligt fel](granskning/felprov.json)

```sh
node riggtest.cjs
node ../../../.agents/skills/rig-hero/scripts/gate.mjs "$D/normal/metrics.json" --kind move
node riggtest.cjs --fel
node ../../../.agents/skills/rig-hero/scripts/gate.mjs "$D/negativ/metrics.json" --kind move
```

Det sista kommandot ska ge status 1 för den avsiktliga skadan.

[Kontroll av export](granskning/export.txt) · [Uppspelningar](granskning/uppspelning.jsonl) · [Källfiler och V2](granskning/kallor.sha256)

Hela filmen spelades automatiskt i Chrome vid normal hastighet med och utan ljud samt i halvfart med ljud. Efter korrigeringen under Emmas hår upprepades de tre uppspelningarna för bild 07. Chrome rapporterade noll tappade rutor. Slutexporterna avkodades på nytt. Ljudkorrelationen med WAV var 0,99984. Standardavvikelsen över tid i den testade sms-ytan var i genomsnitt 0,01 grånivåer. Spelarens 24 val, stegning, paus, halvfart, text och växling mot V2 testades på slutexporterna. Alla 58 kontrollsummorna för storyboard och V2 stämde.
