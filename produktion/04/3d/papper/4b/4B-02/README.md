# 4B-02 · Eventet

[Film med valbar svensk text](4B-02.mp4) · [Första bilden](4B-02-000.png) · [Sista bilden](4B-02-158.png) · [Huvudriggar](4B-02.blend)

159 bilder i 24 b/s. Lokal ruta 0–158 motsvarar ruta 475–633 i korta V4. Kameran går närmare mitt i ”killes”. Emma behåller munformen från 4B-01 och möter Ingrids blick på ruta 18. Ingrid väntar medan Emma talar.

| Ruta | Replik och rörelse |
| --- | --- |
| 0–55 | ”…lles. På eventet.” Blicken går först och huvudet följer. |
| 56–135 | ”När jag skrev att det var problematiskt att dom hade bokat” Emma öppnar handen på ”problematiskt” och låter burken stanna nere. |
| 136–158 | ”fyra indieb…” Handen är fortfarande öppen när bilden klipper. |

[publik.cjs](publik.cjs) styr publiken i den här bilden. Åskådarna skiftar vikten långsamt och rör sig bara lite i höjdled. Första och sista bilden följer publikens ursprungliga poser. Scenljuset och kön behåller sin egen rytm.

## Ljus och karaktärer

[Spela jämförelsen](4B-02-jamforelse.mp4) med [föregående version](4B-02-before.mp4) till vänster och den nya till höger. Båda använder samma stillsammare publik, bildutsnitt, tal och rörelser.

Utgångspunkten är [Emma](../../../../../../characters/emma/cels/04b.png), [Ingrid](../../../../../../characters/ingrid/cels/04b.png) och [bilden med vakten](../../../../../../referenser/04-vakten.png). Emma har en bredare page, ojämn lugg och varmare bågar. Den runda nästippen sitter kvar under bryggan. Ingrid har fått en längre, spetsigare profil, smalare haka, tunnare ringar och en längre hårslinga.

[stil.py](stil.py) sätter färger för skugga, grundton och ljus på huvudriggarna. Kornet följer ytorna. [tyg.cjs](tyg.cjs) lägger små ljusa och mörka partier på tröja, jacka och hand i de tecknade lagren. Ändringarna gäller bara 4B-02. Kör `bash jamfor.sh` efter ny export för att uppdatera jämförelsen.

## Klippning

[klipp.json](klipp.json) innehåller båda gränsposerna. E och I betecknar Emma och Ingrid. Handens fyra värden i palm är x och y relativt Emmas kropp, vinkeln i grader och hur öppna fingrarna är. Burkarnas koordinater utgår från lockets mitt i den tecknade scenens 640 × 360 innan kameran beskär bilden.

Ljudet är hämtat från korta V4:s mix.wav vid 44,1 kHz från samplingspunkt 872812 till precis före 1164975. Använd originalmixen över klippgränserna vid slutmontering. Nästa bild börjar vid ruta 634 i den korta versionen.

## Redigera eller rendera igen

[spel.js](spel.js) styr kroppar, huvudrörelser, blickar, händer och munformer. [huvuden.py](huvuden.py) sätter nycklar på huvudriggarna. Blender-filen visar de två huvudena mot en transparent bakgrund. [film.cjs](film.cjs) lägger på munnar, kroppar, burkar och miljö med samma tecknade lager som i 4B-01.

Kör från den här mappen med Node, Playwright med Chromium, Blender 5.3, FFmpeg, ffprobe och Python 3 med NumPy. Ange Blender-sökvägen i BLENDER om appen ligger utanför standardplatsen på Mac.

- `bash bygg.sh edited` renderar om med dina sparade ändringar i 4B-02.blend. Behåll riggarnas placering och kameran för att munnarna ska följa ansiktena.
- `bash bygg.sh` bygger om allt från spel.js och Papper.blend och skriver över 4B-02.blend.
- `bash bygg.sh encode` återanvänder cachade bildrutor för till exempel ny textning.

Mellanfilerna finns i `renders/3d/4B-02` i projektroten. [kontroll.py](kontroll.py) läser tillbaka den färdiga filmen, jämför ljudet mot V4 och kontrollerar texttider, grepp, blick och handens öppning.
