# 001 · Montageunderlag

Kör `python3 bygg.py` i den här mappen för att skriva en ny film till `Ny-export.mp4`. Du behöver Python 3, NumPy, OpenCV, FFmpeg och ffprobe. Låt mappen ligga kvar i `flow-001/Helfilm`. Bygget läser originalet i `produktion/001.mp4`, öppningen i `flow-001/Klipp-001/Prov/001-Flow.mp4` och de tysta klippen i `flow-001/Klipp-001/Urval`. Inga nya Flow-anrop görs.

## Ändra ett klipp

`hel.py` innehåller monteringen i funktionen `compose(j,orig)`. Variabeln j är bildrutan i den publicerade filmen, med start på 0. Variabeln i är motsvarande ljudruta efter tidsmappning. Varje intervall slutar före nästa angivna ruta. `film.py` ritar ansikten för Emma och Ingrid. Funktionen `male` i `hel.py` ritar de övriga talande rollerna.

| Första ruta | Innehåll |
| --- | --- |
| 0 | Öppning och samtalsprov med Pustervik |
| 1017 | Samtal, mobil och reaktioner |
| 2359 | Lås, knackningar, kön och kortet |
| 4117 | Knän, vakten, ölen och gatubilden |
| 5324 | Originalets sittande scen på Sejden och svartslut |

Efter ett första bygge räcker exempelvis `python3 bygg.py 2359` för att rendera om delen från låset till före knälyftet. Ange flera startnummer om en ändring påverkar flera delar. Kör utan argument efter ändringar i gemensamma funktioner.

## Bild och ljud

I `full` ligger bildlistan från planeringen, huvudspåren, ansiktsposerna, skärmgrafiken och kamerans tidsmappning. Planens rader för hållbilder visar avsikten. Det är `hel.py` som avgör vilket klipp och vilken källruta som faktiskt används. `miljo.mp4` är en komprimerad följd av bakgrundsbilder som indexeras av `ids`. Omrendering kan därför ge små skillnader i bakgrundens struktur jämfört med den levererade filmen.

Precis som i provet sätts Flow-bilderna samman vid 720 × 1280 före uppskalning till 1080 × 1920. Ljudet kopieras direkt från 001. `join.py` verifierar ljudspåret, antalet bildrutor och varje bilds presentationstid.
