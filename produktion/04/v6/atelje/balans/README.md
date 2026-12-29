# Toalettkön med Sejdeln

[Hela filmen](Toalettkon-Sejdeln.mp4) · [Vakten](Vakten.mp4) · [Före och efter](Vakten-fore-efter.mp4) · [Svensk text](Toalettkon-Sejdeln.srt) · [Handprov](Handprov.html)

Den här 16:9-versionen bygger vidare på [Ateljé](../README.md) och följer manus 6. Huvudfilmen är 5 285 bildrutor. De sista 294 rutorna kommer från Sejdeln, inklusive scenen utanför Pustervik. Hela filmen är 3 min 52,46 s i 24 bilder per sekund. Den har valbar svensk text. Vaktens utdrag börjar vid 2 min 56,375 s och är 43,25 s.

## Kameravinklar

[Öppna galleriet](../../../../../backgrounds/04-vinklar/index.html) · [Se ett 16 sekunder långt kameraprov](../../../../../backgrounds/04-vinklar/Kameraprov.mp4) · [Se tolv handposer](Handposer.png)

När vi ser Emma och Ingrid bakifrån står kameran vid båsen och är riktad mot konsertlokalen. Lamporna är till vänster och affischerna till höger. Samma rum fortsätter bakom vaktens närbilder. [Motbilden](motbild.js) använder publikens rörelser och konsertljuset från filmen. [Sidovinklarna](vinklar.js) använder samma kakel, affischer och dörrar som huvudscenen. Baskern får en vy från dörrkarmen och killarna en vy från kön.

[Exporten av bakgrunderna](bilder.cjs) sparar åtta fristående bilder i 1920 × 1080. Bilderna 01, 02 och 04 används som animerade miljöer i filmen. Nummer 03 och 05 visar båsens placering och en lägre kamerahöjd. Nummer 06–08 är förslag på nya vinklar med ett tvättställ på väggen mittemot båsen. Grundillustrationerna för de tre vyerna ligger i [original](../../../../../backgrounds/04-vinklar/original).

## Scener att jämföra

| Tid | Bild |
| --- | --- |
| 00:05 | Från vänster står Mustaschen, Glasögonen, Emma och Ingrid. Kepsen läser på mobilen i förgrunden. |
| 00:24 | Burkarna öppnas. Ena handen håller om burken och den andra tar tag i ringen. |
| 01:56 | Emma lyfter handen. [Tre varianter](Handprov.png) visar hur konturen påverkar gesten. |
| 02:14 | Baskern har samma röda kappa, sjal och örhängen i båda klippen. |
| 02:31 | Kepsen räcker fram kortet till Ingrid, som står närmast dörren. |
| 02:56 | Vakten kommer in från vänster. I motbilden syns Emma till vänster och Ingrid till höger bakifrån. |
| 03:09 | Vakten visar vägen med tummen, sänker armen och vänder sig mot Emma och burkarna. |
| 03:40 | Klipp till Pustervik och därefter Sejdeln. |

## Bild och rörelse

[Figurerna](figurer.js) använder 04b-bilderna och modellbladen för Emma och Ingrid. Deras huvudstorlek jämförs från haka till hjässa. Ingrids knut tillkommer. Kropparna har förenklade silhuetter. [Händerna](hander.js) använder alternativ 3 med två streck och tre mjuka fingertoppar. Tumme och pekfinger har egna rörelser där de behövs, till exempel när en burk öppnas eller kortet byter hand. Vid uppräkningen av fyra band syns fyra fingrar.

[Rollerna](roller.js) använder PNG-bladen i characters/biroller/sheets. Vakten har egna fästen för huvud, armbåge och handled. Radion sitter på jackan, även när han vänder sig. Hans ögon och mun följer repliker och blickar. [Bildlagren](lager.cjs) läggs på i minnet när studion öppnas. Originalbilderna och äldre exporter är kvar.

## Bygg från projektroten

Använd samma lokala beroenden som Ateljé, samt Ingrid-exporten för huvudfilmens ljud, mix.wav i produktion/04/4g för slutet och Python 3 med NumPy för kontrollen.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
d=produktion/04/v6/atelje
GPU=1 PAGES=3 node "$d/render.cjs" film --wide --balans
GPU=1 node "$d/render.cjs" studie --wide --balans
GPU=1 node "$d/render.cjs" vinklar --balans --wide --provfilm
node "$d/balans/galleri.cjs"
python3 "$d/balans/kontroll.py"
node "$d/balans/jamfor.cjs"
```

Kontrollen jämför ljudet med båda källorna, läser tillbaka textspåret, avkodar hela filmen och skapar utdraget med vakten.
