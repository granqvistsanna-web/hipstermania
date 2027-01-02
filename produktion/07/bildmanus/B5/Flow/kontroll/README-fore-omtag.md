# Kostymbyxorna / B5 / Vilorörelser

[Jämför tre varianter åt gången](Jamfor.html) | [Se alla sex i följd](Sex-vilororelser.mp4) | [Tyst arbetskopia](Kostymbyxorna-B5-Flow.mp4) | [Texttider](Kostymbyxorna-B5-Flow.srt)

Välj Emma eller Ingrid. Växla mellan scenen och greenscreen. Använd halvfart eller stega en ruta med piltangenterna när tidsreglaget har fokus. Varje rörelse spelas en gång och stannar i sin slutpose. I scenen finns 15 rutor före rörelsen. På grönt finns 16 rutor före rörelsen och sedan en längre vila. Alla gröna klipp är fyra sekunder långa.

Rörelserna kommer från två Flow-tagningar, [B](../tagningar/B.mp4) och [D](../tagningar/D.mp4). Vi mätte nålen på Emmas jacka och konturerna vid Ingrids höft och fickarm. Koden använder olika delar av mätningarna för att styra rörelsernas förlopp. Riktning, styrka och vilka delar av kroppen som följer med är satta i kod på B5-lagren. Inga ytterligare genereringar. På grönt har figurerna tomma ansiktsytor och grepp. Påsarna syns först i scenen.

## Tider i arbetskopian

Tiden omfattar rörelse och vila. Slutposen hålls till klipp eller bildbyte. Bildrutor räknas från noll vid 24 bilder/s. Utpunkt ingår inte. Källrutor anges med båda ändpunkterna inkluderade.

| Scenprov | Greenscreen | Bild | Tid | Rutor i B5 | Källa | Spel |
|---|---|---|---|---|---|---|
| [B1](idle/B1.mp4) | [Emma 1](greenscreen/B1.mp4) | 01 | 00:06,500–00:08,250 | 156–198 | B 51–92 | Emma andas ut när Ingrid frågar vad hon ska göra. |
| [B2](idle/B2.mp4) | [Emma 2](greenscreen/B2.mp4) | 08 | 01:24,167–01:25,917 | 2020–2062 | B 36–77 | Axeln under remmen sjunker under regnpausen. |
| [B3](idle/B3.mp4) | [Emma 3](greenscreen/B3.mp4) | 10 | 01:37,875–01:39,167 | 2349–2380 | B 9–39 | En liten inandning under ”Han menar att”. |
| [D1](idle/D1.mp4) | [Ingrid 1](greenscreen/D1.mp4) | 05 | 00:40,625–00:43,125 | 975–1035 | D 9–38 | Ingrid vilar på ena höften under Powerpointen och behåller stödet genom 06. |
| [D2](idle/D2.mp4) | [Ingrid 2](greenscreen/D2.mp4) | 08 | 01:10,458–01:12,333 | 1691–1736 | D 15–51 | Hon flyttar tyngden lite mot Emma och stannar där. |
| [D3](idle/D3.mp4) | [Ingrid 3](greenscreen/D3.mp4) | 12 | 01:54,667–01:56,250 | 2752–2790 | D 49–86 | Axeln på ficksidan slappnar av. I scenen används den låga handposen från 12. |

## Övrigt i arbetskopian

[Originalet B5](../../Kostymbyxorna-B5.mp4) ligger kvar. Arbetskopian är ljudfri, 1080 × 1920, 3 476 rutor med samma texttider och slutspel som i B5. Figurerna använder polished och Emmas automatiska halsskugga. Tvåbilden från ruta 3098 har inga nya kroppsrörelser.

I 00 styr A hundens lilla noslyft. I 03 går Ingrid från munnen till viloposen på rutor 496–517. Källorna är C 13–23 och 32–42. Handleden justeras i skarven. Cigarett och glöd följer greppet i kod. Granska gärna fingrarna och remmen vid 00:21 i halvfart. Flow ändrar fingervinkeln och för armen längre ned än i bildmanuset. Från 518 används viloposen i 05. Ingen separat gång, askning eller fimpning.

## Återskapa

Kör från Flow med befintliga B5-lager och renderingsfiler i bildmanus/kod/prov. Skripten använder Python, OpenCV, NumPy, FFmpeg och B5:s lokala väderbibliotek.

```sh
python3 -B kod/byggregi.py
python3 -B kod/idle.py green
python3 -B kod/idle.py
python3 -B kod/koll-idle.py
node kod/test-idle.cjs
```

[Förlopp per ruta](idle/rorelser.json) | [Rörelseområden](../kontroll/variation.jpg) | [Bildprov](../kontroll/film.jpg) | [Greppet i 03](../kontroll/ctest.jpg)
