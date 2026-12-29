# 4B-01 · Vems?

[Film med valbar svensk text](4B-01.mp4) · [Första bilden](4B-01-000.png) · [Sista bilden](4B-01-094.png) · [Huvudriggar](4B-01.blend)

95 bilder i 24 b/s. Lokal ruta 0–94 motsvarar ruta 380–474 i korta V4. Första posen följer ruta 496 i Burkarna med vidare utsnitt. Ingrid behåller burken i samma hand som i 4A.

Emma söker Ingrids blick på ruta 15–18. Huvudet följer på ”hans svar”. Ingrid lyfter hakan på ”Vems?”. Emma börjar med slutna läppar på m-ljudet i ”Majas” på ruta 79. Filmen slutar mitt i ”killes”. Vid hopklippning fortsätter mixen utan övertoning från samplingspunkt 872812 i korta V4. Använd helst originalmixen över klippet.

## Ändra spelet

[spel.js](spel.js) styr blickar, huvudvridningar, händer och kroppar. [huvuden.py](huvuden.py) sätter nycklar på riggarna i Papper.blend. [film.cjs](film.cjs) lägger ihop huvudena med munanimationen, kropparna och den tecknade miljön. Blender-filen visar de båda huvudena bredvid varandra på transparent bakgrund. I Blender går det att ändra huvudets rotation, blick och hår med befintliga ben. Behåll riggarnas placering och kameran för att munnen ska följa ansiktet.

Kör från den här mappen med Node, Playwright med Chromium, Blender 5.3, FFmpeg, ffprobe och Python 3 med NumPy. Ange sökvägen till Blender i BLENDER om appen ligger utanför standardplatsen på Mac.

- `bash bygg.sh edited` renderar om med dina sparade ändringar i 4B-01.blend.
- `bash bygg.sh` bygger om allt från spel.js och Papper.blend. Den skriver över 4B-01.blend.
- `bash bygg.sh encode` använder befintliga bildrutor för att ändra till exempel textningen.

Mellanbilder och mätdata hamnar i `renders/3d/4B-01` i projektroten. [kontroll.py](kontroll.py) läser tillbaka filmen, jämför ljudet mot V4, kontrollerar texttiderna och mäter greppen i varje bild.
