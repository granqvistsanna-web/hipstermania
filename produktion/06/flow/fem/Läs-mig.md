# Café Publik · Fem tagningar

**Nytt bordsprov** · [Vi gick ju till Yaki](v2/Yaki.mp4) · [Utan text](v2/Yaki-utan-text.mp4) · [Båda mobilerna på bordet](v2/Bord.jpg) · [Ingrid håller mobilen](v2/Fia.jpg)

Glasen står kvar och Ingrid håller redan mobilen i scenen. Provet nedan med glaslyft är en tidigare version.

[Glaslyft i normal fart](Glaslyft.mp4) · [Greppet i halvfart](Grepp-halvfart.mp4) · [Alla fem tagningarna](Publik-Flow.mp4)

[Klipplista för alla 46 klipp](Klipp.csv) · [Öppna i Flow](https://flow.google.com/project/90f0b25f-9e0b-4832-be0a-927515440698)

Använd bara bilder från **Flow-start** för generering. Alla är målade, har jämn grön bakgrund, tomma ansiktsytor och tomma händer. Ansikten och Emmas glasögon hör till montaget. Ingrids topp har ett tunt, halvgenomskinligt lager över en svart underdel.

| Nr | Namn i biblioteket | Startbild | Avsedd användning |
| --- | --- | --- | --- |
| 1 | Brunette makes a point | Emma.png | Emma gör en poäng med ett finger. |
| 2 | Person shrugs on green screen | Ingrid.png | Ingrid rycker på axlarna. |
| 3 | Person performs hand gesture | Emma.png | Tomt grepp för glaset. |
| 4 | Person tapping fingers at waist | Ingrid.png | Två tryck. Placera mobilen efter fingertoppen. |
| 5 | Brunettes leaning on blonde shou… | Axeln.png | Emma lutar sig mot Ingrids axel i slutet. |

Alla fem skapades med låst kamera som instruktion, 360p, 4 sekunder, en variant. De första fyra är stående och den sista liggande. Emma-grepp.png är en oanvänd reservbild för grepprovet. Kontroll.png visar utsnitt av de fyra källbilderna.

## Tidigare stillbildsprov

Bordsprov.mp4 visar avsnittet 95,4–117,0 sekunder som klippta stillbilder med sorl, ljus, kamera och text. Det innehåller inga Flow-rörelser eller röster. Grepprov.jpg visar handens placering med ett vektorglas bakom de målade fingrarna. Ansiktena i Montage är målade för stillbildsprovet. Ingen originalrigg används.

Kör från den här mappen med Node, Sharp och FFmpeg. Kör först `node start.cjs` för startbilderna, sedan `node bord.cjs` för bakgrund, rekvisita och stillbilder och sist `node prov.cjs` för filmen. Glas och telefoner hämtas ur bildmanus/rutor.cjs.

## Rörelseprov

I mappen 720p finns alla fem uppskalade exporter. Varje tagning omfattar 96 bildrutor vid 24 b/s. Det stående montaget har 1080 × 1920 bildpunkter. Rörelserna har normal hastighet utom i den separata närbilden i halvfart. Ansiktsdetaljerna följer huvudena som målade bildlager utan originalriggar. Sorlet kommer från det tidigare ljudprovet. Ingen dialog eller text ligger över rörelserna.

| Tid i Publik-Flow | Tagning | Iakttagelse |
| --- | --- | --- |
| 0–4 s | 1 | Emma pekar. Handen går tidvis utanför bild. |
| 4–8 s | 2 | Ingrids axelryckning och öppna hand visas i motbild. |
| 8–12 s | 3 och 4 | Emma lyfter glaset, håller kvar det vid munnen och sänker det. Ingrids finger är för högt för att nå mobilen. Använd rörelsen som gest. |
| 12–16 s | 5 | Närmare utsnitt på axelkontakten. Händerna byter läge något i klippet. |

Glaset följer mätpunkterna i tagning 3. Masken hämtar fingrarna från den filmade handen, med tummen bakom glaset när handen öppnar sig. Vätskeytan hålls vågrät under lutningen. Starten visar en hand som redan ligger mot glaset. Det finns inget separat grepp från sidan och inget helt släpp. Vid högsta läget är handen ganska öppen. För en kortare klunk kan man klippa till Ingrid efter ca 1,8 s och återta Emma när hon sänker glaset, ca 3,1 s in i Glaslyft.

För att göra om rörelseprovet, kör följande i denna mapp. Det kräver Python med NumPy, SciPy och OpenCV, plus Node, Sharp och FFmpeg. Miljö och stående bildformat utgår från bord.cjs.

```sh
python3 montage.py "$(mktemp -d)" rebuild grip all
```
