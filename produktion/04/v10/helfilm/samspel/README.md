# Toalettkön och Sejdeln · Samspel

[Se dörren och vakten, 51 sekunder](Dorren-och-vakten.mp4) · [Se hela filmen](Toalettkon-samspel-9x16.mp4) · [Svensk text](../tajt/Toalettkon-v10-tajt.srt)

Samspel följer [V10 Tajt](../tajt/README.md) i 1080 × 1920, 24 bilder/s. Filmen behåller alla 5 377 bildrutor på tidslinjen och samma stereoljud. Utdraget börjar vid 02:42,08 i filmen.

| Helfilm | Utdrag | Regi |
| --- | --- | --- |
| 02:45,50 | 00:03,42 | Ingrid söker Emmas blick. Kameran stannar innan de nickar. Ingrid når botten på ruta 4 004 och Emma på 4 007. |
| 02:47,67 | 00:05,58 | Två steg bakåt, sedan ett gemensamt utfall. Ingrid hör vakten först. |
| 02:56,96 | 00:14,88 | Emma söker hjälp hos Ingrid, som tittar ner på kortet. |
| 03:02,04 | 00:19,96 | Vakten visar vägen med blicken. Armarna ligger kvar längs kroppen. |
| 03:04,25 | 00:22,17 | Blicken fastnar på ölen. Burkarna får 16 rutor i närbild före frågan. |
| 03:16,58 | 00:34,50 | När Ingrid säger ”Våra” och tar sin burk möts deras blickar igen. |
| 03:31,71 | 00:49,63 | Vaktens sista motbild är den tätaste. |

Emmas kind är ren genom hela filmen, även utanför Pustervik och vid bordet på Sejdeln. Äldre filmfiler ligger kvar.

## Bygg från projektroten

Använd samma program som i [V10](../README.md), den lokala V10 Tajt-filmen och tidslinjen från `tajta.py`. Ange Playwright i `NODE_PATH` om paketet ligger utanför projektet.

```sh
d=produktion/04/v10/helfilm
node "$d/samspel/kontroll.cjs"
TAJT=1 SAMSPEL=1 GPU=1 GREPP=1 PAGES=4 node "$d/render.cjs" film 3812 5377
python3 -B "$d/samspel/export.py"
```

Regin i `regi.js` använder bildnumren efter klippning. I `rigg.cjs` kopplas den till studions figur- och ljuslager. Mellanrenderingen ligger i `renders/samspel10`. Exporten kopierar öppningen fram till första berörda bilden, jämför ljudpaket och bildtider och avkodar hela filmen innan den sparas.
