# Toalettkön och Sejdeln · V10 · Kontinuitet

[Spela filmen](Toalettkon-v10-kontinuitet.mp4) · [Granska 38 scener bildruta för bildruta](Scenbilder.html) · [Öppna originalet](../Toalettkon-v10-9x16.mp4)

Den här kopian följer [V10 i full längd](../README.md). Den har 6 219 bildrutor i 1080 × 1920 vid 24 bilder per sekund. Ljudspåret är kopierat direkt från filmen och den svenska texten följer samma tider.

| Tid | Vad du kan kontrollera |
| --- | --- |
| 00:04–01:53 | De rivna affischerna, kaklet, konsertljuset och WC-skylten sitter på samma vägg. Emma står till vänster om Ingrid. |
| 01:53,83–01:54,63 | En närbild visar att grannlåset till höger blir grönt. Dörren med hjärtat förblir låst. Kön tar sedan ett steg framåt. |
| 02:19–02:27 | Affischerna ligger kvar bakom Emma och Ingrid när kameran byter utsnitt. |
| 02:41–02:59 | Dörrbladet täcker hela bilden vid handtaget. Tjejen med keps lämnar över ICA-kortet. Ingrid lämnar sin burk till Emma. |
| 03:03–03:19 | Båda killarna syns när de ger råd. Emma lutar sig mot karmen. Båda burkarna följer henne under nedräkningen. |
| 03:47–03:52 | Ingrid tar tillbaka sin burk. |
| 04:06–04:19 | Emmas märke på kinden följer med ut på gatan och till bordet på Sejdeln. |

## Bygg från projektroten

Använd verktygen och tidslinjen i V10. Spara den ursprungliga MP4-filen för ljudspåret. Om tidslinjen saknas bygger du den med `klipp.py` i V10.

```sh
d=produktion/04/v10/helfilm
node "$d/kontinuitet/kontroll.cjs"
KONTINUITET=1 GPU=1 GREPP=1 PAGES=3 node "$d/render.cjs" film
python3 -B "$d/kontinuitet/export.py"
```

Vid rendering i två delar med intervallen `0 3859` och `3859 6219` tar exporten argumentet `3859`. Kontrollen granskar bildtider, ljuddata, avkodning, svarta rutor och rörelse under replikerna. Den sparar översikter över kameraklippen i `renders/helfilm10/kontinuitet`.

Utan `KONTINUITET=1` använder renderaren V10:s vanliga bildinställningar.
