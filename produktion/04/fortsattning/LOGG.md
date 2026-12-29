# Toalettkön · Fortsättningen

[Tråkigt att du känner så](4B-03.mp4) · [Från skålen till slutet av 4B-03](Toalettkon-4B-03.mp4) · [På eventet](4B-02.mp4) · [Tidigare sekvens till 4B-02](Toalettkon-4B-02.mp4) · [Tidigare prov av Vems?](Toalettkon-4B.mp4) · [Riggstudio](Riggstudio.html) · [Animationsplan](../plan/ANIMATIONSPLAN.md)

## 4B-01 · Vems? · K380–458

Granskad i normalfart, halvfart och bild för bild. Emma fångar Ingrids blick igen, väntar på svaret och tappar det sista av leendet. Ingrid har slutat tala. Båda har en öppen Slotts i den yttre handen, Emma till vänster och Ingrid till höger i bild. De inre armarna vilar, kassen sitter på Emmas axel och glasögonen är raka. Inga kända kontaktfel i provet.

K458 motsvarar provruta 90 och filmruta 592 utan intro. Behåll tvåbilden, kameran [1.14, 311, 146] och burkarnas lock i fältkoordinater [205, 249.5, −2°] respektive [407, 250, 2.1°]. Fortsätt från K459 i nästa pass. Sampla de föregående tre rutorna för hårets eftersläpning.

## 4B-02 · På eventet · K459–683

[Visningsprov](4B-02.mp4) med 225 nya rutor. Emma tittar ner på ”På eventet” och samlar sig i pausen. Hennes fria vänsterhand visar fyra fingrar med tummen vikt över handflatan. Handen sjunker undan när Ingrid känner igen diskussionen och tittar bort. Granskad i normalfart, halvfart och bild för bild, inklusive klippen K475 och K634. Inga kända kontaktfel i provet.

K683 är provruta 315 i det längre provet, ruta 224 i delprovet och filmruta 817 utan intro. Blickarna möts. Emma lutar sig en aning framåt, munnen stängd. Ingrid drar efter andan inför sitt svar. De inre armarna vilar och båda öppna burkarna är kvar i de yttre händerna. Locken ligger på [212, 250, −1.6°] och [409, 248, 1.8°]. Kassen sitter kvar, mudden är torr. Fortsätt från K684 i tvåbilden [1.14, 311, 146]. För över de sista tre poserna och använd film(k) även för blinkningarna i pose.

## 4B-03 · Tråkigt att du känner så · K684–776

[Visningsprov](4B-03.mp4) med 93 nya rutor. Ingrid betonar ”ditt” och väntar på att Emma ska ta emot försvaret. Vid K714 klipper vi till en tätare tvåbild. Emma håller munnen stängd K734–736, låter blicken glida undan under citatet och möter Ingrid igen på ”så”. Granskad i normalfart, halvfart och bild för bild. Inga kända kontakt- eller synkfel i provet.

K776 motsvarar delprovruta 92, sekvensruta 408 och filmruta 910 utan intro. Båda har stängd mun och ögonkontakt. Tygkassen sitter kvar, glasögonen är raka och mudden är torr. De inre armarna vilar. Öppna Slotts i de yttre händerna med locken på [210, 249, −2.1°] och [408, 250, 2.1°]. Behåll kameran [1.61, 307, 98] vid K777. Utgå från takingIn och defending för hår och huvud, stillE och stillI för burkarna.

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
python3 produktion/04/fortsattning/delprov.py
```

Arbetsintervallet styrs av PASSES i klipp.py. Bildregi och munformer finns i scenes/film/fortsattning.js. Riggstudion visar både källruta och lokal tid. Studion öppnar senaste delen. Välj **Pausen före citatet** för att granska blickarna eller **Med skarven från skålen** för hela sekvensen. Filmerna sparas lokalt utanför Git enligt projektets rutin.
