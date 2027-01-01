# Hipstermania 001 · Tempo v3

[Se hela filmen](../../../../../001-TikTok-Tempo-v3.mp4) · [Se fem uttryck i v3](001-Mimik-v3.mp4) · [Svensk text](../../../../../001-TikTok-Tempo-v3.srt) · [Jämför ljuset i v2 och v3](001-Ljus-v2-v3.mp4)

Vänster bild i det tysta jämförelseklippet är Tempo v2. Höger bild är v3. Filmen är 3 min 31,042 s i 1080 × 1920, 24 b/s. V2:s stereoljud följer med utan omkodning och SRT-filen är en direkt kopia.

| Tid i v3 | Ljus och mimik |
| --- | --- |
| 00:00 | Pusterviks vinröda neon, varma fönster och mörkblå skuggor. Bildutsnittet kommer från v2:s 48 inledande rutor. |
| 00:02 | Bärnstensljus från vänster i kön och en smal sval kant från höger. Ljuset når kläder och hår. Pappersstrukturen följer huvud och överkropp var för sig. |
| 00:17 | Emma blickar mot burkarna. Båda ler svagt med slutna läppar och blinkar med tre bildrutors mellanrum. Munrörelserna följer fortfarande talet när de ler under replikerna, utan synliga tänder. |
| 00:59 | Emma släpper mobilen med blicken och möter Ingrids ögon innan hon ändrar sig. |
| 01:29 | Kallare stråk vid låset och genom knackningarna. Mer värme under letandet i väskan. |
| 01:50 | Emmas inre bryn höjs på frågan om någon har kollapsat. Ingrid lyssnar. |
| 02:21 | Dörrens blågröna ljus tar över vid kortet och klingar av efter vaktens entré. |
| 03:20 | Tillbaka i neonljuset på gatan. |
| 03:25 | Varmt stearinljus på Sejdeln, med en liten variation i skenet över glasen och bordet. Ingrid svarar med ett litet leende efter sista ”Mm”. |

![Leenden, eftertanke och oro i sex bildrutor ur v3](Mimik-v3.jpg)

## Prov utan figurtextur

[Se filmen utan figurtextur](../../../../../001-TikTok-Tempo-v3-utan-figurtextur.mp4) · [Jämför sex närbilder](001-Figurtextur-v3.mp4)

Kör `bash build.sh --no-character-texture` för en separat export. I jämförelsen syns v3 till vänster och provet till höger. Provet tar bort papperskornen på huvud och kropp samt det extra lagret i Emmas hår. Färg, konturer och struktur i själva tagningarna finns kvar. På Sejdeln ingår figurerna i miljöbilden och får inget eget kornlager i v3. Den scenen är därför oförändrad.

## Polerade färger

[Se den polerade filmen](../../../../../001-TikTok-Tempo-v3-polerad.mp4) · [Jämför med v3](001-Polering-v3.mp4)

Kör `bash build.sh` för standardstilen. `--polish` ger samma resultat och `--paper` återskapar originalet. Standardstilen har samma släta ytor, varmare hudtoner, mjukare guldljus i Ingrids hår och mer kontrast i de vinröda och blå plaggen. Ljuset följer huvudena. I T12 och T43 rensas även gröna rester mellan Emmas fingrar och i Ingrids hår. Vid omstart av ett avbrutet bygge, använd samma temporära katalog och sätt `CHARACTER_LOOK=polished` för färgprovet eller `CHARACTER_LOOK=clean` för enbart släta ytor.

## Bygge

Kör `bash build.sh` härifrån på projektets Mac med samma bildlager och verktyg som för [Tempo v2](../Regi/README.md) och med clang++. Bygget använder filerna i Regi, inklusive uppackade bildlager och Flow-klipp, och läser den lokala v2-exporten för introt och ljudspåret. V3 aktiverar slutna leenden i Emmas och Ingrids riggar. V2:s byggskript behåller sina tidigare inställningar.

Varje körning får en egen temporär katalog. Sökvägen skrivs ut i början. MP4-filerna ligger lokalt utanför Git. För att fortsätta ett avbrutet bygge kan du sätta miljövariabeln `V3DIR` till den katalogen och köra skripten från `render.py` och framåt. Katalogen innehåller också de tillfälliga ansiktsbilderna och den kompilerade ljuskoden. `assemble.py` kontrollerar att befintliga leveransfiler är identiska innan de återanvänds.

- `src.py` läser v2-scenen. `look.py` fångar silhuetter, huvudpositioner och kamerarörelser. `lighting.cpp` beräknar ljus, skuggor och korn före textningen. Originalfärgerna styr maskerna runt fingrarna.
- `expressions.py` styr Emmas ögon, bryn och läppar i filmens bildrutor. `../Regi/tempo/ingrid.js` använder källrutorna och aktiverar den nya mimiken med `--closed-smiles`.
- `render.py` beräknar 37 delar. `assemble.py` verifierar alla videotidsstämplar, ljudpaketens innehåll, längd och SRT samt bokstävernas ljusa innerytor på varje textad ruta.
- `review.py` jämför nedskalade rutor i båda versionerna. `review-movement.py` tar ut rörelseprov i hel och halv fart vid grepp, knackning, dörr och pubklipp. `preview.py` tar källrutenummer som argument för provbilder.
