# Burkarna · Papper

[Se scenen](Burkarna-Papper.mp4) · [Med Pustervik](Burkarna-Papper-Pustervik.mp4) · [Regiplan](Plan.md) · [Bildplan](Bildplan.png) · [Animerade ansikten](Ansikten.blend)

Den kortare filmen börjar i kön. Den längre har fyra sekunder från den tecknade Pusterviksöppningen först. Båda använder samma klippning inomhus, de befintliga rösterna, ljudmixarna och valbar svensk text. Den platta stilen kommer från [Papper](../README.md).

## Hur lagren hänger ihop

Blender-filen innehåller huvudena och deras animation. Öppna den i kameravy och tryck F12 för att se de två transparenta bildlagren intill varandra. Munnarna ritas i nästa steg. De följer punkter på huvudet som projiceras från Blender till bildytan. Stängningar, vokaler, leenden och Emmas skratt använder scenens befintliga talanimation.

Kropparna, armarna, händerna, kassen, burkarna, kön och lokalen kommer från scen 4A. Deras inbördes ordning styr vilka delar som skymmer varandra. Huvudlagren används på 472 av de 514 rutorna. Under närbilden av burkarna på ruta 409–450 är båda ansiktena utanför bild. Ansikten.blend innehåller alltså ingen komplett scen.

## Bygg från projektroten

Kör `bash produktion/04/3d/papper/4a/bygg.sh` med Node, sharp, Playwright med Chromium, Blender 5.3, FFmpeg, ffprobe och Python 3 med NumPy. Ange Blender-sökvägen i BLENDER om den avviker från standardplatsen på Mac. Bygget läser befintliga scenfiler, Papper.blend, mixar och undertexter. Det återskapar Ansikten.blend och de två MP4-filerna i den här mappen. Spara egna ändringar i en separat kopia först.

Det första steget läser av spelet från 4A. Det andra renderar Blender-lagren och det tredje lägger ihop dem med de tecknade lagren. Mellanfilerna ligger i `renders/3d/4a`. Vid ett avbrutet bygge kan argumentet `resume` återanvända färdiga huvudlager. Kontrollskriptet jämför båda exporter med respektive originalmix och textfil. MP4-filer och mellanfiler finns lokalt utanför Git.
