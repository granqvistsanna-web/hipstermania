# Underlag för 004

Båda filerna som låg på den angivna sökvägen under arbetets första minuter finns här, oförändrade. Första visningen hör till [den tidiga filen](v00/forsta-visningen-60a4dc53.mp4). Jag kunde återfinna en byteidentisk kopia i montage med suffixet 2 efter uppdateringen. Första kontrollsumman finns i [bas.sha256](../kontroll/bas.sha256) från innan bytet. Sökvägen i just den noteringen är historisk.

Efter att det andra bygget hade ersatt filen spelade jag även [v00](v00/Kostymbyxorna-B5-Flow.mp4) i sin helhet. Den blev A och har samma [SRT](v00/Kostymbyxorna-B5-Flow.srt). Bara de 405 avkodade rutorna i bild 09 och 10 skiljer de två arbetskopiorna åt. Inga ändringar i Flow, kod/prov, figurerna eller råtagningarna har gjorts härifrån.

## Så identifierades montaget

| Rutor, inklusive sista | Källor |
|---|---|
| 0–2067 | del0 från omtag. Hund A, Emma B 0–95 och B2 35–95, Ingrid C2 13–34, D 0–95 och D2 0–95 |
| 2068–2472 | nara med omtag efter ändrad huvudkant i B3. Ingrid D3 0–95 följt av Emma B3 0–95 |
| 2473–3475 | del2 från omtag. Kodlagd aska, vagn, rollspel, svart |

[Kontrollen](../kontroll/matcha-v00.sh) jämför alla 3 476 avkodade bilder efter samma sammanfogning som slutkontroll.merge i Flow. Den ger en träff i varje ruta. Den isolerade omrenderingen av nara gav även identisk SHA-256 för hela delfilen. Den första arbetskopian matchade i stället del0, del1 och del2 i varje avkodad ruta. Ett separat försök att återskapa den tidiga exporten genom att köra hela den gamla renderaren från början skiljer sig i 412 avkodade rutor kring närbilderna. Jag utgår därför från de båda sparade MP4-filerna.

De frysta skripten under v00 är källmaterial för läsning. Ursprungliga program har sina gamla skrivvägar kvar. Återbygg bara med den isolerade koden i [QA/kod](../kod). [Bildkontrollen](../kod/kontroll.py) använder manus 13, B5:s egna teckenlager och den sparade SRT-filen. [B5-underlag](../kontroll/b5-v00.sha256) identifierar textkort och ansiktslager. Kör från QA för relativa sökvägar i kontrollsummorna.
