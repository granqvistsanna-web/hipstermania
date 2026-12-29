# Hipstermania i stående format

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
