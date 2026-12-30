# Toalettkön · Promenaden från Pustervik

[Helfigur med ljud](Gang-helfigur.mp4) · [Helfigur i halvfart](Gang-halvfart.mp4) · [Filmens klipp med ljud och text](Toalettkon-4G.mp4) · [Stillbild](Gang.jpg)

Till vänster syns originalriggen från [Duo](../../duo/README.md). Till höger syns Rubberhose 2D på Emmas och Ingrids båda armar och ben. Jämför stöveln under kjolen, Ingrids knä när foten lyfter och Emmas armbåge när hon gestikulerar med den lediga handen.

**Filmens klipp** visar 4G från ruta 5120 till och med 5254. Till vänster ligger det färdiga originalet. Efter 36 rutor går kameran närmare och benen försvinner ur bild. Båda sidor följer samma klippning, textning och ljudspår.

**Helfigur** använder en gemensam kamera för båda riggarna under alla 135 rutor. Vid klippet fortsätter gångcyklerna med 23 rutor för Emma och 25 för Ingrid. Gatubilden är förlängd i nederkant. Kameran följer figurerna, utan text i bilden. Originalriggen är omrenderad i samma utsnitt. Halvfarten visar samma rörelse utan ljud vid 12 bilder per sekund.

## Rigg och kontroll

Ärmarna följer de befintliga armbågarna med 97 procent rundning. Emmas ärm ritas i två lager kring jackan och väskan. Ingrids jeansärm använder samma lösning som i [Burkarna](../README.md). Benen använder 98 procent rundning. När foten lyfter går knäet utåt med upp till 14 lokala enheter jämfört med originalets riktpunkt. Fotens placering och skons rotation följer originalets steg.

Kontrollen jämför 540 handledslägen och 540 skolägen i helfigur. Den mäter även sulans fästpunkt i gatans koordinater under stödfasen. Kameran rör sig under tiden. Den kontrollerar bildantal, ljudlängd och bildskillnader på samtliga rutor.

## Bygge

Använd Duo-miljön med Node, Playwright, Chromium, sharp, Python med NumPy och Pillow, Avenir Next och FFmpeg. Behåll Duos rörelseloggar. Kör från projektroten.

```sh
d=produktion/04/v10/helfilm/rubberhose/gang
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules:$PWD/node_modules"
for take in original wide film; do
  TAKE=$take PAGES=2 node "$d/render.cjs" film 5120 5255 || exit 1
done
python3 -B "$d/compare.py"
```

Arbetsfilerna ligger i `renders/gang10`. Filmens ordinarie renderare och klipp lämnas orörda.
