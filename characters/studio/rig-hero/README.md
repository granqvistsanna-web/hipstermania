# Hipstermania · Fotoautomaten

[Emma och Ingrid vinkar](Emma-Ingrid-wave.mp4) · [Tre gester i helfigur](Emma-Ingrid.mp4) · [Fotoautomaten med ljud](Fotoautomat.mp4) · [Fotoremsan](Fotoremsa.jpg)

I projektmappen finns även [hela filmen med nytt slut](Toalettkon-Fotoautomat-9x16.mp4). Den stora filmfilen ligger separat från riggpaketet. Den nya scenen börjar efter 5 377 bildrutor, vid 03:44,042. Originalfilmen ligger kvar i produktion/04/v10/helfilm/acting.

## Scenen

Emma står till vänster och Ingrid till höger. Ingrid är spegelvänd i kompositionen. Båda använder samma skala och golvlinje. Kameran i fotoautomaten tar tre bilder. Du hör slutaren och pappersmatningen. Den nya scenen har inga nya repliker eller ny musik. Filmen behåller den tidigare bildströmmen och ljudspåret har kodats om vid sammanfogningen.

| Tid i helfigur | Animation | Gest |
| --- | --- | --- |
| 0–3 s | wave | Emma börjar vinka. Ingrid följer med egen rytm. |
| 3–6 s | point | Blicken går först. Emma pekar och Ingrid svarar sex rutor senare. |
| 6–9 s | peace | De lutar sig inåt och gör varsitt V-tecken. |

## Redigera

Öppna [Emmas rigg](Emma/rig.json) eller [Ingrids rigg](Ingrid/rig.json) med dataimport i Spine 4.2. Behåll mappen images intill respektive JSON-fil och atlas. Varje rigg innehåller åtta ben inklusive roten och 14 bildlager. Överarm, underarm och hand kan vinklas var för sig. Handen och huvudet byter teckning via opacitet. Benen står stilla och den vilande armen är ett lager. Dessa riggar är gjorda för stående gester. Ingen gångcykel eller läppsynk ingår.

Båda bygger på Karaktärsstudions Vinka, Efter, ruta 39. Ingrids hand ligger något längre in över jeansjackan. Emmas huvud vrids mindre i sidogesterna så att håret går fritt från axeln. Inga ändringar har gjorts i själva Karaktärsstudion eller tidigare riggar.

## Kontroll

Rig Hero 2.0.1 granskade skarvar, fotkontakt, utsnitt och avstånd mellan händer och huvuden. [Emma](review/e/review.json) och [Ingrid](review/i/review.json) har tre omgångar egenkontroll med bildbevis. Uppspelningen använde Spine Core 4.2.121 och Canvas 2D i Chromium, 24 bilder/s. Import i Spine Editor är inte testad.

Alla sex klipp återvänder till exakt samma bild. Fötterna står stilla, bilddelarna håller sig inom utsnittet och inga körfel uppstod. Rig Heros separata pixeltest godkände Emma. För Ingrid markerar det två avsiktliga öppningar i örhängena, 20–27 pixlar per ring vid teststorleken. Gränsen är 12 pixlar. Den har behållits och testutfallen ligger i review/i. [Närbild](review/i/earrings.png). Ett negativt kontrollprov flyttar benen i sista bilden och ger utslag på loopskarven.

## Bygge i projektet

Kör från projektroten med Node 22+, sharp, Playwright med Chromium, Spine Core 4.2.121, Python med Pillow, NumPy, OpenCV och SciPy, FFmpeg och ffprobe. Typsnitten i video.py hämtas från macOS. Bygget använder projektets lokala installation av Rig Hero. Använd ett nytt riggnamn vid ombyggnad. Exempel för Ingrid i en ny projektkopia med ledigt namn duo-i-2 följer.

```sh
d=characters/studio/rig-hero
w=renders/duo
node "$d/extract.cjs" "$w/source"
node "$d/build.mjs" "$w/source/I" duo-i-2 I
for clip in wave point peace; do
  node "$d/capture.cjs" .rig-hero/rigs/duo-i-2/ "$w/duo-i-2/$clip" "$clip" i
done
python3 "$d/check.py" "$w" duo-i-2
```

Byt I till E och i till e för Emma. För befintliga riggar kan capture.cjs läsa "$d/Ingrid/" och "$d/Emma/" direkt. När båda uppsättningarna finns i arbetsmappen kan video.py köras med argumenten "$w" stage booth och finish.py med "$w". De skriver nya videor på samma sökvägar som i denna mapp. Granskningsrapporterna gäller just de medföljande riggarna.
