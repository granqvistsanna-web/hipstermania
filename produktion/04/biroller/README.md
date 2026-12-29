# Biroller i Toalettkön · Meshprov

[Öppna Meshstudio](Meshstudio.html) · [Se alla sju klipp, 13,7 s](../../../renders/biroller/Biroller.mp4) · [Se hela filmen](../../../renders/biroller/Toalettkon-biroller.mp4) · [Modellblad](../../../characters/biroller/sheets/Biroller.pdf)

**Meshstudio.html** innehåller bilder, rörelse och ljud. Öppna den lokalt i en webbläsare med WebGL 2. Börja med **Killarna · Mer uppåt** och kryssa i **Visa nät**. Stega med pilarna. Dra **Rörelse** till noll för att se kroppens ursprungliga pose. Ögon och mun följer fortfarande dialogen. Reglaget påverkar bara förhandsvisningen.

## Var syns ändringarna?

Klippningen följer [ljusversionen av manus 5](../fortsattning/polish/README.md). Rutorna nedan räknas från noll inklusive introt. Båda gränserna i tabellen ingår.

| Rutor | Bild | Spel |
| --- | --- | --- |
| 2526–2554 | Kepsen | Först låset, sedan sucken. Hakan går upp innan axlarna sjunker. |
| 3315–3396 | Baskern | Hon lyfter bröstet och trycker handen mot halsduken på ”andra”. |
| 3614–3656 | Kepsen | Hon sträcker fram kortet. Klippet går tillbaka till originalets närbild före det gemensamma greppet. |
| 3787–3875 | Glasögonen och Mustaschen | Pekfingret markerar två råd. Kompisen nickar efter det första. |
| 4148–4177 | Samma två i nya poser | Pekfingret försvinner. Kompisen drar in hakan när vakten säger ”ur funktion”. |
| 4730–4753 | Vakten | En nick och en blinkning under första ”Mm”. |
| 4843–4874 | Vakten | Bara blicken flyttar sig den andra gången. |

## Så fungerar riggen

[mesh.js](mesh.js) läser åtta bröstbilder ur de fem [PNG-bladen](../../../characters/biroller/README.md). Varje pose använder ett eget nät. Koordinaterna i `actors` utgår från vänsterkanten och rad 590 i bilden. Pappersbakgrunden görs genomskinlig i minnet. Varje punkt har fasta texturkoordinater och vikter för hals, överkropp och arm. Huvudet roterar runt nacken. Kort och hand har samma förflyttning i greppet. En kontroll av varje triangels orientering stoppar exporten om nätet viker sig.

Ögon och talmun ritas på texturen innan den läggs på nätet. Bokstavstider och ljudstyrka kommer från [tider.json](../v5/tider.json). Bakgrunden är [korridoren](../../../backgrounds/04-ko.png) med eget ljus. Den skiljer sig något från övriga tagningar i filmen.

Nätet fungerar bäst för små rörelser inom en pose. När en hand ska passera framför ansiktet eller lämna ett föremål behöver handen och föremålet egna lager. Här används filmens tidigare grepp och dörrkontakt. För större vändningar behövs fler ritade vinklar. Närbilderna är uppskalade från modellbladen och därför mjukare än de större originalriggarna.

## Bygg från projektroten

Använd Node, Playwright med Chromium, FFmpeg och ffprobe. Videofilerna ligger lokalt i `renders/biroller` utanför Git. Skriptet bygger den fristående studion från [studio.html](studio.html) och [mesh.js](mesh.js).

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
node produktion/04/biroller/render.cjs klipp
node produktion/04/biroller/test.cjs
node produktion/04/biroller/render.cjs mix
node produktion/04/biroller/kontroll.cjs
```

`klipp` bygger studion och den korta filmen med dialog från v5. `prov` bygger bara studion och kontrollbilder. `mix` infogar klippen i `produktion/04/fortsattning/polish/Toalettkon-ljus.mp4` och sparar en ny film. Med `BIROLLER_FILM` kan du välja en annan lokal version med samma 5 030 rutor, 24 bilder/s och ljud och text från v5. `render` kör klipp och mix i följd.

Exporten kontrollerar antal rutor, format, ljudpaket och svensk text. `kontroll.cjs` jämför bilden före, första, mittersta, sista och närmast efter varje infogat klipp mot respektive källa. `test.cjs` provar webbläsarens reglage och uppspelning.
