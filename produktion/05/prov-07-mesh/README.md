# Bild 07 · Citattecknen

Öppna [spelaren](Jamfor.html) i Chrome. Välj sida vid sida, V2 eller mesh. Pilarna stegar en ruta. Titta särskilt på bild 46, 59 och 73. Utdraget följer V2 från filmruta 840 till och med 918 vid 24 b/s. Det är ett scenprov med klippgränser, så en upprepning går direkt från slutposen till den första posen.

[Mesh](07-Mesh.mp4) · [Jämförelse](07-Jamforelse.mp4) · [V2](07-V2.mp4) · [Originalruta](../bildmanus/rutor/07.png)

## Teknik

[lager.js](lager.js) avgränsar pappersdelarna i den lokala storyboardrutan på 816 × 459 pixlar. [mesh.js](mesh.js) triangulerar och texturerar dem mot en 1920 × 1080-yta. [spel.js](spel.js) styr ansikte, blick, fingerleder, armbågar, fördröjningar och växling av kontaktpunkt. Maskerade ytor som saknas i källan har kompletterats med samma bilds material. Mobil, greppdetaljer, ögon, mun och rök har separata kontroller. Munspåret och ljudet kommer från V2. Samtliga tre filmer har samma AAC-data. Meshprovet har en egen rigg och storyboardens bildutsnitt. V2:s helfilm är oförändrad.

Bygg från den här mappen med `bash bygg.sh`. Det kräver Node, Playwright med Chromium, Python 3 med Pillow och NumPy, FFmpeg, ffprobe och Arial Bold från macOS. Ange NODE_PATH till Playwright-installationens node_modules. Kör `node prova.cjs` med Chrome för att testa spelaren. Kontrollsummorna och granskningsbilderna gäller den nu levererade versionen.

## Egen granskning

1. **Placering.** Jämfört källan med maximal sträckning och [citatposen](granskning/m59.jpg). Friläggningen lämnade två fingertoppar i fönstret i det första provet. Bakgrunden korrigerades och fingertopparna fick rundade avslut.
2. **Kontinuitet.** Kontrollerat [alla 79 rutor](granskning/sheet.jpg) och [skiftet vid munnen](granskning/skifte.jpg) i större format. Cigaretten följer mungipan från lokal ruta 46. Greppet döljer munnen kort. Vid återgången är högerhanden på väg tillbaka när V2:s klippgräns nås.
3. **Sammanhang.** Kontrollerat normal hastighet, halvfart, loop och stegning i Chrome. Jämfört med Toalettkön V11c. Profil och pappersdetaljer känns igen, men färgen är varmare och handen mer kantig. Vid eventuell vidareutveckling bör greppet vid munnen vridas en aning nedåt och hudtonen provas i samma ljus som V11c. Underkroppen ligger utanför bilden.

## Rig Hero · lokal jämförelse av ruta 59

Båda referenserna är registrerade för granskning. Måtten är beskrivande och avser utsnitt av en stillbild.

| Referens och roll | Likhet av 100 | Evidens av 100 | Begränsning och synlig skillnad |
| --- | ---: | ---: | --- |
| [balkong07-citat · pose](granskning/a.json) | 81,81 | 65, medel | Kort bildsida under 256 pixlar och bakgrunden ingår. Handledernas vinklar och fingrarnas krökning skiljer sig lite. |
| [toalettkon-v11c-ingrid · stil](granskning/b.json) | 38,66 | 75, medel | Palett och detaljgrad räcker inte för att avgöra stil. Detaljvärdet är 82,43 och palettvärdet 15,09. Balkongens kindton är rödare och bakgrunden mörkare. |

[Kontrollsummor](Kontrollsummor.txt) · [Rörelsespår](granskning/motion.json)
