# 002 · Balkongen · Dialog till utkast 3

[Se avsnittet i 9:16](../../../002-TikTok-v3.mp4) · [Svensk text](../../../002-TikTok-v3.srt) · [Lyssna på mixen](../../ljud/002-v3/002.wav) · [Se fönstret](Fonstret.jpg)

Filmen har 3 784 bildrutor vid 24 b/s och varar 2 min 37,67 s. Texten är inbränd och finns även i en separat SRT. Samtliga tre röster kommer från inspelningarna den 30 december 2026 i [ljud/002-v3](../../ljud/002-v3/). Tiderna nedan är lokal tid.

| Roll | Tagning | Antal klipp |
| --- | --- | ---: |
| Emma | Emma 1 kl. 21.54.17 | 23 |
| Ingrid | Ingrid 1 kl. 21.55.39 | 21 |
| Johan | Kalle kl. 21.56.14 | 2 |

De 46 klippen motsvarar de 45 replikerna i [inspelningsmanuset](../../inspelning-002-v3/Alla-repliker.txt). Emma och Ingrid svarar samtidigt på replik 38. I replik 25 används Ingrids hela omtag från 36,06 s i stället för den avbrutna ansatsen. Rösterna behåller sin inspelade hastighet. Regn, rumston och rörelseljud kommer från ljudbygget i helfilm-v2.

| Tid i filmen | Händelse |
| --- | --- |
| 00.17,58 | Emma frågar om de två sista ciggen. |
| 00.35,96 | Lampan och palettbladet syns bakom Emma. |
| 01.12,13 | Ingrid zoomar in på en tatuerad arm i bilden från elvan. |
| 01.24,75 | Ingrid berättar hur det låter när hon frågar om han kommer. |
| 02.08,25 | Emma och Ingrid svarar i kör. |
| 02.36,42 | Ingrid säger ”Hälsa”. |

[repliker.txt](repliker.txt) anger roll, in- och utpunkt i originalinspelningen och text. Tider efter lodstreck markerar nästa text i samma ljudfil. Texterna är lätt redigerade för läsning. P3-klippet följer manusets stavning. [klipp.json](klipp.json) innehåller klipplängder, startbilder, texttider och nivåjusteringar. Munformerna följer de separata röstspårens ljudstyrka och frekvensinnehåll. [Kontrollen](kontroll.json) mäter tidsförskjutning och kan inte bedöma varje enskilt språkljud.

## När Johan öppnar dörren

[Se vändningen i halvfart](Vandning-fore-efter.mp4). Till vänster syns den första renderingen med de nya rösterna, till höger den färdiga. I helfilmen börjar vändningen vid 02.05,79. [vandning.js](vandning.js) följer käken och tinningarna i F07. Ögon, näsa och mun vrids gradvis genom frontläget. För de 55 rutorna kontrolleras att munnen följer rörelsen i sidled utan att hoppa tillbaka.

## Bygg filmen igen

Kör `bash bygg.sh` från den här mappen med samma lokala beroenden som [den polerade versionen](../polerad/README.md) och SciPy. Bygget läser de tre sparade MP3-filerna, räknar om mixen, renderar delarna och kontrollerar MP4 och undertexter. Det gör inga nya röstanrop. D kan ange en tom, absolut arbetsmapp. Använd en egen mapp för varje bygge. Med samma D kan `bash bygg.sh --resume` återanvända förberedda bild- och ljuddata.

[fonster.js](fonster.js) ritar lampan och palettbladet innan regnet läggs på glaset. [regi.js](regi.js) kopplar de nya replikerna till rörelserna i den tidigare klippningen. Där finns även närbilden av mobilen. [format.cjs](format.cjs) använder den stående filmens kamera, figurer och textformat. Fi-dekalen hämtas från montage-04.
