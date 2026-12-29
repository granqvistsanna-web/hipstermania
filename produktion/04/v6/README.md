# 4C · Dörren

[Filmprov](Dorren.mp4) · [Manus 6](../Toalettkon-manus-v6.docx) · [Manus som text](manus.txt)

Utdraget börjar med plastkortet och slutar efter vaktens förklaring. Det omfattar 819 rutor i 1920 × 1080 vid 24 bilder per sekund. Helfilmerna till manus 5 ligger kvar med sin tidigare klippning.

| Tid i provet | Händelse |
| --- | --- |
| 00:07,2 | Första försöket med ICA-kortet. |
| 00:08,4 | Båda stannar upp vid klicket. |
| 00:10,5 | Killen börjar ge råd. |
| 00:14,1 | Ingrid snäser ”Vi behöver inte din mansplaining nu.” |
| 00:17,0 | Ingrid vinklar upp kortet i två steg. |
| 00:21,8 | Kortet viker sig. |
| 00:23,8 | Emma och Ingrid backar. |
| 00:26,4 | Vakten avbryter. |
| 00:32,7 | Fötterna kommer långsamt ner. |

Rösterna kommer från de separata tagningarna till manus 5. Korridorljudet ligger kvar mellan replikerna. Kortet och stegen använder korta klipp ur ljudet i 4G. Ingrids nya replik har tillfälliga munformer och visas direkt i bild. Övriga repliker har valbar svensk text.

## Export från projektroten

Bygget läser Hojdstudio.html, ljudmixen i 4g och replikfilerna i v5. Scenens lokala ruta 0 i dorren.js infaller på filmprovets ruta 173.

```sh
python3 produktion/04/v6/klipp.py
export NODE_PATH="$PWD/renders/4a-review/node_modules"
node produktion/04/v6/render.cjs prov 29 191 258 351 457 470 635
node produktion/04/v6/render.cjs film
```

En ny tagning med första stavelsen vid filstart kan läggas som Ingrid-mansplaining.wav i den här mappen. Repliken börjar på provets ruta 340 och har plats för 55 rutor, cirka 2,29 sekunder. Vid ny export flyttas då texten till undertextspåret. Justera munformerna i dorren.js mot tagningen.
