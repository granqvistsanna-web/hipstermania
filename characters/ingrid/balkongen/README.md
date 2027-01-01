# Ingrid i Balkongen

Använd [Balkongen, Tempo 14](../../../produktion/ljus/002-Balkongen.mp4) som förlaga för Ingrids ansikte. [Originalriggen](../../../produktion/05/helfilm-flow/ingrid.js) ritar ögon, bryn, fräknar, näsa och läppar tillsammans. [Inställningarna](ansikte.json) innehåller neutral blick, B+-näsa och munformer. [Ritaren](rita.cjs) använder originalet och samma reglage för ögonöppning som i 002.

## Huvudform B

Följ [version B längst till höger](../../../produktion/06/flow/lista-v9/Tempo/Balkongen/Ingrid.jpg) för kind och haka. Kinden smalnar av mjukt och hakan går lite längre ned. I 003 styr `headContour` i [inställningarna](ansikte.json) omformningen på kroppslagrets övre 648 × 680 bildpunkter. Anpassa fästpunkter och mått efter den nya posen när underlaget ändras.

## Samma figur i varje tagning

Jämför först med [tre utsnitt ur 002](Referens.jpg). Ruta 72 visar proportionerna i tvåbild, ruta 312 visar sidoblicken och ruta 2040 visar konturen i närbild. Bildnumren börjar på noll och gäller 24 bilder per sekund.

Passa in huvudets vinkel med hjälp av hårfästet, örat och hakan. Jämför bilder med lika avstånd från hårfäste till haka. Kontrollera särskilt hur långt kinden fortsätter nedanför munnen och var den böjer in mot hakan. En bra träff vid ögonen kan ändå ge för kort underansikte.

Flytta alla drag tillsammans när huvudet följer en gest. Utgå från de smala ögonöppningarna och öka öppningen när en reaktion kräver det. Behåll den lilla rosa munnen, den mörka läpplinjen, fräknarna och näsans långa första streck. Låt scenljuset påverka färgen. Granska en stilla sidoblick, en talmun, en blinkning och en gest i exporterad film.

## Använd i en ny scen

Kör `node rita.cjs /sökväg/uttryck.json` med en egen arbetsmapp. Varje rad i poses ger ett transparent PNG-lager i fyrdubbel upplösning, numrerat från noll. Ange fästpunkt i bildpunkter, skala per axel och vinkel i grader. Anpassa enbart dessa efter tagningen. Här är ett exempel från [003](../../../produktion/06/flow/lista-v9/Tempo/Balkongen/ansikte.py).

```json
{
  "w": 162, "h": 190,
  "anchor": [83, 42.7], "scale": [1.93, 2.015], "angle": 3,
  "poses": [["side", 0, "flat"], ["down", 0, "f"], ["blink", 0, "flat"], ["side", 0, "smile"]]
}
```

Varje uttryck anger blick, bryn och mun. Skala ned lagren med premultiplicerad alfa före montering. Huvudets kontur kommer från figurens kroppslager och behöver kontrolleras separat. [Provet i 003](../../../produktion/06/flow/lista-v9/Tempo/Balkongen/Ingrid.jpg) visar skillnaden mellan att byta dragen och att även justera käklinjen.
