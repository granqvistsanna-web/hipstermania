# Toalettkön och Sejdeln · V10 · Tajtare klippning

[Se filmen med svensk text](Toalettkon-v10-tajt-9x16.mp4) · [Lyssna på MP3](Alla-repliker-v10-tajt.mp3) · [Välj scen](Scenbilder.html) · [Hämta textfilen](Toalettkon-v10-tajt.srt)

[Spela enskilda repliker](Roster.html) · [Läs hela listan](Repliker.txt)

| Roll | Röst | Klipp |
| --- | --- | --- |
| Emma | Emma 1 | [30](01-Emma-1.mp3) |
| Ingrid | Emma 2 | [26](02-Ingrid-Emma-2.mp3) |
| Tjejen med kortet, killen med glasögon och ordningsvakten | Elin 1, Liam och Vakten 1 | [11](03-Ovriga.mp3) |

Filmen och ljudfilen har samma klippning. De är 3 min 44,04 s långa. 842 bildrutor är bortklippta jämfört med [den längre versionen](../README.md). Rösterna spelas i originalhastighet. Bilden är stående i 1080 × 1920 med 24 bilder per sekund.

| Tid | Klipp |
| --- | --- |
| 01:10 | Efter ”på Facebook och inte” får Emma en längre paus innan hon ändrar sig. |
| 01:42 | ”Men blä!” följs direkt av frågan om dörren varit låst hela tiden. |
| 02:17 | Efter förbandet går bilden direkt till handen på dörrtrycket. |
| 02:37 | Killen säger ”Du måste vinkla det uppåt!” en gång. |
| 02:39 | Ingrid svarar med tagning 46 konverterad till Emma 2. |
| 02:46 | [Ingrids nya nedräkning](Nedrakning-Emma2.wav) börjar. |
| 02:50 | Vakten avbryter efter ”två”. |
| 03:14 | ”Vems är dom?” följs av ”Mina” och ”Våra”. |
| 03:33 | Scenen på gatan börjar efter ”Jackorna också”. |
| 03:39 | Klipp till fönsterbordet på Sejdeln. |

Emma 1-tagningarna från 23.53.27 och 23.53.31 ersätter de tidigare sju tagningarna. ”Ingrid. Tänk om…” och ”Och då hade vi…” kommer från Emma 1 kl. 13.57.38. Voice Changer-filerna i `roster` behåller repliktiderna från den tidigare mixen. E.json och I.json anger start, längd och plats på grundtidslinjen i sampel. Alla fyra repliker på Sejdeln är ommixade med rollernas ordinarie röster.

Nedräkningen är ett utdrag från 25,395 till 30,270 sekunder i Emma 2-tagningen från 29 december 2026 kl. 22.40.17. Ingrids V10-repliker 20, 22 och 26 är också inspelade med provrösten Emma 2. ”Vems är dom?” och ”Mina” är fortfarande regiversionens preliminära klipp.

## Återskapa från projektroten

Använd samma program som i [grundversionen](../README.md).

```sh
d=produktion/04/v10/helfilm
python3 -B "$d/tajta.py"
python3 -B "$d/rostlista.py"
TAJT=1 KONTINUITET=1 GPU=1 GREPP=1 PAGES=4 node "$d/render.cjs" film
python3 -B "$d/export.py" --tajt
```

Första steget bygger grundklippningen, tillämpar klipplistan, synkar läpprörelserna för omtagningarna och skriver MP3 och SRT. Tidslinjen för den här versionen ligger i `renders/helfilm10/tajt`. Sista steget granskar separat ljudfil, filmens båda ljudkanaler, bildtider och textning. MP4-filen finns lokalt och är undantagen i Git.
