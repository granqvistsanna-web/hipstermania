# Karaktärsstudio

Öppna [Karaktarsstudio.html](Karaktarsstudio.html) direkt i webbläsaren. Bilder, reglage och båda riggarna ligger i samma fil. Ingen server behövs.

[Se Ingrids ansikte](Karaktarsstudio.html#ingrid) i vila. Efter visar ljusblonda ögonbryn, fräknar, svagt rosa läppar och en jeansjacka utan märkknapp. Prova **Vrid huvudet**, **Ögonbryn** och **Öppna munnen** under **Ansikte**.

[Prova Mobil](Karaktarsstudio.html#mobil) för att se hur pekfingret går bakom telefonens kant. Skärmen är vänd mot figuren. Dra i telefonen i Efter så följer pekhanden med under trycket på rutorna 47–50. Pekhandens egna reglage finjusterar träffpunkten.

[Prova Emmas jacka](Karaktarsstudio.html#jacka) för att se märket i vila. Under **Kropp** kan du slå på och av den gröna jackan. Valet följer Emma mellan poser och sparas i JSON-filen. **Återställ** tar av jackan. I Efter har Emma fräknar under glasögonen och röda läppar som följer munformerna.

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

Redigera rigg.js, studio.js, emma.cjs, ingrid.cjs, studio.html och studio.css. Jackans geometri hämtas från scenes/film/sejdeln.js och märket från emma-pin.png. Bygg med `node characters/studio/build.cjs` från projektroten. Bygget använder sharp, filmens ritfunktioner och karaktärernas 04b.png och sheets/rigg/01-Modell.png. Testa med `node characters/studio/check.cjs` när Playwright och Chromium finns tillgängliga. Ange NODE_PATH till Playwright-installationens node_modules om den är extern.

## Rubberhose 2D

[Öppna provstudion](rubberhose/Rubberhose.html) eller [se jämförelsen i 12 sekunder](rubberhose/Emma-Ingrid.mp4). HTML-filen innehåller båda figurerna och fungerar utan server. Provet ändrar inga filmscener.

Välj figur och arm i bild. I **Jämför** syns karaktärsstudions förbättrade rigg till vänster och den böjliga riggen till höger. **Visa rigg** visar leder och rörelsebanan genom ärmen. Med **Automatisk** följer armbågen posens tecknade djup. **Medurs** och **Moturs** beräknar i stället böjen från axeln till handleden. Sänk rundningen för en skarpare armbåge. Tillåten töjning styr hur långt en låst hand kan nå. Kompression låter armen kortas när handen kommer nära kroppen.

Dra i handen eller välj **Lås hand**. Handleden behåller sitt mål när figuren rör sig. Om målet ligger utom räckhåll visar **Saknar** avståndet i riggens pixlar. **Släpp hand** återgår till gesten. Vid mobiltrycket på ruta 47–50 kan du dra själva mobilen så följer fingret med inom räckvidden. En låst pekhand styrs separat. **Knäböj** visar båda figurerna i helfigur och håller skorna kvar på golvet. **Spara bild** exporterar båda vyerna i PNG utan hjälplinjer. Reglagen sparas bara under den öppna sessionen.

Motorn och instruktionerna finns i [rubberhose-2d](../../.agents/skills/rubberhose-2d/SKILL.md). Kör från projektroten med Node, sharp och Playwright. Ange NODE_PATH vid extern Playwright-installation och CHROMIUM om webbläsaren finns på en egen sökväg.

```sh
node .agents/skills/rubberhose-2d/scripts/check.cjs
node characters/studio/rubberhose/build.cjs
node characters/studio/rubberhose/check.cjs
```

Lägg till `--video` på sista raden för att bygga om jämförelsefilmen med FFmpeg.
