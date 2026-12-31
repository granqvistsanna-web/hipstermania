# Bygg Toalettkön

Kör från mappen `001-Finklipp`. En hel byggning skriver om MP4, SRT och leveransprotokoll i denna mapp. Projektets andra 001- och 002-exporter lämnas orörda.

```bash
bash Montage/build.sh
bash Kontroll/granska.sh
```

Bygget använder macOS, Helvetica Neue, Python 3 med NumPy, OpenCV, Pillow och SciPy, Node med Playwright och Chromium samt FFmpeg och ffprobe. Verifierat med Python 3.9.6, NumPy 2.0.2, OpenCV 5.0.0, Pillow 11.3.0, SciPy 1.13.1, Node 24, Playwright 1.49.1 och FFmpeg 9.1. Playwright söks i projektet, via `renders/en-blick/node-path` och i `NODE_PATH`.

## Underlag

- `../tempo-001/Bildlager.zip` och `../flow-001/` räknat från leveransmappen. Kontrollen av röstlägen kräver också `produktion/001.mp4`. Pappersstrukturen hämtas ur `produktion/002-TikTok-Dela-kort.mp4`.
- `cache.py` verifierar 2 590 filer mot `lager.csv` och läser bara in det som saknas eller avviker i den lokala temporärmappen `hipstermania-001-finklipp`. Bildlager, röststam, 52 urval, 67 Flow-tagningar i 720p och två tidigare Sejdeln-tagningar ligger kvar lokalt för nästa byggning.
- `tempo/Tempo2.m4a` är den låsta ljudkällan. `slutljud.py` lägger in 16 AAC-paket från `tempo/slutljud.bin` och återskapar `tempo/Toalettkon.m4a`. Den korta justeringen kan också räknas fram från okomprimerad tempomix och vaktens ursprungliga röstfil med funktionen `recover`.
- `tempo/clock001.py` översätter manusets källruta `j` till leveransruta `q` med `dest(j)`. Båda räknas från noll. Sista ruta i intervall är exklusiv om inget annat anges.

## Scener

`montera.py` samlar scenerna och kontrollerar att alla tidsstämplar följer 24 b/s. `exportTempo.py` lägger på kamera, ljus, effekter och text. `tempoFlow.py` och `spel.py` styr tagningar, viloposer och klipp. Ett klipp får starta senare, sluta tidigare, hoppa över en mellanställning eller ta vägen tillbaka ur en gest. Pauser byggs med viloposer. Inga mellanrutor skapas med övertoning eller optiskt flöde.

- `emma.py`, `kille.py`, `tempo/ingrid.js` och `tempo/blick.js` styr ansikten och ögon. `hair.py` och `paper.py` håller ihop hår, hals, korn och axlar.
- `overlamna.py` använder Emma från T09 eller T39 och Ingrid från T45. `nara.py`, `vaska.py`, `burkar.py`, `salvgrepp.py`, `kortgrepp.py` och `props.py` hanterar placering, kontaktpunkter och fingrar.
- `ansats.py` styr lyften på ett och två. `reflex.py` ger korta ljusaccenter. `typotempo.py` ritar undertexterna.

Efter ett helt bygge kan valda sektioner byggas på nytt. Använd startvärden ur `parts` i `montera.py`. För båda överlämningarna och skålen kör du `bash Montage/build.sh 383 4775`. En ändring i en delad funktion kan kräva fler sektioner. Utan argument byggs allt om.

`Kontroll/granska.sh` lägger en ny kontroll i `Kontroll/Ny-kontroll`. Den tekniska uppspelningen tar ungefär 25 minuter. För att uppdatera spelarens lista efter ändrad klippning, kör `python3 Kontroll/markera.py Kontroll/Ny-kontroll`. De namngivna scenerna i HTML-filen har egna bildrutenummer.
