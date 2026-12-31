# Toalettkön och Sejdeln · V10

[ICA · axlar och kort i höger hand](ica/Toalettkon-ICA-9x16.mp4) · [Jämför med Acting](ica/Before-After.mp4) · [Bildreferenser](ica/Style-Frames.jpg) · [Recept till nästa film](ica/Hipstermania-Recipe.zip) · [Bygge](ica/README.md)

[Acting · händer, steg och ljud](acting/Toalettkon-Acting-9x16.mp4) · [Jämför med Finish](acting/Before-After.mp4) · [Bildreferenser](acting/Style-Frames.jpg) · [Prompt till nästa film](acting/Hipstermania-Prompt.md) · [Bygge](acting/README.md)

[Finish · bild och ljud](finish/Toalettkon-Finish-9x16.mp4) · [Jämför tio scener](finish/Before-After.mp4) · [Granskning och bygge](finish/README.md)

[Samregi · nya figurer med Samspels regi](samregi/Toalettkon-samregi-9x16.mp4) · [Välj scen](samregi/Scenbilder.html) · [Svensk text](samregi/Toalettkon-samregi.srt) · [Ändringar och bygge](samregi/README.md)

[Samspel · hela filmen](samspel/Toalettkon-samspel-9x16.mp4) · [Dörren och vakten, 51 s](samspel/Dorren-och-vakten.mp4) · [Regi och tidskoder](samspel/README.md)

[Se V10 med justerad bildkontinuitet](kontinuitet/Toalettkon-v10-kontinuitet.mp4) · [Granska 38 scener](kontinuitet/Scenbilder.html) · [Ändringar och tidskoder](kontinuitet/README.md)

[Stående film med svensk text](Toalettkon-v10-9x16.mp4) · [Alla repliker i en MP3](Alla-repliker-v10.mp3) · [Scenbilder](Scenbilder.html) · [Svensk text separat](Toalettkon-v10.srt)

Filmen har 6 219 bildrutor vid 24 bilder per sekund och är 4 min 19,125 s lång. Den stående kameran komponerar varje scen i 1080 × 1920. Filmen har ett stereospår på svenska. Texten är inbränd i bilden.

| Tid | Scen |
| --- | --- |
| 00:04 | Emma öppnar tygkassen i kön på Pustervik. |
| 01:22 | Ingrid tar bort sin gillamarkering. |
| 01:23 | Emma frågar om Majas kille är socialdemokrat. |
| 01:44 | Emma tar en klunk före repliken om kryddan. |
| 02:37 | Ingrid håller upp två fingrar. Ingen svarar. Hon provar handtaget. |
| 02:53 | Tjejen i keps erbjuder sitt ICA-kort. |
| 03:14 | Ingrid bestämmer sig för att sparka in dörren. |
| 03:19 | Vakten avbryter nedräkningen. |
| 03:47 | ”Vems är dom?” Emma svarar och Ingrid tar tillbaka sin burk. |
| 04:06 | Efter ”Jackorna också” går de ut från Pustervik. |
| 04:13 | Klipp till fönsterbordet på Sejdeln. |

## Tagningar

De elva nya replikerna spelas i originalhastighet. Kameraklipp, munrörelser och text är anpassade till inspelningarna. [Emma 1](../Emma1-klipp.json) har replik 19, 21, 23–25, 27 och 36. [Ingrids provtagningar](../prov/Ingrid-klipp.json) har replik 20, 22, 26 och 37 med provrösten Emma 2.

Filmen utgår från [manuset utan baskerdialogen](../utan-baskerdialog/manus-Emma1.txt). Tjejen i basker är även borttagen ur kön. Där nya inspelningar saknas följer textningen de hörbara replikerna i [Regi 9](../../v9/regi/README.md). Burkarna och vakten har kvar SLOTS. ”Vems är dom?” och ”Mina” är regiversionens provisoriska klipp. Nedräkningen använder den tidigare provrösten. [Sejdeln](../../4g/README.md) använder scenens egen ljudmix och är renderad med samma ansikten som i korridoren.

## Bygg från projektroten

Använd Node med Playwright och Google Chrome, Python med NumPy, SciPy och Pillow samt FFmpeg med FFprobe. Om Playwright är installerat utanför projektet kan du ange dess node_modules-katalog i NODE_PATH.

```sh
d=produktion/04/v10/helfilm
python3 -B "$d/klipp.py"
GPU=1 GREPP=1 node "$d/render.cjs" small 1980 2503 3803 4319 4780 5539 6142
GPU=1 GREPP=1 PAGES=3 node "$d/render.cjs" film
python3 -B "$d/export.py"
```

Arbetsfilerna skrivs till `renders/helfilm10`. Exporten kontrollerar tidkoderna, jämför båda ljudkanalerna med mixen och avkodar hela filmen. Den skapar MP4-filen, MP3-filen, scenöversikten och dess stillbilder. MP4-filer och tillfälliga renderingar är undantagna i projektets Git-inställningar.

I `underlag` finns regins tidslinje, huvudrörelser från [Polering](../../v9/polering/README.md) och de delar av stereomixen som återanvänds. Oanvända ljudpartier ligger tysta så att regins ursprungliga bildnummer stämmer. Om regin ändras kan `underlag.py` återskapa filerna från `renders/regi9` och `renders/polish9`.
