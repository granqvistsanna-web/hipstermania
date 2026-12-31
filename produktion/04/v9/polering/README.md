# Toalettkön · Polerad animation

## Emmas händer och kön vid dörren

[Uppdaterad helfilm](Toalettkon-hander-ko.mp4) · [Före och efter i halvfart](Hander-ko-fore-efter.mp4) · [Greppet](Greppet.jpg) · [Kön](Kon.jpg)

Vid 00:07–00:21 följer en enda hand varje mudd. Tummarna ligger på insidan av kassen. Fingrarna sluter sig i tur och ordning och tyget ger efter vid varje grepp. Bilden vid 00:20,375 motsvarar 00:02 i den tidigare jämförelsen.

Vid 03:26 tar killen med glasögon ett kort steg undan. Kvinnan med basker väntar tills Ingrid kommer nära. Personen med keps står kvar och lutar sig lite senare. Mannen med mustasch står still. De behåller sina nya platser efter klippet till vakten.

Kör från projektroten med den tidigare polerade filmen och dess rörelsekurvor kvar. Exporten ersätter tre bildsekvenser vid nyckelrutor och kopierar övriga sekvenser, ljud och text.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
export GPU=1 GREPP=1 PAGES=2
d=produktion/04/v9/polering
node "$d/render.cjs" film 163 520
node "$d/render.cjs" film 4945 5036
node "$d/render.cjs" film 5169 5204
python3 -B "$d/hander_ko.py"
```

## Tidigare version

[Helfilm](Toalettkon-polerad.mp4) · [Före och efter i halvfart](Fore-efter.mp4) · [Svensk text](../regi/Toalettkon-regi.srt) · [Regi 9](../regi/README.md)

Helfilmen följer Regi 9 i 4 min 16,125 s. Den har 6 147 rutor i 1920 × 1080 vid 24 bilder/s. Stereoljudet och det valbara svenska textspåret följer med från Regi. De provisoriska röstklippen i den versionen finns kvar.

I den ljudlösa jämförelsen ligger Regi till vänster och den nya animationen till höger. Båda sidor visar samma beskärning vid samma tidpunkt. Tiden i nederkanten anger avsnittets start i helfilmen.

| Tid | Detalj att följa |
| --- | --- |
| 00:19 | Ingrid tittar på tröjan innan hon böjer huvudet. Blicken återvänder till Emma medan hakan fortfarande är sänkt. |
| 00:43 | Emma väntar på svar. Ingrid viker undan med blicken. |
| 01:21 | Tummen rör sig i en båge. De andra fingrarna trycker mot mobilens kant när gillamarkeringen försvinner. |
| 02:11 | Ingrid börjar vända sig från dörren före klippet till Emma. Örhängena och hårslingan följer med något senare. |
| 03:09 | Kortets hörn följer dörrspringan. Tummen ligger på framsidan och fingrarna bakom kortet. |
| 03:26 | Fötter, höfter, burkar och kort följer stegen bakåt och den avbrutna ansatsen. |
| 03:59 | Ingrid tar över burkens vikt och Emma drar tillbaka handen. |

## Så hänger filerna ihop

[rigg.cjs](rigg.cjs) kombinerar regin med ansiktsriggarna och tygkassen från [Ansikten](../originaltempo/ansikten/README.md) och ljuset, beslaget och kortgreppet från [Ljus](../arbetskopia/ljus/README.md). [spel.js](spel.js) styr reaktionerna på den färdiga klippningens tidslinje. [mobil.js](mobil.js) och [tryck.js](tryck.js) ritar handen bakom och framför telefonen.

[klocka.cjs](klocka.cjs) beräknar mellanlägen under omtimade rörelser. [kurvor.py](kurvor.py) läser av poserna före export och beräknar eftersläpning för hår och örhängen. Då blir rörelsen densamma även när en enstaka ruta renderas separat.

## Rendera om den tidigare versionen

Kör från projektroten med projektets Node-miljö, Playwright, Chrome, FFmpeg och Python med NumPy och Pillow. Behåll Regi-filmen, källfilerna för de tre versionerna ovan och tidslinjen i `renders/regi9/tider.json`. Vid behov återskapar [plan.py](../regi/plan.py) tidslinjen från Regi-underlagen.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
export GPU=1 GREPP=1
d=produktion/04/v9/polering
node "$d/render.cjs" mat
python3 -B "$d/kurvor.py"
TIDIGARE_GREPP=1 node "$d/render.cjs" test 490 1054 1981 3165 4560 5009 5760
TIDIGARE_GREPP=1 PAGES=3 node "$d/render.cjs" film
python3 -B "$d/export.py"
python3 -B "$d/kontroll.py"
```

Testbilder och mellanresultat hamnar i `renders/polish9`. Kör mätning och kurvor på nytt efter en ändring av skådespeleriet. Exporten kontrollerar bildtiderna och jämför innehåll och tidsstämplar för ljud och text. Bildkontrollen granskar varje avkodad ruta i 320 × 180 och anger var stora bildbyten behöver granskas. Kör `kontroll.py fore` om jämförelsefilmen från Regi byts ut.
