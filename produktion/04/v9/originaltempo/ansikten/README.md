# Toalettkön 04 · Ansikten och tygkasse

[Filmen](Toalettkon-04.mp4) · [Bildprov utan ljud](Bildprov-04.mp4) · [24 scenbilder](Scenbilder.html)

I scenöversikten öppnar varje bild filmen strax före den valda rutan. Knapparna under filmen pausar och går en ruta framåt eller bakåt. Ange gärna bildnumret och vad som behöver ändras. Numreringen börjar på 0.

## Att titta på

- **00:04–00:24** Emma öppnar kassen och ger Ingrid en burk. Remmen sitter på samma axel när hon släpper greppet.
- **01:55–01:57** Ingrid vrider huvudet. Ljuset ska falla från samma håll genom vridningen.
- **03:25–03:30** När de tar sats syns hela kassen vid höften. Båda vänder sig mot vakten.

## Ljud och klippning

Filmen har 6 027 rutor vid 24 bilder per sekund. Ljud och valbar svensk text kommer från [versionen med originaltempo](../Toalettkon-04-originaltempo.mp4). Den använder två lugnare tagningar från v5, återställer pausen i Facebook-samtalet och ger reaktionerna mer tid. Ingrids nedräkning har kvar provrösten. Den separata [SRT-filen](../Toalettkon-04-originaltempo.srt) har samma tider som filmen.

## Rendera om

Kör i projektroten med arbetskopians underlag i `renders/tagning` och den färdiga filmen med originaltempo i mappen ovanför. Bilden bygger på arbetskopians ljus och dörrbeslag. Ändringar i de gemensamma filerna påverkar framtida renderingar.

```sh
d=produktion/04/v9/originaltempo/ansikten
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
mkdir -p renders/faces04
python3 "$d/../tempo.py"
python3 "$d/../kontroll.py"
node "$d/mat.cjs"
python3 "$d/kurvor.py"
GPU=1 PAGES=3 node "$d/render.cjs" film 0 6027
python3 "$d/export.py"
```

För enstaka rutor kan filmkommandot ersättas med `GPU=1 node "$d/render.cjs" test 120 284 546 4947 5011`. Resultatet sparas i `renders/faces04`. Exporten kontrollerar att ljud och undertexter är oförändrade, inklusive deras tidsstämplar.

## Stående version med svensk text

[Hela filmen i 9 × 16](Toalettkon-04-9x16-text.mp4) · [24 stående scenbilder](Staende.html)

I den stående filmen är texten inbränd. Dialogen och bildrutornas tider är desamma som i den liggande filmen. Den långa repliken om eventet har delats i två textbilder. Höjdstudion använder kamerainställningarna i `kamera.js` och ritar varje scen i 1080 × 1920. Undertexterna flyttas i närbilder på till exempel händerna, kassen och kortet.

Med tidlinjen och rörelsekurvorna från stegen ovan kan den stående versionen byggas separat. Flaggan `GREPP=0` behåller samma kortgrepp som i den liggande filmen i den här mappen.

```sh
d=produktion/04/v9/originaltempo/ansikten
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
GREPP=0 MOBIL=1 GPU=1 PAGES=3 node "$d/render.cjs" film 0 6027
python3 "$d/vertikal.py"
```

Byt ut `film 0 6027` mot `small 284 1827 2898 4659 4976 5026` för att granska utsnitten i `renders/faces04/mobil`. Kör bara exportsteget efter en helrendering.
