# Regi och omrendering

Kör `bash build.sh` här i projektmappen på Mac. Använd Python 3 med OpenCV, Pillow, NumPy och SciPy, FFmpeg, Node med Playwright och Chromium samt Helvetica Neue. Bildlagren i ../Bildlager.zip packas upp lokalt vid första körningen. Resultatet skrivs till tempo/001-TikTok-Tempo.mp4 i arbetsmappen. Huvudfilen byts inte ut av skriptet.

## Beroenden

* Ljud-Tempo.zip i mappen ovanför innehåller de tre ljudlagren och deras nivåer. tempo/sound.py använder samma klipplista som animationen. De 48 första bildrutorna ligger färdigkodade i Bildlager.zip.
* ../../flow-001/Klipp-001/Flow-720p innehåller de nedladdade bilderna. Klipp.csv kopplar tagningarna till filnamnen. Mappen Urval bredvid ger rörelsepunkter, ocklusion och mobilmask i gamla koordinater.
* Bildlager.zip innehåller bakgrunder, inklippsbilder, fönstret från originalriggen på Sejdeln samt ljud för kontrollen.
* Verifieringen använder produktion/001.mp4 och 001-TikTok-Tempo.srt. Emmas hår i paper.py använder ruta 143 i produktion/002-TikTok-Dela-kort.mp4. Stora medier och zippar finns lokalt utanför Git.

## Redigera

Använd publicerad bildruta j i tempoFlow.py. tempo/clock001.py mappar j till bildruta q i Tempo. Tiderna tar redan hänsyn till öppningens 36 rutor. tempo/faces.json innehåller spelet för varje ruta. Ändra Ingrids ögon och tunga i tempo/ingrid.js och kör node faces.cjs i tempo innan rendering. Emmas bågar och ögon ligger i film.py, funktionen draw.

Sejdeln använder tagning A från ../../flow-001/Sejdeln. Den andra tagningens nick utgår. Ingrids kropp är stilla och riggen sköter blick, blinkningar och mun. Ansiktena följer huvudena via seated-flow.json. För att spåra om huvudena kan du köra `python3 trackpub.py` följt av `python3 headpub.py`. Fönstrets rörelse kommer från slut0. I nya tagningar används bara karaktärsrörelser mot greenscreen enligt projektets AGENTS.md.

## Rekvisita

* Kör `node kort.cjs` för att rita om ica-tryck.png i 3200 × 2028. Kortet innehåller enbart stiliserade markeringar för personuppgifter. props.py styr vinklar och grepp, lägger fingrarna framför trycket och tecknar detaljerna i slutlig upplösning. I tempoFlow.py beräknas dörrkarmens position för varje kameravinkel så att kortets hörn kan försvinna in i skarven.
* Kör `node mkcan.cjs` för att hämta burkens tryck från scenes/film/ensemble.js. balm.png är referensen för Försvarets hudsalva. De färdiga bilderna finns redan här.
* Efter ändring av kortet i ett renderat projekt, kör `python3 exportTempo.py 3367 4191` och `python3 exportTempo.py 4191 5180`. För enbart slutscenen kör du `python3 exportTempo.py 5180 5529`. Avsluta med `python3 assembleTempo.py`, `python3 verify.py`, `python3 checkTempo.py` och `python3 reviewTempo.py`.

## Version 3 min 31 s

48 kortade tidsintervall i tempo/clock001.py ger 5 065 rutor. Vid ändring av tider, bygg om både ljud, bild och svensk text med build.sh. Den förra exporten finns i Tidigare/001-Fore-tempo2.mp4 tillsammans med sin SRT. Tiderna för skål, första knackning, vinkelråd och Sejdeln är nu ungefär 0:17, 1:32, 2:25 och 3:25.

* paper.py avgränsar håret före ljussättning med färgen i råbilden. Skålen använder mun och ögon i film.py och tempo/ingrid.js samt två reflexer i effects.py.
* T12 håller ihop Emmas gest efter låset. T30 och T31 har justerade glasögon, blick, näsa och höjd. T37 och T38 är befintliga tagningar med riggstyrd blick. T43 har ett nytt ansiktsfäste på promenaden.
* Förslaget till starkare kortgest finns i ../../flow-001/Kortprov. För att återskapa provet efter byggning, kör `(cd tempo && node tilt.cjs)` och sedan `python3 proof.py`. Använd enbart de tre Flow-bilderna med tom hand vid eventuell ny tagning. Provbilderna är separata från filmen.

## Polering av 001 · Tempo v2

* `spectacles.py` följer [Emmas modellblad](../../../../../../characters/emma/sheets/01-Modell.png). Centrum ligger vid ±28,85, radien är 25,5 och linjebredden 5,9. Mönstret ligger fast i bågarna. `paper.py` dämpar kornen i pagen och tonar ut dem före hårtopparna på gatan.
* `slots-tracks.json` innehåller sigillets x och y, diameter och vinkel i grader per källruta. `labels.py` ritar trycket efter kamerarörelsen med händer och dragkedja framför. I täta grepp utgår den lilla raden under SLOTS. `props.py` ritar hela burkarna i T28 och T34. T34 har egen placering även när kortet syns.
* Vid 0:11 börjar T07 med remmen på plats. Vid 2:34 använder `latch.py` samma låssida i alla utsnitt. Handen och kortet följer underarmen. Vid 2:52 håller T38 den sänkta posen från ruta 41 på båda sidor om burkbilden.
* V2 har samma 5 065 rutor och samma 110 textblock som Tempo. Leveransen använder den tidigare exportens AAC-spår. Kör `bash build.sh` för att återskapa hela filmen från bild- och ljudlagren.
