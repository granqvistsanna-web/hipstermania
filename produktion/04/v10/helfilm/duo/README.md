# Toalettkön och Sejdeln · Duo

[Hela filmen](Toalettkon-Duo-9x16.mp4) · [Elva scener före och efter](Before-After.mp4) · [Svensk text](Toalettkon-Duo.srt)

I jämförelsen visas [ICA](../ica/README.md) till vänster och Duo till höger. Tiden under bilderna avser hela filmen. Ljudet, de 90 textskyltarna och alla klipptider kommer från ICA. De provisoriska replikerna ”Vems är dom?” och ”Mina” är kvar.

## Följ samspelet

| Tid | I bild |
| --- | --- |
| 00:14 | Ingrid synar Emmas tröja. Blicken går ned före hakan. |
| 00:26 | Emma höjer armen och låter pekfingret följa efter. Utsnittet ger handen plats. |
| 00:42 | Ingrid öppnar handen mellan dem på ”ironiskt”. I nästa närbild räcker det med blicken. |
| 01:10 | Emma tittar ned, ändrar sig och söker Ingrids blick igen. |
| 02:05 | Emma stannar upp och låter handen passera under burken. Ingrid reagerar en stund senare. |
| 02:32 | Ingrid växlar blicken medan hon lämnar över ölen och håller kvar kortet. |
| 03:15 | Se hur de reagerar i tur och ordning på ”mina” och ”våra”. |
| 03:39 | På Sejdeln får Emma le först. Ingrid svarar med en liten rörelse. |

## Ändra spelet

`rigg.cjs` hämtar rörelser från båda Spine-riggarna i `characters/studio/rig-hero` med Rig Heros läsare. `performance.js` anpassar dem till figurerna i varje scen. Filmens egna teckningar ger fortsatt profil, kläder, fingergrepp och munformer för tal. Pekning, vinkning och V-tecken används som rörelsekällor. Styrkan och timingen ändras efter repliken.

I `performance.js` anges tiderna i bildrutor från noll vid 24 bilder/s. Anropen `E(...)` och `I(...)` anger start, höjdpunkt, sista hållna ruta och slut. För att behålla blicken på ett föremål används `null` som blickmål. Listan `gestures` styr fria armar. Funktionen `gesture` justerar Emmas befintliga handrörelser vid dörren.

## Bygg från projektroten

Behåll underlaget för ICA, inklusive filmen, mixen och rörelseloggarna i `renders/ica10`. Använd samma miljö som för ICA samt Rig Hero och de två Spine-filerna.

```sh
d=produktion/04/v10/helfilm/duo
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules:$PWD/node_modules"
PAGES=4 node "$d/render.cjs" film
python3 -B "$d/audit.py"
python3 -B "$d/build.py"
```

Renderingen använder mjukvarurasterisering. Vid export jämförs andelen nästan svarta bildpunkter med ICA i varje ruta för att fånga bortfall av ansikten och bakgrunder. För att bara granska några rutor kan man köra `node "$d/render.cjs" test 658 1027 3014 5324`. Bilderna hamnar i `renders/duo10`.
