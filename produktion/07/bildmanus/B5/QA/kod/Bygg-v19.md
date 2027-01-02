# 004  Bildversion v19

Kör kommandona från QA med samma projektträd. Alla bildtider räknas i 24 bilder per sekund med första rutan som noll. Intervallen nedan inkluderar båda rutorna. [Bildlistan](../prov/v19/val.json) och [monteringsfilen](../prov/v19/montage.txt) anger exakt vad som ingår.

## Kontrollera en kopia

Följande monterar samma film utan omkodning, kontrollerar alla tidsstämplar och jämför filen med godkänd v19. Bara den tillfälliga kopian tas bort. Den faktiska ommonteringen görs med FFmpeg från [godkann.py](godkann.py). Inga leveransfiler öppnas för skrivning.

```sh
python3 -B -c "import sys; sys.path.insert(0,'kod'); import godkann; godkann.check('v19')"
shasum -a 256 -c kontroll/leverans-v19.sha256
```

[Kontroll av källor och tagningar](../kallor/Las-mig.md) beskriver vilken version av B5 som ligger till grund för före-kolumnen. Koden i kallor är arkivmaterial med de ursprungliga sökvägarna. All körbar bildbearbetning för den här versionen utgår från [film.py](film.py) och [den isolerade renderaren](bas/omtag.py).

## De femton delarna

| Del | Rutor | Hur den byggdes |
|---|---|---|
| 00 | 0–59 | [Regn](ringar_v17.py), [hund och gata](gata_v15a.py), [koppel](gata-v04.cjs) |
| 01–02 | 60–495 | [B och B2](emma_v08.py), [Ingrids fingerkant](fingerkant_v18.py) i första halvbilden, [hårmask](page_v19.py) |
| 03 | 496–673 | [C2 och cigarett](grepp_v05.py), [fingrar](fingrar_v09.py) |
| 04 | 674–864 | [Seminariebord](grupprum-v02.cjs), [rekvisita](laddare-v01.cjs), [rörelse](minne_v02.py), [klipp](laddare_v12.py) |
| 05 | 865–1308 | [Ingrid D](ingrid_v10.py) |
| 06 | 1309–1571 | [Samma fingrar i närbild](fingerkant_v18.py) |
| 07 | 1572–2067 | [D2 och blick](lyssna_v13.py), [telefon](telefon-v01.cjs), [kommentar](konto-v03.cjs), [svarsfält](konto_v13b.py) |
| 08 | 2068–2242 | [D3](ingrid_v10.py) med [reaktion efter strykningen](svar_v07.py) |
| 09 | 2243–2472 | [B3](emma_v08.py) med [rensad alfa](page_v19.py) |
| 10 | 2473–2938 | [Aska](aska_v06.py) på den befintliga posen |
| 11–12 | 2939–3011 | [Vagn](vagn-v01.cjs), [gatsten](gata_v15a.py), [ljus](ljus_v16.py) |
| 13 | 3012–3097 | [B5:s egen helbild](../prov/v00/13.mp4) |
| 14 | 3098–3475 | [Rollspel](roll_v11.py), med samma stilla bakgrund fram till svart |

## Om arbetet fortsätter

[Texten](manus_v07.py) utgår från den frysta SRT-filen. Kort 45 är struket. Den senare repliken om att sitta hemma ligger kvar. [Rollistan](manusunderlag_v01.py) kopplar de 70 återstående korten till både filmens repliknummer och numret i ursprungsmanus. Ordningsnumret i tabellen är ett annat begrepp än ett textkorts nummer.

För en ny klippning, använd ett nytt versionsnamn och egna utdata. En scen kan byggas ensam med `render` i [film.py](film.py). Funktionen tar emot sökväg i QA, första ruta, första ruta efter klippet och bildfunktion. Varje version som har egna riggtillstånd laddar dem i ett separat program. De stilla ansiktsbilderna hämtas ur [riggbanken](riggbank_v01.py) med verifiering mot [originalens kontrollsummor](../kontroll/b5-v00.sha256). B5:s egna lager fungerar också om banken saknas. Varje kommando körs med Python 3, OpenCV, NumPy och vid behov SciPy och Pillow. De ritade lagren använder Node med projektets canvas. Uppspelningen använder lokal Chrome med Playwright. Macens systemtypsnitt används i den separata jämförelsen.

[Kontroll av bild och text](kontroll.py) läser filmens hela bildström. [Granskning av låsningen](stilla_v11.py) mäter kodningsbruset mellan rutorna utanför de båda ansiktsmaskerna. [Leveranskontroll](slut_v02.py) jämför den färdiga kopian mot den ommonterade kandidaten. [Samlad kontroll](bevis_v01.py) går sedan igenom visningar, rutor, text och filer. Det fristående ljudprovet kan kontrolleras med [ljudkontroll_v01.py](ljudkontroll_v01.py).
