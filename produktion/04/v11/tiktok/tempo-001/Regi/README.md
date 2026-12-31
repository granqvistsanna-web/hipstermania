# Regi och omrendering

Kör `bash build.sh` här i projektmappen på Mac. Använd Python 3 med OpenCV, Pillow och NumPy, FFmpeg, Node med Playwright och Chromium samt Helvetica Neue. Bildlagren i ../Bildlager.zip packas upp lokalt vid första körningen. Resultatet skrivs till tempo/001-TikTok-Tempo.mp4 i arbetsmappen. Huvudfilen byts inte ut av skriptet.

## Beroenden

* ../Tidigare/001-Ljus.mp4 innehåller referensljudet och det godkända introt. De 48 första bildrutorna ligger färdigkodade i Bildlager.zip.
* ../../flow-001/Klipp-001/Flow-720p innehåller de nedladdade bilderna. Klipp.csv kopplar tagningarna till filnamnen. Mappen Urval bredvid ger rörelsepunkter, ocklusion och mobilmask i gamla koordinater.
* Bildlager.zip innehåller bakgrunder, inklippsbilder, två halsmasker från originalriggen på Sejdeln samt ljud för kontrollen. De två sittande lagren kommer från seats i scenes/film/sejdeln.js. Kroppen beskärs i lokala koordinater ovanför y=0 respektive y=−13 precis före r.body(p), utan att klippa händer eller glas.
* Verifieringen behöver produktion/001.mp4, 001-TikTok-Tempo.srt och jämförelsen behöver 002-TikTok-Dela-kort.mp4. Stora medier och zippar finns lokalt utanför Git. Lägg dem på samma platser om projektet flyttas.

## Redigera

Använd publicerad bildruta j i tempoFlow.py. tempo/clock001.py mappar j till bildruta q i Tempo. Tiderna tar redan hänsyn till öppningens 36 rutor. tempo/faces.json innehåller spelet för varje ruta. Ändra Ingrids ögon och tunga i tempo/ingrid.js och kör node faces.cjs i tempo innan rendering. Emmas bågar och ögon ligger i film.py, funktionen draw.

sejdeln i tempoFlow.py följer riggens kamera, använder Emma-vila, Emma-tal, Ingrid-vila och Ingrid-lyssna och lägger tillbaka ansikten från samma tidslinje. source720.py väljer källrutor. hair.py stabiliserar återkommande samtal. typotempo.py ritar texten efter sista beskärningen i exportTempo.py.

För en ändring som bara gäller slutscenen i ett redan renderat projekt räcker det att köra `python3 exportTempo.py 3538 5529` följt av `python3 assembleTempo.py`, `python3 verify.py`, `python3 checkTempo.py` och `python3 reviewTempo.py`.
