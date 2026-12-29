# Karaktärsstudio

Öppna [Karaktarsstudio.html](Karaktarsstudio.html) direkt i webbläsaren. Bilder, reglage och båda riggarna ligger i samma fil. Ingen server behövs.

Öppna [Emma och Ingrid i helfigur](Karaktarsstudio.html#helfigur) för att se båda i Vila. **Tillsammans** visar de två förbättrade riggarna på samma golvlinje. Välj Emma eller Ingrid för att justera en figur i taget. Båda följer samma tidslinje och kommer med i **Spara bild**. **Spara pose** gäller den valda figuren.

Slå på **Helfigur** i **Jämför** för att se samma karaktär från topp till tå före och efter. Stäng av **Helfigur** för att se händer och ansikten närmare.

1. Välj Emma eller Ingrid. Välj en av åtta poser för att se den hållna gesten på ruta 48.
2. Starta uppspelningen med spelknappen. Tidslinjen omfattar fyra sekunder vid 24 bilder per sekund. Pilarna vid tidslinjen flyttar en bildruta i taget.
3. Dra en hand i valfri vy. I **Visa rigg** kan du också dra en axel eller armbåge i **Efter**. Vänster och höger avser sidorna i bilden. Armarna har begränsad räckvidd.
4. Använd **Armar**, **Ansikte** och **Kropp** för att finjustera. Reglagen ändrar hela rörelsen som förskjutningar från grundposen. Ett nytt posval återställer reglagen. **Ångra** tar tillbaka ändringen.
5. **Spara pose** laddar ned den aktuella figurens inställningar och bildruta i en JSON-fil för **Öppna pose**. **Spara bild** ger en PNG av vald vy utan rigglinjer. Spara det du vill behålla innan du stänger sidan.

## Jämförelse

Före använder armPose från filmens ensemble. Efter har individuella axlar, styrda armbågar med begränsad räckvidd, egna rörelsebanor, tygdetaljer och förskjutningar i blick och gester. Båda delar tidslinje, utsnitt och ansiktsunderlag.

I Efter har de sju handposerna enklare former. I Vila följer ärmar och handleder modellbladen för Emma och Ingrid. Vinka använder samma avslappnade form för den lediga armen. Emma har en kortare tröja med långa ärmar, en svart A-linjekjol och svarta strumpbyxor i alla poser i Efter.

De åtta provrörelserna är gjorda för studion. Två fingrar bygger på Ingrids gest i V10. I helfigur står fötterna kvar medan överkroppen rör sig. Emmas snörkängor och Ingrids sneakers hämtas från figurernas respektive modellblad. JSON-filen är avsedd för studion och ändrar inte filmens tagningar.

## Utveckling

Redigera rigg.js, studio.js, studio.html och studio.css. Bygg med `node characters/studio/build.cjs` från projektroten. Bygget använder sharp, filmens ritfunktioner och karaktärernas 04b.png och 01-Modell.png. Testa med `node characters/studio/check.cjs` när Playwright och Chromium finns tillgängliga. Ange NODE_PATH till Playwright-installationens node_modules om den är extern.
