# Balkongen 005

[Helfilm med ljud](Balkongen-005.mp4) · [Öppningen med Emma](Balkongen-005-Emma.mp4) · [Fönstret och köket](Balkongen-005-fonstret.mp4) · [Tidigare version](../montage-04/README.md)

Kopian följer ljudet, den svenska texten och klippningen i version 004. Den är 2 min 19,5 s lång, 3 348 bildrutor vid 24 b/s, 1920 × 1080. De tre mobilinskotten på sammanlagt 371 rutor kommer från 004, där F04 och F06 T2 redan hade uppgraderats. Övriga 2 977 rutor renderas på nytt.

## Bilder

- Emma har fått en jämnare övergång mellan den tecknade hakan, halsen och kragen i öppningen, dialogen och när hon räcker fram ciggen. Den kraftiga lutningen mot mobilen behåller originalets rörliga kontur.
- 1:46,1. Imman torkas bort i två drag med handen i F06 T2. Den genomskinliga ytan ligger kvar på glaset.
- 1:59,3 och 2:13,1. De båda blickarna in i köket har fått en mjukare, ojämn kant med kondens, fingertoppsränder, regn och rinnande vattendroppar. Det ljusa kaklet, köksbänken och lampan ligger bakom de befintliga figurerna i F09.
- I F03 T2 undviker klippningen råkällans rutor 37–53 där handen hamnar utanför bilden. I F10 T2 förlängs den beskurna ciggspetsen lokalt med papper från ruta 30. Alfafilerna innehåller alla 96 rutor med ursprungligt utsnitt.

## Filer och kostnad

[Källförteckning med filnamn, mått och alfafiler](kallor.json) · [Nedladdningar](../prov/) · [ProRes 4444](../prov/alfa-720p/) · [Tidigare körningar](../Status-omgang-02.md)

Samtliga elva huvudtagningar och fem äldre kroppsklipp ingår. F03, F06 och F10 använder T2. Fjorton nya nedladdningar kompletterar de två från 004. Det är Flows uppskalningar från 360p. Alla källklipp och alfafiler har 96 rutor vid 24 b/s i 720 × 1280 eller 1280 × 720.

Inga nya genereringar, reserver, omtag eller köp. Flow visade inget pris för nedladdningarna. Senaste avlästa saldo var 972 krediter, fyra lägre än de 976 som noterades vid 004. Det går inte att hänföra skillnaden till någon av filerna. Kostnad per export är därför okänd.

## Manus och förslag på extra bilder

[Utkast 4](../../Balkongen-utkast-4.docx) · [Manus som text](../../manus-v4.txt)

Vid första blicken in i köket kan Ingrid säga ”Jävlar va söt han är” tyst, mest för sig själv. Låt publiken se basisten först. Ett möjligt läge är 2:00,0–2:01,6. Emma ropar ”Johan!” vid 2:02,58. Repliken finns i utkast 4 och saknar inspelning. Filmens ljud och text följer fortfarande den tidigare inspelade dialogen.

1. Vid 0:39 går ciggen direkt från Ingrids hand till mungipan. B02 skulle kunna täcka förflyttningen före citationstecknen. Visa bara Ingrid under rörelsen så behöver Emmas sänkta arm inte matchas i klippet.
2. Vid 2:13 står basisten fortfarande med mobilen. I manus drar han upp dragkedjan på jackan. En egen kort tagning med mobilen i ena handen och blixtlåset i den andra skulle ge avskedet en bildmässig förklaring.
3. I manus 5B finns också en skärmdump som Ingrid förstorar och en glimt av Maja och Johan mot kylskåpet. De hör till en annan dialogversion. Planera dem i samband med ny dialog. Mobilbilden kan göras i den befintliga riggen.

## Bygg och kontroll

Kör `bash bygg.sh` med ffmpeg, ffprobe, Python 3, Node och projektets Playwright-miljö. För den här körningen var `NODE_PATH=/tmp/hip29/node_modules`. Skriptet använder de lokala alfafilerna och 004, och skriver bara i denna mapp och en temporär arbetsmapp. Det läser riggen och synkningen på plats. Inga anrop till Flow behövs.

`kontroll.py` verifierar källfilerna. `montera.py` kontrollerar källindex, bildantal och tidsstämplar, jämför ljud och text med 004 och avkodar hela filmen före kopiering. `utdrag.py` gör två kortare versioner med ljud utan ny videokodning.

Slutkontrollen av 005 gick igenom. Samtliga 371 videopaket för mobilinskotten var identiska med 004. Ljud och svensk text hade samma innehåll, start och längd som i 004. Hela filmen avkodades utan fel. Utdragen börjar med bild och ljud vid 0 och innehåller 396 respektive 759 bildrutor.
