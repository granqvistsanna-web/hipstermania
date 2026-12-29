# Burkarna · 4A

[Med Pustervik](Burkarna-Pustervik.mp4) · [Utan intro](Burkarna.mp4) · [Föregående klippning](Burkarna-original.mp4) · [Riggstudio](Riggstudio.html)

Öppna riggstudion lokalt. Välj **Pustervik** för att repetera de fyra första sekunderna eller **Med intro** för att se hela klippningen. Piltangenterna flyttar en bildruta i taget. Välj **½ ×** för att följa greppen. Scenens lokala rutor räknas från noll i båda fallen.

| Händelse | Lokal ruta | Med intro |
| --- | ---: | ---: |
| Första blicken i kön | 0 | 96 |
| Närbild på kassen | 124 | 220 |
| Ingrid sluter fingrarna | 379–386 | 475–482 |
| Emma släpper stödet | 389–396 | 485–492 |
| Emma öppnar | 420 | 516 |
| Ingrid öppnar | 433 | 529 |
| Burkarnas kanter möts | 479 | 575 |

## Arbetsfiler

[Scenens rörelser](../../../scenes/film/4a.js) följer lockens mittpunkter, med greppen ritade i respektive burks koordinatsystem. I [armriggen](../../../scenes/film/ensemble.js) betyder −1 axeln till vänster i bild och +1 axeln till höger. Djupet förkortar den synliga armen. Överarm och underarm har längderna 96 och 91 i scenens koordinater. Närbildens två fria händer har egna tecknade poser.

[Exteriören](../../../scenes/film/pustervik.js) använder ett eget bildfält och [kvällsfotot](../../../referenser/Pustervik-kvall.png) som förlaga. I [ljudbygget](pustervik.py) är trafik, spårvagnsklocka och småljud syntetiserade. Dörren släpper fram ett utdrag ur seriens korridorljud. Det tonar ut under inomhusscenens första halvsekund. Originalmixen och röstfilerna ligger kvar.

## Export från projektroten

Använd Node med Playwright och Chromium, Python 3 med NumPy samt FFmpeg och ffprobe. Om inomhusljudet eller tiderna ändras kör du först `python3 produktion/04/4a/klipp.py`.

```sh
python3 produktion/04/4a/pustervik.py
node scenes/film/render.cjs --4a
node scenes/film/render.cjs --4a --intro
node scenes/film/package.cjs --4a
node scenes/film/check-studio.cjs --4a --full
python3 produktion/04/4a/kontroll.py
```

Studiotestet går igenom alla 610 rutor, mäter armarnas längder och letar efter dubbla armar och förflyttningar mellan intilliggande rutor. Filmkontrollen läser tillbaka text och ljud ur MP4-filerna och jämför med mixen vid de två knäppen och skålen. MP4-filerna sparas lokalt utanför Git enligt projektets rutin.
