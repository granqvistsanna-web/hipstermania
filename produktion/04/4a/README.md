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

## Kontinuitet med 4B

[Jämför Ingrids profil före och efter](Ingrid-profil.jpg). Vänster kolumn visar den tidigare klippningen, höger kolumn visar den nya. På rutorna 96, 204 och 406 ser man hur näsryggen följer den inre ögonvrån när Ingrid pratar, sänker blicken mot tröjan och till sist tittar på burken. Samma teckning, slitna jeansjacka och gröna SLOTS Pilsner används i båda versionerna av 4A och i [filmen fram till 4B-07](../fortsattning/Pustervik-Toalettkon-4B-07.mp4).

Tjejen i keps har en egen mobil och ritas sist i kölagret framför Emma. Ingrids arm till vänster i bild hänger längs jackan. Handen kommer in i bild vid kassen och börjar lyftas först när Emma släpper burken. Skuggorna under hakorna följer huvudvridningen och klipps mot halsen.

På rutorna 124–152 följer kameran den svarta kassen. Det vita trycket med knytnäven och kvinnosymbolen följer tyget under den lösa remmen. Följ händerna vid kassens kant på rutorna 70–81 och 321–329. Handen till höger i bild kommer fram sist. När Ingrid tar emot burken sluter hon pekfingret först och lillfingret sist. Emma håller kvar handflatan under botten innan hon vänder pekfingret mot sin egen öppningsring. Munposerna följer de befintliga tagningarna, inklusive pausen före ”Det här är en princip”.

## Arbetsfiler

[Scenens rörelser](../../../scenes/film/4a.js) följer lockens mittpunkter, med greppen ritade i respektive burks koordinatsystem. I [armriggen](../../../scenes/film/ensemble.js) betyder −1 axeln till vänster i bild och +1 axeln till höger. Djupet förkortar den synliga armen. Överarm och underarm har längderna 96 och 91 i scenens koordinater. I **Två knäpp** har öppningshänderna 21 nyckelposer med egna banor för handled, tumstöd, knoge och fingertopp. Emma söker efter ringens kant. Ingrid sätter tummen tidigare och drar undan pekfingret snabbare. På ruta 420 respektive 433 går förseglingen upp. [Jämför händerna i halv fart](Hander-fore-efter.mp4).

[Fraseringen](frasering.py) bearbetar satsmelodi och vokallängd i de befintliga rösttagningarna med Praat. Skrattet och mellanrummet före ”Det här är en princip” lämnas orörda. Emmas näsa ligger i ansiktets koordinater under glasögonbryggan och följer huvudvridningen.

[Exteriören](../../../scenes/film/pustervik.js) använder ett eget bildfält och [kvällsfotot](../../../referenser/Pustervik-kvall.png) som förlaga. I [ljudbygget](pustervik.py) är trafik, spårvagnsklocka och småljud syntetiserade. Dörren släpper fram ett utdrag ur seriens korridorljud. Det tonar ut under inomhusscenens första halvsekund. Emmas båda nya tagningar ligger i roster/emma2-02 och roster/emma2-04 med egna teckentider. Originalfilerna ligger kvar. Mixen från föregående klippning finns i Git på `beb5d0f`.

## Export från projektroten

Använd Node med Playwright och Chromium, Python 3 med NumPy samt FFmpeg och ffprobe. För att bygga om inomhusmixen krävs även `praat-parselmouth==0.4.7`. Kör då först `python3 produktion/04/4a/klipp.py`.

```sh
python3 produktion/04/4a/pustervik.py
node scenes/film/render.cjs --4a
node scenes/film/render.cjs --4a --intro
node scenes/film/package.cjs --4a
node scenes/film/check-studio.cjs --4a --full
python3 produktion/04/4a/kontroll.py
```

Studiotestet går igenom alla 610 rutor, mäter armarnas längder och letar efter dubbla armar och förflyttningar mellan intilliggande rutor. Filmkontrollen läser tillbaka text och ljud ur MP4-filerna och jämför med mixen vid de två knäppen och skålen. MP4-filerna sparas lokalt utanför Git enligt projektets rutin.
