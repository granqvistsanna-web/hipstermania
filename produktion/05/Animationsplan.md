# Balkongen – animationsplan

[Spela bildmanuset](bildmanus/Balkongen.html) · [Se alla 24 bilder](bildmanus/Balkongen.pdf) · [Läs manuset](manus.txt) · [Öppna klipplistan](Klipplista.csv)

**Första provet är de tio sekunderna från Johans fråga till basistens sms.** Skämtet hänger på att Emma och Ingrid för en gångs skull är helt överens och får njuta av det en kort stund. Om leendet kommer efter vibrationen ser det ut som att dom ler åt sms:et. Börja därför med blicken, dörrljudet och pausen.

## Så bygger vi scenen

Använd samma pappersklippta 2D-stil och Canvas-rigg som i *Toalettkön*. Låt de 24 bilderna styra utsnitt och nyckelposer. Bygg en gemensam balkong med separata figurer och föremål. Då kan Ingrids ögon röra sig medan resten av henne står helt stilla. Det håller också fräknar, glasögon och räcke på plats genom klippen.

| Del | Återanvänd | Bygg för Balkongen |
| --- | --- | --- |
| Ansikten och tal | [Filmens samspel](../04/v10/helfilm/duo/README.md) och [blickregin i V11c](../04/v11/mesh/regi.js) som rörelsereferens. | Egna poser och repliktider i scen 05. Fäst fräknarna i ansiktet. Låt pupillerna leda huvudvridningen med två eller tre bildrutor när någon upptäcker något. |
| Kropp och kostym | [V11c:s kostym](../04/v11/mesh/kostym.cjs) och [Ingrids detaljbild](../04/v11/mesh/Ingrid.jpg). | Låt nätet följa överkroppen under jackans slag. Behåll ljusa bryn, guldörhängen och jacka utan knapp. Teckna ryggarna för bild 16 och Ingrids högervända profil för slutet. |
| Händer | [Spine-gesterna](../../characters/studio/rig-hero/README.md) ger exempel på armarnas rytm. De har ingen läppsynk. | Teckna grepp för cigg, paket, mobil och citationstecken. Ge överlämningen egna handposer. En tecknad hand kan bytas just när fingrarna sluts. |
| Rummet | Bild [02](bildmanus/rutor/02.png) styr geografin, [01](bildmanus/rutor/01.png) närljuset och [21](bildmanus/rutor/21.png) räckvidden till dörren. | Från bakre till främre lager kommer kök och lampa, Johan och basisten, glas med droppar, dörr med Fi-dekal, skådespelarna, räcke och burk. Låt armar och föremål passera framför räcket där det behövs. |
| Mobil och glas | Samma svarta mobil i 04, 11 och 19. | En gemensam sms-vy med riktig text i tre utsnitt. En mask på fönstret följer ärmen i 16 och ligger kvar i 20. Håll köket glest. Visa endast Johan och basisten när dom behövs. |

**Teknikval.** Lägg scenen i en egen spelare under produktion/05. [V11c:s renderare](../04/v11/mesh/render.cjs) innehåller ändringar för just kön, den äldre ljudklockan och stående format. Återanvänd ritfunktionerna och kostymen selektivt. Utgå från en ny bildklocka på 24 bilder/s. Spara händelser relativt repliker eller ljud, så att ”vibration efter leende” följer med vid omklippning.

## Första provet i detalj

![Johan i dörren](bildmanus/rutor/17.png)

**Bilder 17–19, 01:43–01:53.** Lokal bildruta 0 motsvarar 01:43 i klipplistan. Prova följande rytm med tillfällig dialog. Tidsintervallen inkluderar sista rutan.

| Lokala bildrutor | Bild och spel | Ljud |
| --- | --- | --- |
| 000–011 | Dörren gläntar. Emma går ner från tå. Ingrid ser åt höger först. | Handtag och en pust av kökssorl. |
| 012–047 | Johan lutar in huvudet. Båda tittar på honom utan att kolla med varandra. | ”Hörrni, har ni en cigg?” |
| 048–059 | Munnen öppnas samtidigt på båda. Emma stänger sin lite tidigare. | Ett gemensamt ”Nä” med två tydliga röster. |
| 060–079 | Johan backar. Ljuset över jackärmen smalnar av i takt med dörren. Håll kameran stilla. | Sorlet dämpas och låset klickar. |
| 080–091 | Ingrid söker Emma med ögonen. Emma svarar och båda börjar le. | Bara balkongen. |
| 092–115 | Behåll leendet en hel sekund. Ingen tittar ner än. | Vänta med mobilen. |
| 116–143 | Först reagerar Ingrid. Emma följer efter när mobilen kommer upp. | Ett kort surr. ”Nu.” |
| 144–239 | Klipp till 19. Deras huvuden ramar in telefonen som dom ramade in glöden i 01. Håll texten stilla. | Fyra sekunder att läsa. Ingen läser upp sms:et. |

