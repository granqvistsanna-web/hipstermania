# Hipstermania

[Toalettkön · Film](produktion/04/Hipstermania-Toalettkon.mp4) · [Bildmanus](produktion/04/Toalettkon-storyboard.pdf) · [Konsertbakgrund](produktion/04/Konsert-loop.mp4) · [Regi och export](produktion/04/Plan.md)

## Tidiga rörelseprov

Öppna **index.html** lokalt för att välja Emma eller Ingrid. Deras ansiktsriggar i Graphic Cutout-stil fungerar utan installation. Varje testvy kan också öppnas separat och delas som en enda HTML-fil.

| Mapp | Innehåll |
| --- | --- |
| characters/emma | Emma i trekvart åt höger |
| characters/ingrid | Ingrid i trekvart åt vänster |
| renders | Förhandsfilmer i projektkopian, undantagna från Git |

## Arbeta med riggarna

Redigera filerna i respektive src-mapp. Kör sedan `node check.cjs` i projektroten med Node 20 eller senare. Då uppdateras båda dist-mapparna och kontrollerna körs. Testerna jämför poserna, spelar tidslinjen i båda riktningarna och simulerar reglagen.

De båda karaktärerna använder samma inställningar för blick, lutning, ögonlock och mun. Ingrids extra parameter sway styr hårslingans och örhängenas eftersläpning. Se respektive README för kodexempel. SVG-exporten ger en stillbild. JSON-exporten ger posevärden för återanvändning i kod.

## Rendera provfilmer

Videofilerna ligger utanför Git. För att skapa om dem lokalt behövs Node, sharp och FFmpeg. Kör följande från projektroten i en terminal.

```sh
npm install --no-save --package-lock=false sharp
mkdir -p renders
for person in emma ingrid; do
  node render.cjs "$person" | ffmpeg -f rawvideo -pix_fmt rgb24 -s 1120x800 -r 24 -i - -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart "renders/$person-test.mp4"
done
```

Varje provfilm är ljudlös. Den använder rörelserna i karaktärens src/test.js och körs med 24 bilder per sekund.
