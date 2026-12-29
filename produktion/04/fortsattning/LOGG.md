# Toalettkön · Fortsättningen

[Visningsprov med ljud](Toalettkon-4B.mp4) · [Riggstudio](Riggstudio.html) · [Animationsplan](../plan/ANIMATIONSPLAN.md)

## 4B-01 · Vems? · K380–458

Granskad i normalfart, halvfart och bild för bild. Emma fångar Ingrids blick igen, väntar på svaret och tappar det sista av leendet. Ingrid har slutat tala. Båda har en öppen Slotts i den yttre handen, Emma till vänster och Ingrid till höger i bild. De inre armarna vilar, kassen sitter på Emmas axel och glasögonen är raka. Inga kända kontaktfel i provet.

K458 motsvarar provruta 90 och filmruta 592 utan intro. Behåll tvåbilden, kameran [1.14, 311, 146] och burkarnas lock i fältkoordinater [205, 249.5, −2°] respektive [407, 250, 2.1°]. Fortsätt från K459 i nästa pass. Sampla de föregående tre rutorna för hårets eftersläpning.

## Skarven

Provrutorna 0–11 är 4A-rutorna 502–513 utan sluttoning, med fortsatt leende, Ingrids blick mot locket och ny handledsteckning. Provruta 12 är K380. För slutklippningen ska dessa tolv rutor ersätta motsvarande slut i 4A. Vid rendering från lager kan greppet fasas in redan under returen från skålen från 4A-ruta 492. Lägg inte till tolv extra rutor. Sista halva sekunden av 4A-mixen övergår till korridorljud. Från K380 är ljudet hämtat direkt ur kortversionens mix. Nästa pass läggs till före AAC-kodning för obruten rumston.

## Bygg om

Kör från projektroten med Python 3, NumPy, FFmpeg, ffprobe, Node och Playwright med Chromium. Om Playwright ligger i den lokala granskningsmappen kan du först köra `export NODE_PATH="$PWD/renders/4a-review/node_modules"`.

```sh
python3 produktion/04/fortsattning/klipp.py
node scenes/film/render.cjs --4b
node scenes/film/package.cjs --4b
node scenes/film/check-studio.cjs --4b --full
python3 produktion/04/fortsattning/kontroll.py
```

Arbetsintervallet styrs av PASSES i klipp.py. Bildregi och munformer finns i scenes/film/fortsattning.js. Riggstudion visar både källruta och lokal tid. Välj **4B-01 · Vems?** för att spela enbart de 79 nya rutorna. Filmen sparas lokalt utanför Git enligt projektets rutin.
