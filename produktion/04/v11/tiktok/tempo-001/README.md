# Hipstermania 001 · Toalettkön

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
