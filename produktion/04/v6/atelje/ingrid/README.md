# Toalettkön · Ingrid

[Se hela filmen](Toalettkon-Ingrid-PNG-16x9.mp4) · [Jämför Ingrid med karaktärsbladet](Ingrid-jamforelse.mp4) · [Tidigare Ateljé](../Toalettkon-Atelje-16x9.mp4)

Den ljudlösa jämförelsen visar samma ögonblick i de två filmerna. Till vänster syns tidigare Ateljé och till höger den nya versionen. I mitten står Ingrid i trekvart från [karaktärsbladet](../../../../../characters/ingrid/sheets/01-Modell.png). De fyra avsnitten börjar på ruta 328, 777, 1540 och 3952. Numreringen börjar på noll.

## Så är Ingrid byggd

- Huvud, näsa, knut, hårtestar och örhängen kommer från [Ingrids transparenta 4B-bild](../../../../../characters/ingrid/cels/04b.png). Huvudet följer nackens lutning. Trekvartsbilden spegelvänds när hon vänder sig åt andra hållet. Örhängena sitter fast i bilden. Spetsen på hårslingan släpar efter.
- Ögonlock, pupiller och mun styrs av filmens befintliga spel och dialog. Munnen utgår från punkt (516, 619) i 4B-bilden. Nästippen ligger 146 bildpunkter till vänster och 35 högre. Både dropparna och Emmas hand följer den nya positionen.
- Framsidan på jackan kommer från framifrånposen på karaktärsbladet. Tygets struktur och den röda knappen kommer från 4B-bilden. Ärmar, händer, föremål och bakifrånposer följer den tidigare riggen.
- [ingrid.js](ingrid.js) bygger bildlagren och [lager.cjs](lager.cjs) kopplar dem till Ateljé i minnet. Grundbilderna, klippningen, ljudet och textspåret är bevarade.

## Återskapa från projektroten

Använd samma Node- och Playwright-miljö som för [Ateljé](../README.md), med Chrome, FFmpeg och Python med NumPy. Utan GPU-variabeln används Chromium. Utelämna aldrig `--ingrid` vid export av den här versionen eftersom grundfilmen har ett annat filnamn.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
d=produktion/04/v6/atelje
node "$d/render.cjs" mini --wide --ingrid 118 362 806 1578 1659 2759 3800 3954 4410
GPU=1 PAGES=3 node "$d/render.cjs" film --wide --ingrid
node "$d/ingrid/jamfor.cjs"
python3 -B "$d/ingrid/kontroll.py"
```

[Exportkontrollen](kontroll.json) jämför ljudet och den svenska texten med Ateljé, avkodar hela filmen och mäter bildtider, kontrast och rörelse.
