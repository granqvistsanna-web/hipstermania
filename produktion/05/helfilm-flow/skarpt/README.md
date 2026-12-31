# Balkongen 002 med Flow

[Hela filmen](../../../002-Balkongen-Flow.mp4) har 3 348 bildrutor vid 24 bilder/s. Ljudet och den valbara svenska texten kommer från 002-Emma-Ingrid.mp4. [Utdraget](Nya-tagningar.mp4) samlar tändningen, citationstecknen, askningen, fimpningen, rutan, dörren och slutet.

[Jämför händerna](Hander-fore-efter.mp4) i samma utsnitt och utan ljud. Till vänster syns Glöden, till höger den nya versionen. [Stillbilden](Hander-fore-efter.png) visar hur konturerna i bild 10 ändrats. Skärpningen i skarpa.js arbetar på frilagda lager innan ljus och korn tillkommer. Den kan inte återställa alla detaljer från 360p.

## Klippbeslut

- F03 i bild 07 använder rutorna 0–29 och 56–75. Klipp till närbild vid greppet för att undvika de utsträckta armarna och röken.
- F06 i bild 16 använder öppningsposen och en lokalt animerad ärm med öppen hand. Flow formar annars en ring med fingrarna.
- F07 följer Ingrids vändning i 17 och används även i 21, 22 och 24. F08 ger Johan dörrgreppet och den öppna handen. F10 ger Emma paketet och rörelsen framåt. Där cigaretten går utanför råbilden fortsätter pappret några pixlar i samma vinkel.
- F04, F05 och F09 saknas. Telefonen i 04, 11 och 19 samt köket i 20 och 22d är därför kvar från 002. Bild 13 använder Emmas nya rigg med handen från den tidigare animationen.

Kör `bash skarpt.sh` från helfilm-flow med Node, Playwright, ffmpeg, ffprobe och Python 3. Skriptet använder de fem befintliga frilagda grundklippen och lokala filer i flow-helkropp/prov. Sätt NODE_PATH till katalogen som innehåller Playwright om det är installerat separat. Inga anrop till Flow görs.
