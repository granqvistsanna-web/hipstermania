# 4C · Dörren

[Filmprov](Dorren.mp4) · [Helfilm](Toalettkon-v6.mp4) · [Manus 6](../Toalettkon-manus-v6.docx) · [Manus som text](manus.txt)

Utdraget börjar med plastkortet och slutar efter vaktens förklaring. Det omfattar 819 rutor i 1920 × 1080 vid 24 bilder per sekund. Helfilmen är 3 min 40 s. Den utgår från höjdversionen med kortare Emma och ersätter rutorna 3614–4177 i den filmen.

| Tid i provet | Händelse |
| --- | --- |
| 00:07,2 | Första försöket med ICA-kortet. |
| 00:08,4 | Båda stannar upp vid klicket. |
| 00:10,5 | Glasögonen pekar uppåt två gånger. Mustaschen nickar med. |
| 00:14,1 | Ingrid snäser ”Vi behöver inte din mansplaining nu.” |
| 00:17,0 | Ingrid vinklar upp kortet i två steg. |
| 00:21,8 | Kortet viker sig. |
| 00:23,8 | Emma och Ingrid backar. |
| 00:26,4 | Vakten avbryter. |
| 00:31,4 | Glasögonen sänker handen och Mustaschen kryper ner i kragen. |
| 00:32,7 | Fötterna kommer långsamt ner. |

Ingrids svar på rådet är en ny tagning med ElevenLabs Ingrid 1, modell v3. Övriga repliker kommer från manus 5. Korridorljudet ligger kvar mellan replikerna. Kortet och stegen använder korta klipp ur ljudet i 4G. Ingrid markerar ”nu” med en snabb huvudrörelse efter en kort paus. Alla repliker har valbar svensk text.

## Export från projektroten

[Glasögonen](../../../characters/biroller/sheets/03-Glasogonen.png) och [Mustaschen](../../../characters/biroller/sheets/04-Mustaschen.png) hämtas direkt från modellbladen. [Bildriggen](../biroller/mesh.js) animerar ansikten, axlar och pekhand på ett eget lager i korridoren. När Ingrid svarar ser vi Glasögonen till vänster om Emma.

Bygget läser Hojdstudio.html, ljudmixen i 4g och replikfilerna i v5. Scenens lokala ruta 0 i dorren.js infaller på filmprovets ruta 173.

```sh
python3 produktion/04/v6/klipp.py
export NODE_PATH="$PWD/renders/4a-review/node_modules"
node produktion/04/v6/render.cjs prov 29 90 112 139 191 258 351 457 470 595 635
node produktion/04/v6/render.cjs film
python3 produktion/04/v6/helfilm.py
```

## Enklare händer

[Hela filmen i 16:9](Toalettkon-v6-enkla.mp4) · [Jämförelse i halvfart, 30 sekunder](Hander-enkla-jamforelse.mp4)

I jämförelsen syns den tidigare versionen till vänster och den nya till höger. De tolv utsnitten är utan ljud. Helfilmen har samma ljud och valbara svenska text som Toalettkon-v6.mp4.

[Handriggen](../../../scenes/film/enkla-hander.js) samlar fingrarna i en rundad form med två korta linjer. Pekfingret får en egen rörelse när det lyfter fliken. Enskilda fingrar syns också när Emma visar fyra och när Ingrid för två fingrar till munnen. Redan tecknade bakgrundsfigurer är oförändrade.

Bygg varianten från projektroten efter exporten ovan. Använd en egen arbetsmapp för bildrutorna.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
work="$(mktemp -d)"
pass=produktion/04/fortsattning/polish
node scenes/film/package.cjs --enkla "$work"
node "$pass/render.cjs" "$work" --enkla render
node "$pass/render.cjs" "$work" --enkla mix
python3 "$pass/granska.py" --enkla --jamfor
```
