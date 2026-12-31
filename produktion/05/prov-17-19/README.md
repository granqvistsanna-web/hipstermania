# Hipstermania · Balkongen · Bild 17–19

[Spela A](Balkongen-17-19-A.mp4) · [Spela B](Balkongen-17-19-B.mp4)

Jag rekommenderar **B**. Ingrid söker Emma först. När Emma svarar med samma lilla leende hinner man uppfatta deras samförstånd innan surret bryter in. A ger leendet mer ömhet och en tydligare vila.

| Klipp | Längd vid 24 b/s | Färdigt leende | Surr | ”Nu” | Sms |
| --- | --- | --- | --- | --- | --- |
| A | 240 rutor, 10 s | 92–115 | 116 | 127 | 144–239 |
| B | 228 rutor, 9,5 s | 92–103 | 104 | 115 | 132–227 |

Rutorna räknas från noll. B hoppar över 96–107 i A och har en kort övertoning i rumstonen. Båda visar samma sms i fyra sekunder. Johan börjar på 15, båda svarar på 48 och låset klickar på 77.

## Redigera och bygg

- `spel.js` styr repliker, ansikten och Johans hand. `bild.js` sköter kroppar, mobilgrepp och närbild. `rum.js` ritar balkongen med separata lager. Scenens ritmått är 816 × 459 med origo uppe till vänster.
- `rigg.cjs` hämtar filmens Canvas-huvuden, tal, fräknar, armbågsstyrning och V11c-kostym direkt ur projektet. `ljud.py` blandar [originaldialogen](../ljud/17-19-dialog.wav) med sorlet från filmens korridor.wav och lokalt skapade effekter. Kalle är Johans tillfälliga röst i underlaget.
- Kör från projektroten med Node, Playwright med Chromium, Python 3 med NumPy och SciPy samt FFmpeg och ffprobe. Om Playwright saknas i projektet kan du använda samma NODE_PATH som i [Duo](../../04/v10/helfilm/duo/README.md).

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules:$PWD/node_modules"
cd produktion/05/prov-17-19
bash export.sh
python3 qa.py
```

För enstaka rutor, kör exempelvis `node render.cjs 48 92 143 144`. Mellanfiler och granskningskartor hamnar i `work/`. Efter en komplett rendering kan `bash export.sh mix` exportera från befintliga rutor.

## Granskning

Bildserier i normalt tempo och halvfart samt separat ljudkontroll. Justerade räckets lager, Johans grepp och avståndet mellan huvudena vid mobillyftet. Emma stänger munnen något före Ingrid. Kontrollerade båda klippgränserna, sms-texten, längderna och ljudspåren. Export i H.264, 1920 × 1080, 24 b/s med AAC-stereo i 48 kHz.
