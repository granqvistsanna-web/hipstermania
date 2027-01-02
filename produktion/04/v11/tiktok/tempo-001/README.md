# Hipstermania 001 · Toalettkön

[**Helfilm med Emmas halsskugga**](../../../../ljus/001-Toalettkon-v16.mp4) · [Alla ljusversioner](../../../../ljus/README.md) · [Ljus och papperskorn i 001–003 · bildprov och kontroll före export](../../../../recept/Ljus.md)

## Tempo 21 · Samma hakskugga på Emma som på Ingrid

[Hela filmen](../../../../001-TikTok-Tempo-v21-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v21-polerad.srt) · [Med halsskugga i resten av filmen](../../../../ljus/001-Toalettkon-v21.mp4) · [Receptet](../../../../recept/Ljus.md#samma-skugga-i-en-tvåbild)

Som Tempo 20, samma längd och samma ljud. Bara gatubilden utanför Pustervik är ombyggd, 3:21,2 till 3:25,4.

* Ingrid har ett skarpt, platt skuggband under hakan. Emma hade en svag toning, och bredvid varandra såg de ut att stå i olika ljus. Nu har Emma samma band. Det går över hela halsen, följer käklinjen och har nästan Ingrids ton.
* Käklinjen mäts i varje ruta, så bandet följer med när Emma vrider huvudet mot kameran vid 3:23,3.
* Bandet ligger i den här filen. Ljussteget lägger ingen andra skugga ovanpå, eftersom det hoppar över hud som redan har en målad skugga.

[Tempo-v21/bygg.py](Tempo-v21/bygg.py) ritar om gatubildens tre stycken och skarvar in dem i Tempo 20. Körs som Tempo 20, med `Tempo-v21/bygg.py --publish`.

## Tempo 20 · Liv i tvåbilden och en putsad gatubild

[Hela filmen](../../../../001-TikTok-Tempo-v20-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v20-polerad.srt) · [Med Emmas halsskugga](../../../../ljus/001-Toalettkon-v20.mp4)

Som Tempo 19, samma längd och samma ljud. Två bilder är ombyggda.

* 2:32 till 2:34,6. Tvåbilden vid dörren stod stilla i 54 rutor. Nu börjar kameran 3,5 procent närmare och glider ut till bildens eget utsnitt, så att nästa ruta tar vid utan hopp. Emma ser först på kortet i låset, flyttar blicken till Ingrid med en blinkning och blinkar en gång till före ”Nu.”.
* 3:21,2. Utanför Pustervik byttes bakgrunden efter en halv sekund, från närbilden med den öppna dörren till helbilden av gatan. Nu backar kameran ut ur närbilden på en och en halv sekund, och dörrens varma ljus tonar bort under tiden. Emma och Ingrid står kvar i samma storlek.
* 3:21,2 till 3:25,4. Ingrids ansikte sitter åtta pixlar högre i tagningen, ungefär 21 i bilden.
* Skuggan under Emmas haka ligger inte i den här filen. Den läggs på av [ljussteget](../../../../ljus/README.md), som annars skulle lägga den dubbelt. Versionen med halsskugga är gjord av Tempo 20 med samma steg och har skuggan genom hela gatubilden.

[Tempo-v20/bygg.py](Tempo-v20/bygg.py) ritar om fyra stycken mellan nyckelbilder och skarvar in dem i Tempo 19. Ljudet kopieras. Körs med `TEMPO18` satt till en kopia av Tempo 18:s färdiga arbetsmapp och `Tempo-v20/bygg.py --publish`.

## Tempo 19 · Starkare ljud för mobilen

[Hela filmen](../../../../001-TikTok-Tempo-v19-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v19-polerad.srt)

Samma bild, text och klipp som Tempo 18. Bara ljudstyrkan är ändrad.

* Tempo 18 mätte -16,0 LUFS, ungefär två decibel under det som brukar rekommenderas för TikTok (-14). Hela mixen är höjd 2,0 decibel och mäter nu -14,2 LUFS.
* Topparna låg redan på -1,3 decibel, så en begränsare håller dem kvar där (sann topp -1,2). Den rör 0,04 procent av ljudet, de högsta topparna i rösterna. 97 procent av ljudet är höjt lika mycket, och balansen mellan röster, sorl och basgång är densamma.

[Tempo-v19/bygg.py](Tempo-v19/bygg.py) mäter styrkan, höjer och begränsar med ffmpeg och kopierar bilden orörd. Körs med `TEMPO19` satt till en tom arbetsmapp och `Tempo-v19/bygg.py --publish`.

## Tempo 18 · Emmas egna röst vid dörren och på Sejdeln

[Hela filmen](../../../../001-TikTok-Tempo-v18-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v18-polerad.srt)

Som Tempo 17, samma längd. Den tillfälliga datorrösten är borta: hela filmen har nu Emma 1 och Ingrid 1.

* 2:32. ”Ingrid. Vi måste in där. Nu.” är tagningen Emma 1 från 1 januari 16:53. Den ersätter både det gamla ”Ingrid.” och datorröstens ”Vi måste in nu.”. ”Ingrid” sägs över kortet i låset, 0,4 sekunder före klippet till tvåbilden, så att resten får plats före Ingrids ”Okej.”. Pausen efter ”Ingrid” är kortad från 0,7 till 0,4 sekunder, pausen före ”Nu” är som inspelad. Emmas mun följer den nya rösten och texten kommer i tre delar.
* 3:26. ”Alltså, det är ändå lite mysigt här.” är tagningen Emma 1 från 16:54, oklippt. Den börjar 0,3 sekunder tidigare än den gamla repliken och slutar 0,6 sekunder före Ingrids ”Mm.”. Munnen och texten följer med.

Rösterna ligger inom en decibel från Emmas repliker intill. Allt annat ljud och alla andra bilder är som i Tempo 17. Texten har 113 block, ett mer än förut.

[Tempo-v18/bygg.py](Tempo-v18/bygg.py) bygger Tempo 17:s grund, byter de två replikerna och gör sedan Tempo 16:s klipp. Tagningarna ligger i [Tempo-v18/roster](Tempo-v18/roster). Körs med `TEMPO18` satt till en arbetsmapp förberedd som för Tempo 14 och `Tempo-v18/bygg.py --publish`.

## Tempo 17 · Luft mellan replikerna och basgång på basisten

[Hela filmen](../../../../001-TikTok-Tempo-v17-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v17-polerad.srt)

Som Tempo 16, samma längd. **”Vi måste in nu.” har fortfarande tillfällig datorröst, vid 2:33,29.**

* 1:35. Emmas ”Ja men, hur lång tid tar det att dra en lina?” börjar 0,6 sekunder tidigare. ”Ja men” ligger över dörrhandtaget, resten sägs i hennes egen bild och slutar 0,2 sekunder före Ingrids knackning och 0,9 före ”Hallå?!”. I Tempo 16 gick repliken in över knackningarna.
* 1:32. Ingrids ”Det är faktiskt kö här ute.” kommer 0,15 sekunder tidigare, så att pausen före ”Tror du dom knarkar eller nånting?” blir längre.
* 1:40,4 till 1:41,7. Basisten får en basgång: fem knäppta toner, E G A H D, på slagen i barens dunk genom väggen. Den börjar med bilden och klipps av med den. Gången är räknad fram i [Tempo-v17/bygg.py](Tempo-v17/bygg.py), inte inspelad, och ligger åtta decibel under Emmas röst.

[Tempo-v17/bygg.py](Tempo-v17/bygg.py) bygger om Tempo 15 med tiderna i [Tempo-v17/repliker.json](Tempo-v17/repliker.json), lägger basgången i ljudet och gör sedan Tempo 16:s klipp på resultatet. Körs med `TEMPO17` satt till en arbetsmapp förberedd som för Tempo 14 och `Tempo-v17/bygg.py --publish`.

## Tempo 16 – Snabbare burkar och skål

[Ljusversion med halsskugga](../../../../ljus/001-Toalettkon-v16.mp4) och [svensk text](../../../../ljus/001-Toalettkon-v16.srt) skapas automatiskt vid publicering. [Samma bildval](../../../../ljus/tempo16.py) styr klippet och Emmas skugga.

[Hela filmen](../../../../001-TikTok-Tempo-v16-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v16-polerad.srt)

Som Tempo 15, men överlämningen, burkarna och skålen tar 2,5 sekunder i stället för 4,3. Filmen är 1,75 sekunder kortare, 3:31,5, och allt efter 0:16 ligger 1,75 sekunder tidigare. **”Vi måste in nu.” har fortfarande tillfällig datorröst, nu vid 2:33,29.**

* 0:13,6. Stillheten före överlämningen är borta. Ingrid tar burken direkt efter ”Just det.”
* 0:14,4 till 0:15,3. Burkbilderna är 9 och 11 rutor i stället för 13 och 15. Knäppen ligger kvar på rutan där fliken lyfter.
* 0:15,3 till 0:16,2. Vägen in i skålen går i dubbel fart, och klippet till Emma kommer sex rutor tidigare.

Ingen scen ritas om. [Tempo-v16/bygg.py](Tempo-v16/bygg.py) väljer 61 av 103 rutor mellan nyckelbilderna 327 och 430 i Tempo 15 och kodar om dem, resten kopieras. Ljudet klipps i fyra tysta partier, alltid hela fjärdedels sekunder, med lika många rutor borta före varje knäpp och klingande som i bilden. Körs med `TEMPO16` satt till arbetsmappen från Tempo 15 och `Tempo-v16/bygg.py --publish`.

## Tempo 15 · Nya repliker

[Hela filmen](../../../../001-TikTok-Tempo-v15-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v15-polerad.srt)

Samma bild och längd som Tempo 14. Sex repliker har nya tagningar ur ElevenLabs (Ingrid 1 och Emma 1, 1 januari 2027). **”Vi måste in nu.” vid 2:35,04 har fortfarande tillfällig datorröst.** Någon ny tagning av den finns inte.

| Tid | Roll | Replik | Tagning |
|---|---|---|---|
| 1:32 | Ingrid | Hallå? Det är faktiskt kö här ute. (förut ”Det är kö.”) | Ingrid 1, 15:33:31 |
| 1:35 | Ingrid | Tror du dom knarkar eller nånting? (förut ”… där inne eller nånting?”) | Ingrid 1, 15:33:34 |
| 1:37 | Emma | Ja men, hur lång tid tar det att dra en lina? (förut ”Alltså, …”) | Emma 1, 15:33:55 |
| 1:49 | Emma | Ingrid. Tänk om hen har kollapsat? | Emma 1, 15:35:08 |
| 2:18 | Ingrid | Genialt. Emma, håll min öl. Och lyssna efter andetag. | Ingrid 1, 15:37:03 |
| 2:31 | Emma | Jag hör ingenting. Det är helt tyst. | Emma 1, 30 december 00:03:13, tagningen före den som låg i Tempo 14 |

Rösterna spelas i inspelad hastighet, och varje replik ligger inom sin egen bild. Den gamla repliken dras ur mixen med röstlagret och den nya läggs in på samma styrka. Allt annat ljud är orört. Munnarna följer den nya röstens styrka ruta för ruta, och textremsorna har ny lydelse och nya tider. Av de tre tagningarna av 1:49 är 15:35:08 den som ryms i bilden utan att pauserna kortas. 15:36:01 är längre, och 15:35:38 står som ”henne” i ElevenLabs egen utskrift.

[Tempo-v15/bygg.py](Tempo-v15/bygg.py) läser [repliker.json](Tempo-v15/repliker.json), ritar om tio stycken mellan nyckelbilder, 455 rutor, och kopierar resten ur Tempo 14. Tagningarna ligger i [Tempo-v15/roster](Tempo-v15/roster). Körs som Tempo 14, med `Tempo-v15/bygg.py --publish`.

## Tempo 14 · Finklippets närhet

[Hela filmen](../../../../001-TikTok-Tempo-v14-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v14-polerad.srt)

Samma längd, ljud och text som Tempo 13. **”Vi måste in nu.” vid 2:35,04 har fortfarande tillfällig datorröst.**

* 0:13 till 0:15 och 3:06 till 3:09. Överlämningarna står som i [finklippet](../001-Finklipp/README.md): Emma ur sin egen tagning och Ingrid ur skåltagningen T45, flyttade mot varandra. Ingrid tar burken med vänster hand.
* 0:16 till 0:18. Skålen. Tagningens två halvor skiljs i det gröna mellanrummet och flyttas ihop till samma ögonavstånd som vid överlämningen. Burkarna möts utan utsträckta armar. Tagningens tecknade gnistor ovanför Ingrids lock är borttagna.
* 1:56 till 2:02. En enda bakgrundsbild genom hela åkningen. Skylten sitter kvar ovanför texten, kameran följer Emma och Ingrid i sidled, och killen lutar sig in i tagningens egen takt.
* Ingen tagning spelas långsammare än den spelades in. Tre var utdragna i bild: väskan vid 0:10, Emmas gest vid 1:22 och 1:26 och fyra rutor vid 0:02. De spelas nu i takt och vilar sedan i slutposen. Samma poser på samma klipp som förut. En fjärde, läppbalsamet vid 2:09, ligger under bildkortet med mandlarna och syns inte.

Inte hämtat ur finklippet, eftersom senare godkända ändringar ligger på samma bilder: Ingrid ensam i bild vid 1:23, det tätare utsnittet vid knackningen 1:35 (Tempo 10 till 12 rättade armbågen och kroppen där), ansatsen vid 2:36 (Tempo 10 har vaktens rygg i förgrunden) och blänket i skålen (effektlagret togs bort i Tempo 10).

[Tempo-v14/bygg.py](Tempo-v14/bygg.py) ritar om nio stycken mellan nyckelbilder, 515 rutor, och kopierar resten ur Tempo 13. Nivån mäts per stycke mot Tempo 13. Innan något ritas om jämförs scenen med Tempo 13 ruta för ruta. Stycket med bildkortet vid 2:09 kan scenen inte återge, så det lämnas orört. Regin ligger i [Tempo-v14/regi14.py](Tempo-v14/regi14.py) och bakom `revision14` i [Regi/tempoFlow.py](Regi/tempoFlow.py). Den läser finklippets `overlamna.py`, `burkar.py` och `nara.py` direkt ur `001-Finklipp/Montage`. `bygg.py --takt` mäter takten i varje tagning på nytt och skriver [utan-slowmotion.json](Tempo-v14/utan-slowmotion.json) och [omtag.json](Tempo-v14/omtag.json). Körs som Tempo 13, med `Tempo-v14/bygg.py --publish`.

## Tempo 13 · Tredje granskningsrundan

[Hela filmen](../../../../001-TikTok-Tempo-v13-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v13-polerad.srt)

Samma längd, ljud och text som Tempo 12. **”Vi måste in nu.” vid 2:35,04 har fortfarande tillfällig datorröst.**

* 1:42. Basisten står inte längre still. Långsam åkning mot ansiktet, en blinkning mitt i bilden och fem pappershjärtan som stiger runt honom. De stannar under textrutan.
* 3:10 till 3:21. Emmas hår i närbilderna har samma korn som i resten av filmen. Närbilderna är utklippta ur tvåbilden T39 och förstorade tre gånger, så håret hade tecknade slingor, ett rött märke och trappstegskant. Slingorna jämnas ut, kornet hämtas ur en vanlig närbild (scenruta 1060) och konturen rundas som vid 2:32.

**Finklippet är en egen gren.** [001-Finklipp](../001-Finklipp/README.md) från 31 december bygger på Tempo 1 och har regi som aldrig kom in i Tempo 2 till 13: närmare skål vid 0:14 till 0:18, Ingrid ensam i bild vid 1:23, tätare bilder vid 2:36 och 3:05. Tempo 2 till 13 bygger också på Tempo 1, men vid sidan av.

[Tempo-v13/bygg.py](Tempo-v13/bygg.py) ritar om fyra tagningar från klipp till klipp och kopierar resten ur Tempo 12. Regin ligger i [Tempo-v13/regi13.py](Tempo-v13/regi13.py). Körs som Tempo 12, med `Tempo-v13/bygg.py --publish`.

## Tempo 12 · Andra granskningsrundan

[Hela filmen](../../../../001-TikTok-Tempo-v12-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v12-polerad.srt)

Samma längd, ljud och text som Tempo 11. **”Vi måste in nu.” vid 2:35,04 har fortfarande tillfällig datorröst.**

* 1:32. Ingrids bål står still när hon knackar. Förut lutade bålen under ett huvud som låg kvar, så kragen skars av mot halsen. Dörrkanten följer knogarna.
* 1:36,5 och 1:37,3. Långsam åkning in över dörrhandtaget och över Emma, i samma takt som åkningen efter.
* 2:02. Killens hår och jacka har lugnare korn. Emma blir sur när hon hör honom: inre brynen ner, smalare ögon, mungiporna ner.
* 2:24 till 2:29 och 2:46. Samma lugna korn på killen i hans närbilder.
* 2:29. Killen viftar inte med fingret. Han står med händerna nere (T30 ruta 0), tittar ner, får brynen upp på mitten och rodnar lätt. Ansiktet sitter rätt på huvudet. Att gömma ansiktet i handen kräver en ny tagning.
* 2:32. Emmas hårkontur är jämn. Närbilden förstorar tagningen 2,2 gånger och kantljuset följde maskens trappsteg.
* 2:42. Bakgrunden hoppar inte längre bakom vaktens rygg. Tagningen var kodad i tre stycken med ny nyckelbild var 48:e ruta, och pappret bytte korn i varje. Nya stycken får en enda nyckelbild.

Kvar: samma kornbyte finns vid 26 äldre nyckelbilder i stillastående bilder, bland annat 0:09,5, 0:59,6, 2:36 och 3:29. De kräver att tagningarna ritas om i ett stycke.

[Tempo-v12/bygg.py](Tempo-v12/bygg.py) ritar om nio tagningar från klipp till klipp, kodar om två mellanstycken oförändrade och kopierar resten ur Tempo 11. Regin ligger i [Tempo-v12/regi12.py](Tempo-v12/regi12.py) och bakom `revision12` i `Regi/tempoFlow.py` och `Regi/exportTempo.py`. Körs som Tempo 11, med `Tempo-v12/bygg.py --publish`.

## Tempo 11 · Slutputs

[Hela filmen](../../../../001-TikTok-Tempo-v11-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v11-polerad.srt)

Samma längd, ljud och text som Tempo 10. **”Vi måste in nu.” vid 2:35,04 har fortfarande tillfällig datorröst.** Tider på klockan i Tempo 10:

* 0:13,6. Ingrid tar burken utan att armen hoppar. T09 börjar 14 rutor tidigare och klippet går på greppet. Tagningen har ett glapp efter greppet, så en hel överlämning i bild kräver en ny tagning.
* 1:07,8. Ingrids hår och hud behåller samma släta yta när närbilden byter från T14 till T15.
* 1:48,5. Andra knackningen har inga ritade streck, som den första.
* 2:15,3. ICA-kortet är ett enda kort hela vägen. Det tecknade kortet följer handen från första rutan och Flow-kortet under är borttaget.
* 1:49,6, 2:47,8 och 2:59,2. Emmas uppspärrade ögon från v9-ogon är tillbaka. Tempo 10 byggdes på v9 utan dem.
* 0:35,5, 1:07,8, 1:26,7, 1:57,7 och 2:15,3. Ljusnivån ligger kvar när omritade rutor tar vid mitt i en tagning. Förut steg den två steg.

[Tempo-v11/bygg.py](Tempo-v11/bygg.py) ritar om fyra sekvenser, jämnar nivån i tre, hämtar tre ur v9-ogon och kopierar resten ur Tempo 10 utan omkodning. Bygget kontrollerar själv rutor, text, ljudpaket, skarvar och sista rutan. Körs som Tempo 10, med `Tempo-v11/bygg.py --publish`.

## Tempo 10 · Granskningsversion

[Hela filmen](../../../../001-TikTok-Tempo-v10-polerad.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v10-polerad.srt) · [Prompt för slutputs](Tempo-v10/Slutputs-001.txt)

3 min 33,29 s. 5 119 bildrutor vid 24 b/s. 112 textblock. Emmas ”Ingrid.” är hämtat från hennes tidigare tagning. **”Vi måste in nu.” vid 2:35,04 har tillfällig svensk datorröst (Alva)**. Byt den mot en inspelning av Emma inför publicering. Scenen lägger till 54 rutor efter kortet. Vaktens rygg syns nu vid 2:41 och mannen i fönstret vid 3:29.

V10 utgår från den visade v9-filmen. Behåll receptets äldre exempel på räknaren som historik. Nya tagningen visar ansiktena genom hela repliken. [Basisten på scen](Tempo-v10/Basisten.png) utgår från [fotot i 002](../../../../05/helfilm-flow/tempo/sparvagn/Pa-elvan.png).

Kör i den här mappen med samma lokala källor som i v5 och v9. Bygget behöver de polerade filmerna v3 och v9, bildlagren, Ljud-Tempo.zip och de lokala 720p-tagningarna. Utan `--publish` skrivs bara joined.mp4 och joined.srt i arbetsmappen. Kontrollera filerna före leverans.

```sh
export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
python3 -B Tempo-v10/bygg.py
```

## Tempo 9 · Sejdeln

[Hela filmen](../../../../001-TikTok-Tempo-v9-polerad.mp4) · [Se slutscenen](../flow-001/Sejdeln/001-Sejdeln-v9.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v9-polerad.srt) · [Stillbilden](../flow-001/Sejdeln/Sejdeln-v9.png)

Båda figurerna är lite större, med högre placerade ansikten och fin pappersstruktur. Värmeljuset står fritt framför ärmarna. Bara ansiktena animeras.

## Tempo 6 · Sejdeln

[Hela filmen](../../../../001-TikTok-Tempo-v6-polerad.mp4) · [Se slutscenen](../flow-001/Sejdeln/001-Sejdeln-v6.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v6-polerad.srt) · [Så byggs slutet](../flow-001/Sejdeln/README.md)

På Sejdeln vilar Emma huvudet i handen. Bara ansiktena animeras. Hela ljudet, alla texttider och allt före klippet till puben är kvar från v5.

## Tempo 5 · Polerad

[Hela filmen](../../../../001-TikTok-Tempo-v5-polerad.mp4) · [De fem ändringarna · 17 s](001-Andringar-v5.mp4) · [Svensk text](../../../../001-TikTok-Tempo-v5-polerad.srt) · [Tidigare version](../../../../001-TikTok-Tempo-v4-polerad.mp4)

* 0:04. Emmas bågar följer huvudet och stannar med det. Blicken kan fortfarande röra sig.
* 0:13. Ingrid tittar ner på tröjan utan prislapp.
* 1:08. Ingrids tunga är kortare och smalare. Ansiktets ljus följer spetsen även utanför hakan.
* 1:17 och 1:27. Vi stannar hos Ingrid och Emma genom båda replikerna. Fantasibilderna är borttagna.

[Ljus-v3/v5.py](Ljus-v3/v5.py) bygger från de polerade versionerna av v3 och v4. Ljudet och texttiderna kommer från v4. Övriga bildsekvenser kopieras utan omkodning. Kör från den här mappen med samma lokala bildlager, Playwright och verktyg som för [v3](Ljus-v3/README.md).

```sh
export NODE_PATH="$(cat ../../../../../renders/en-blick/node-path)/node_modules"
python3 -B Ljus-v3/v5.py --publish
```

Utan `--publish` stannar filmen i den utskrivna arbetsmappen som `joined.mp4`. Befintliga leveranser skrivs aldrig över.

## Tempo 1

[Hela filmen](../../../../001-TikTok-Tempo.mp4) · [Svensk text](../../../../001-TikTok-Tempo.srt) · [Skålen](Skal.mp4) · [Från kassen till låset](Rekvisita.mp4) · [Sejdeln](Sejdeln.mp4)

3 min 31,042 s · 5 065 rutor · 24 b/s · 1080 × 1920 · H.264 · AAC-stereo 44,1 kHz

## Regi

De första två sekunderna på Pustervik är låsta. Skålen vid 0:17 har ett nytt ansiktsuttryck och en kort reflex vid klirret. Emmas hår har en egen mask som håller texturen borta från kragen. Efter bilden på låset vid 1:30 får Emma en sammanhängande gest. Vid 2:29 tittar killen bort innan Ingrid vinklar upp kortet. Vaktens insteg och blick kommer från T37 och T38. Vid 3:21 följer Ingrids ansikte stegen på gatan. Från 3:25 används [tagning A på Sejdeln](../flow-001/Sejdeln/Sejdeln-A.mp4) med stilla huvud på Ingrid.

[De tre nya kortposerna](../flow-001/Kortprov/Blick-ned.jpg) är separata granskningsbilder. [Greenscreen och instruktioner](../flow-001/Kortprov/README.md) finns inför ett eventuellt omtag. Denna version använder befintliga rörelser, spårade grepp och kodritad rekvisita. Flow-materialet har hämtats i 720p från 360p-tagningar. Undertexterna är varmvita. [Ansikten](../../../../../characters/ANSIKTEN.md) · [Flow-källor](../flow-001/Klipp-001/Flow-720p/Flow-720p.csv)

## Kontroller

[Repliker](Kontroll/Kontroll.csv) visar korrelationer mot originalet och mot mixen för alla 110 block, inklusive de första och sista 125 millisekunderna mot mixen. [Klipplistan](Kontroll/Klipp.csv) visar de 48 borttagna intervallen i långa 001. [Kontaktpunkter i halvfart](Kontroll/Kontakter-50.mp4) är ett separat tyst granskningsurval. Siffrorna på punktbilderna är bildrutor i 001.mp4, räknat från noll.

[Förra versionen](Tidigare/001-Fore-tempo2.mp4) · [Förra texten](Tidigare/001-Fore-tempo2.srt) · [Regi och omrendering](Regi/README.md) · [Prompt till nästa session](NY-SESSION.md)
