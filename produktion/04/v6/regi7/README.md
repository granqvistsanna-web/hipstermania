# Toalettkön · Regi 7

[Se liggande film](Toalettkon-regi7-16x9.mp4) · [Se stående film](Toalettkon-regi7-9x16.mp4) · [Jämför åtta scener](Fore-efter.mp4) · [Hämta svensk text](Toalettkon-regi7.srt)

Klippningen utgår från [slutkontrollen av manus 6](../slutkontroll/Granskningslogg.md). Filmerna har samma ljud och 5 187 rutor i 24 bilder per sekund. Speltiden är 3 min 36,125 s. Den stående filmen har text i bild. I liggande format går det att stänga av texten. Jämförelsen visar v6 till vänster och den nya versionen till höger med ljud från den nya versionen. Dess tidskoder anger minuter, sekunder och bildruta i den nya filmen.

## Scener att titta på

| Ny tid | Ändring |
| --- | --- |
| 00:27 | Emmas leende försvinner först efter skålen. |
| 00:47 | Ingrid säger ”ironiskt” och Emma suckar. Två meningar har klippts bort, totalt 98 rutor. |
| 00:48–01:02 | Mobilbilden visar hur Emmas leende försvinner vid ”jättelånga”. Vi ser båda från ”Från dig”. Ingrid håller kvar blicken, ser ner och dricker. |
| 01:08–01:13 | Tummen och skärmljuset reagerar tillsammans. Ingrid söker sig tillbaka till Emma med blicken. |
| 01:32 | Grannlåset växlar till grönt på klicket. Låset över hjärtat förblir rött. |
| 01:51–01:56 | Sorlet dämpas under ”Tänk om…”. Ingrid öppnar ögonen något. |
| 02:10 | Tjejen i basker kliver fram från det öppna grannbåset. |
| 02:34 och 02:44 | En skugga förankrar kortets hörn vid karmen. |
| 02:49–02:50 | Ingrid möter Emmas blick före nicken. Emma svarar strax efter. |
| 03:09 | Burkarna får en halv sekund i bild innan vakten frågar. |
| 03:18–03:20 | Mobilbilden håller kvar båda vännerna över ”Vad konstigt” och Emmas blick. |

## Bygg igen

Kör från projektroten på Mac med Node, Playwright med Chromium, Python med NumPy, OpenCV och Pillow, Helvetica och FFmpeg med VideoToolbox. Behåll filmer och text i v6/slutkontroll, Hojdstudio.html i fortsattning/polish, modellbladen, birollernas rigg och projektets ljudfiler. Om renders/dorren/mix.wav saknas används slutkontrollens ljud som utgångspunkt.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
cd produktion/04/v6/regi7
node render.cjs film --wide
node render.cjs film
python3 -B bygg.py mix w p
python3 -B jamfor.py
python3 -B kontroll.py
```

I plan.json anges v6-rutor med start inklusive och slut exklusive. Renderaren använder samma klocka för riggen och mobiltexten. Byggsteget tar bort rutorna 1126–1223 och flyttar följande undertexter och ljud. Arbetsfilerna finns i renders/regi7. Kontrollskriptet jämför nedskalade bildrutor mot respektive källa och kontrollerar att ljuden är identiska mellan formaten.
