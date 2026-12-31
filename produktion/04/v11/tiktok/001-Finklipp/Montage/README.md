# Regi och omrendering

Kör `bash build.sh` här i projektmappen på Mac. Använd Python 3 med OpenCV, Pillow och NumPy, FFmpeg, Node med Playwright och Chromium samt Helvetica Neue. Bildlagren i ../Bildlager.zip packas upp lokalt vid första körningen. Resultatet skrivs till tempo/001-TikTok-Tempo.mp4 i arbetsmappen. Huvudfilen byts inte ut av skriptet.

## Beroenden

* ../Tidigare/001-Ljus.mp4 innehåller referensljudet och det godkända introt. De 48 första bildrutorna ligger färdigkodade i Bildlager.zip.
* ../../flow-001/Klipp-001/Flow-720p innehåller de nedladdade bilderna. Klipp.csv kopplar tagningarna till filnamnen. Mappen Urval bredvid ger rörelsepunkter, ocklusion och mobilmask i gamla koordinater.
* Bildlager.zip innehåller bakgrunder, inklippsbilder, fönstret från originalriggen på Sejdeln samt ljud för kontrollen.
* Verifieringen använder produktion/001.mp4 och 001-TikTok-Tempo.srt. Emmas hår i paper.py använder ruta 143 i produktion/002-TikTok-Dela-kort.mp4. Stora medier och zippar finns lokalt utanför Git.

## Redigera

Använd publicerad bildruta j i tempoFlow.py. tempo/clock001.py mappar j till bildruta q i Tempo. Tiderna tar redan hänsyn till öppningens 36 rutor. tempo/faces.json innehåller spelet för varje ruta. Ändra Ingrids ögon och tunga i tempo/ingrid.js och kör node faces.cjs i tempo innan rendering. Emmas bågar och ögon ligger i film.py, funktionen draw.

Sejdeln använder två sittande tagningar från ../../flow-001/Sejdeln. Ansiktena följer huvudena via seated-flow.json. För att spåra om huvudena kan du köra `python3 trackpub.py` följt av `python3 headpub.py`. Fönstrets rörelse kommer från slut0. I nya tagningar används bara karaktärsrörelser mot greenscreen enligt projektets AGENTS.md.

## Rekvisita

* Kör `node kort.cjs` för att rita om ica-tryck.png i 3200 × 2028. Kortet innehåller enbart stiliserade markeringar för personuppgifter. props.py styr vinklar och grepp, lägger fingrarna framför trycket och tecknar detaljerna i slutlig upplösning. I tempoFlow.py beräknas dörrkarmens position för varje kameravinkel så att kortets hörn kan försvinna in i skarven.
* Kör `node mkcan.cjs` för att hämta burkens tryck från scenes/film/ensemble.js. balm.png är referensen för Försvarets hudsalva. De färdiga bilderna finns redan här.
* Efter ändring av kortet i ett renderat projekt, kör `python3 exportTempo.py 3367 4191` och `python3 exportTempo.py 4191 5324`. För enbart slutscenen kör du `python3 exportTempo.py 5324 5529`. Avsluta med `python3 assembleTempo.py`, `python3 verify.py`, `python3 checkTempo.py` och `python3 reviewTempo.py`.
