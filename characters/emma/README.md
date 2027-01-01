# Hipstermania • Emma

Öppna dist/index.html i en webbläsare. Testvyn körs helt lokalt utan installation.
B blinkar. R återställer. Piltangenterna styr blicken när reglagen saknar fokus.
Välj ett uttryck och finjustera. Exportera SVG sparar en fristående stillbild med genomskinlig bakgrund. JSON sparar inställningarna för samma pose.
För att få med stängda ögon i filen använder du reglaget Slutning. Tillfällig automatisk blinkning bakas inte in i posen.

## Använd i en scen

src/emma.js har inga externa beroenden. I en webbläsare laddar du filen som ett vanligt skript före scenens kod.
Använd unika id:n för flera figurer på samma sida.

```js
const pose = {...Emma.presets.Orolig, x: -0.5, tilt: -8};
document.querySelector("main").innerHTML = Emma.svg(pose, "emma1");
const rig = document.getElementById("emma1");
Emma.paint(rig, {...pose, mouth: "talk", open: 0.6});
```

X och Y går från −1 till 1, positivt är höger och nedåt. Lids och open går från 0 till 1. Tilt är grader medurs, högst 23 åt varje håll. Slant vinklar ögonlocken och asym flyttar dem i motsatta riktningar, båda från −1 till 1.
Munformerna heter flat, smile, sad, talk, o och teeth. Posen i JSON kan skickas direkt till Emma.svg eller Emma.paint.
För jämnare uppspelning på långsammare enheter kan man stänga av pappersfiltret med Emma.svg(pose, "emma1", false).

## Rendering i Node

```js
const Emma = require('./src/emma.js');
const EmmaTake = require('./src/test.js');
function render(frame, fps = 24) {
  return Emma.svg(EmmaTake.at(frame / fps));
}
```

src/test.js innehåller den ljudlösa provtagningen på 5,1 sekunder. Den är tidsstyrd och kan spelas i valfri riktning. Automatisk blinkning i testvyn är separat.
Denna version har en fast trekvartsvinkel. Tilt lutar huvudet i bildplanet.

## Bygg om efter ändringar

Kör node build.cjs och sedan node check.cjs i projektmappen med Node 20 eller senare. Inga paket behöver installeras.

## Modell och scenspel

[Emma i 001 och 002 · PDF](sheets/Emma.pdf) · [Modell](sheets/01-Modell.png) · [Uttryck](sheets/02-Uttryck.png) · [Tal](sheets/03-Tal.png) · [Händer](sheets/04-Hander.png) · [Scenspel](sheets/05-Scenspel.png)

Emma har mörk page med kantig lugg, runda sköldpaddsmönstrade bågar, fräknar, liten vinklad näsa och röda läppar. Hon bär vinröd tröja, svart A-linjekjol, täta strumpbyxor och svarta Dr. Martens med gul söm. I kön hänger den svarta tygkassen med knytnäven i kvinnomärket på höger axel. Utanför Pustervik bär hon en grön bomberjacka med en rund märkknapp. På balkongen har hon tröjan utan jacka och kasse.

Emma är kortare än Ingrid även i kängorna. När de står bredvid varandra på samma plan ligger Emmas axlar och ögon lägre än Ingrids. Emma tittar lätt uppåt när de möter varandras blick.

[Prova lederna med Ingrid](../../produktion/04/lager/Lagerstudio.html) · [Bildprompter](sheets/Prompt.md)