Gör två klippningar av exakt samma spel. I den korta går det tolv rutor från färdigt leende till surr, i den långa tjugofyra. Flytta hela det efterföljande stycket tillsammans. Välj den kortaste versionen där man hinner se deras gemensamma seger före avbrottet.

## Produktionsordning

| Pass | Bilder | Vad vi vill kunna bedöma |
| --- | --- | --- |
| 1. Provläsning | 01–24 | Klipp bildmanuset till en grov dialoginspelning med Emma, Ingrid och Johan. Behåll taltempot. Justera tiderna i klipplistan efter rösterna. Basisten är tyst. |
| 2. Första animerade prov | 17–19 | Testa båda pauserna, blickväxlingen, dörren och lästiden i mobilen. Använd samma kameravinkel genom 17 och 18. |
| 3. Två rörelseprov | 01 och 07 | Tändningen testar precision. Citationstecknen testar komisk tajmning. Om en hand ser stel ut, teckna om greppet innan fler scener byggs med det. |
| 4. Gör klart slutet | 16 och 20–24 | Låt ärmen öppna sikten, följ paketet och gör överlämningen. Kontrollera att det sista ”Hälsa” landar även om man aldrig sett *Toalettkön*. |
| 5. Gör klart dialogen | 02–06 och 08–15 | Blockera först vem som tittar på vem. Lägg på tal efter vald tagning. Ge den som lyssnar en egen reaktion på rätt ord. |
| 6. Slutpass | 01–24 | Lägg rök, glöd, droppar, ljus, sorl och textning när klippen sitter. Granska helheten i normalt tempo först. |

## Regi för rörelserna som måste sitta

- **01–03 och 21.** Ge glöden en gemensam kontaktpunkt när ändarna möts. Dra isär dem innan Emma börjar prata. Visa två cigg i paketet, låt locket höras och göm det. Samma knäpp hörs i 20. När vi klipper till 21 är ciggen redan framme och paketet stängt.
- **05–08.** På ”trygg” släpper Ingrid mobilen med blicken. Låt ”Vill du gå?” vara uppriktigt. I 07 ska ciggen ha nått mungipan innan båda händerna kommer upp. Gör en enda tydlig böjning med fingrarna. Emma tittar på händerna och svarar torrt.
- **09–12.** Ingrid blir avslöjad på ”lajkat”. Låt henne titta ner en aning för sent. I 10 når ena handen burken först, den andra väntar. I 11 stannar tummen under frågetecknet. Håll sms:et identiskt med 04.
- **13–15.** Stanna på Emma genom ”Vad skickade du?”. Spela stoltheten över att vara bra på att förklara och låt axlarna sjunka först efter ”En grej från Rummet”. Ett bloss köper henne tid före P3-klippet.
- **16–20.** Fimpa före vändningen. Visa den nya ryggposen i ett klipp. Låt ärmen torka fram rundeln. Håll basisten utanför siktlinjen tills 20. Dörren och den fasta rutan rör sig oberoende av varandra.
- **21–24.** Låt Emmas axel följa armen över Ingrids jacka. Vid ”Nej” stannar handen upp. Teckna tre lägen i närbilden, först Emmas grepp, sedan kontakt med Johans handflata och till sist hennes öppna fingrar. Rita bara en cigg. Sista gången öppnas dörren en decimeter. Klipp till svart på sista stavelsen i ”Hälsa”.

## Kontroll inför export

1. **Utan ljud.** Syns vänskapen, det gemensamma nejet och varför Emma ändrar sig? Prova att se 02, 17 och 21 efter varandra.
2. **I halvfart.** Kontrollera grepp och lager i 01, 07, 10, 16 och 23. Fäst glöd och rök vid rätt ände. Lås burken mot räcket, växten mot fönsterbrädan och Fi-dekalen mot dörren även där bildmanuset varierar.
3. **Med röster.** Justera läppsynk, särskilt stängningar på m, b och p. Håll sorlet under replikerna. Kontrollera att man hinner läsa svaret innan basisten syns. Låt sista ordet få klinga ut mot svart.
4. **I spelaren.** Hoppa direkt till en kontaktbild och gå sedan dit bakifrån. Samma bildruta ska ge samma pose, dörrvinkel, rök och sms oavsett uppspelningsordning.
5. **Format.** Föreslagen huvudversion är 1920 × 1080 med svensk textfil och ljud. Provbeskär 07, 17, 19 och 21 i 9:16 tidigt. Använd egna utsnitt för mobilversionen där båda händerna eller Johan annars hamnar utanför. Kontrollera till sist bildfrekvens, ljud, speltid och första och sista bild i exporten.

Tiderna utgår från det tysta bildmanuset. Vid 24 bilder/s blir 2 min 10 s totalt 3 120 bildrutor. Slutlängden bestäms efter provläsningen.
