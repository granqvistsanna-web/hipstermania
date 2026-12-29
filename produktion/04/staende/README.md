# Hipstermania i stående format

## Mindre luft över Emma och Ingrid

[Toalettkön, manus 6](Toalettkon-v6-lyft-9x16.mp4) · [Dörren](Dorren-lyft-9x16.mp4) · [Toalettkön, manus 5](Toalettkon-lyft-9x16.mp4) · [Sejdeln](Sejdeln-lyft-9x16.mp4)

Lägg till `--lyft` i kommandona nedan för att placera Emma och Ingrid högre i bild när båda syns. I korridoren styr [lyft.js](lyft.js) utsnittet för varje tvåbild. På gatan och i puben styr [pub.cjs](pub.cjs) kameran. Versionerna sparas separat så att de tidigare filmerna finns kvar.

## Manus 6

[Helfilmen](Toalettkon-v6-9x16.mp4) · [Dörren](Dorren-9x16.mp4)

Helfilmen har 5 285 rutor vid 24 b/s. Dörrens 819 rutor börjar på ruta 3 614. Båda använder svensk text i Helvetica Bold och kopierar ljudet från den [liggande versionen](../v6/README.md). Bygg först de liggande filmerna och använd sedan följande kommandon från projektroten.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
node produktion/04/staende/render.cjs film --v6
node produktion/04/staende/render.cjs film --dorren
```

## Manus 5

[Toalettkön](Toalettkon-9x16.mp4) · [Sejdeln](Sejdeln-9x16.mp4)

Båda filmerna är i 1080 × 1920 med 24 bilder per sekund. De använder respektive ljudmix i full längd. De svenska undertexterna ligger i bilden. Originalfilmerna har kvar sin valbara text.

## Bildutsnitt och bakgrunder

* **Toalettkön** använder [Höjdstudion](../fortsattning/polish/Hojdstudio.html) med kortare Emma och de omarbetade händerna. I öppningen syns entrén mellan rökarna och ljuset fortsätter ut över gatan. I korridoren fortsätter väggen ovanför dörrarna med rör och en hängande WC-skylt. [mobil.js](mobil.js) anger kameran för varje klipp i riggens koordinater. Rutor räknas från noll.
* **Sejdeln** använder [scenen i 4G](../../../scenes/film/sejdeln.js) och [tiderna för de nya replikerna](../4g/tider.json). [pub.cjs](pub.cjs) flyttar ihop personerna, glasen och underläggen vid bordet. Fönstret får plats ovanför personerna. Bilen passerar på samma ljud som i den liggande filmen.

## Rendera på Mac

Kör från projektroten med Node, Playwright med Chromium och FFmpeg med VideoToolbox. Ändringarna i studiorna sker i minnet. MP4-filerna sparas här, utanför Git.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
node produktion/04/staende/render.cjs film
node produktion/04/staende/render.cjs film --pub
```

För att granska enstaka rutor i 432 × 768 kan du använda följande kommandon. Bilderna hamnar i `renders/staende/Toalettkon` respektive `renders/staende/Sejdeln`.

```sh
node produktion/04/staende/render.cjs prov 61 583 596 642 1710 2451 3575 3678 4051
node produktion/04/staende/render.cjs prov --pub 41 118 149 210 216 260
```
