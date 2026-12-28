# Hipstermania • Ingrid

Öppna dist/index.html i en webbläsare. Testvyn körs helt lokalt utan installation.
B blinkar. R återställer. Piltangenterna styr blicken när reglagen saknar fokus.
Välj ett uttryck och finjustera. Exportera SVG sparar en fristående stillbild med genomskinlig bakgrund. JSON sparar inställningarna för samma pose.
För att få med stängda ögon i filen använder du reglaget Slutning. Tillfällig automatisk blinkning bakas inte in i posen.

## Använd i en scen

src/ingrid.js har inga externa beroenden. I en webbläsare laddar du filen som ett vanligt skript före scenens kod.
Använd unika id:n för flera figurer på samma sida.

```js
const pose = {...Ingrid.presets.Orolig, x: -0.5, tilt: -8};
document.querySelector("main").innerHTML = Ingrid.svg(pose, "ingrid1");
const rig = document.getElementById("ingrid1");
Ingrid.paint(rig, {...pose, mouth: "talk", open: 0.6});
```

X och Y går från −1 till 1, positivt är höger och nedåt. Lids och open går från 0 till 1. Tilt är grader medurs, högst 23 åt varje håll. Slant vinklar ögonlocken och asym flyttar dem i motsatta riktningar, båda från −1 till 1.
Munformerna heter flat, smile, sad, talk, o och teeth. Posen i JSON kan skickas direkt till Ingrid.svg eller Ingrid.paint.
För jämnare uppspelning på långsammare enheter kan man stänga av pappersfiltret med Ingrid.svg(pose, "ingrid1", false).

## Rendering i Node

```js
const Ingrid = require('./src/ingrid.js');
const IngridTake = require('./src/test.js');
function render(frame, fps = 24) {
  return Ingrid.svg(IngridTake.at(frame / fps));
}
```

src/test.js innehåller den ljudlösa provtagningen på 5,1 sekunder. Den är tidsstyrd och kan spelas i valfri riktning. Automatisk blinkning i testvyn är separat.
Denna version har en fast trekvartsvinkel. Tilt lutar huvudet i bildplanet.

## Bygg om efter ändringar

Kör node build.cjs och sedan node check.cjs i projektmappen med Node 20 eller senare. Inga paket behöver installeras.
