# Café Publik · Vi gick ju till Yaki

[Åtta sekunder med text](Yaki.mp4) · [Utan text](Yaki-utan-text.mp4) · [Händer på bordet](Bord.jpg) · [Mobilen i handen](Fia.jpg)

Provet bygger på 24–32 s i manusutkast 2 och har pubens sorl. Ingrid håller redan mobilen. Händerna ligger i egna målade poser ovanpå träet. Glasen står kvar hela tiden. Originalriggar används inte.

För fler tagningar med samma grepp används [Ingrids tomma hand](../Flow-start/Ingrid-mobilgrepp.png). Bilden är ansiktslös och saknar rekvisita. Mobilen och ölen är separata vektorobjekt. Låt knuten och pagen behålla formen när huvudet rör sig.

Det här är ett klipp- och bildprov med återhållna rörelser. Ingrids korta huvudrörelser är valda ur tagning 2. Händerna är stilla. Blickar, blinkningar och munformer är målade bildbyten. Emmas bågar går utanför huvudet i ett separat lager. Inga nya Flow-krediter användes.

Kör från v2 med samma beroenden som i mappen ovan.

```sh
work=$(mktemp -d)
python3 scen.py "$work" assets
python3 yaki.py "$work"
python3 yaki.py "$work" clean
```
