# 002 · Balkongen

[**Se hela filmen · Tempo 3**](../../../002-TikTok-Tempo-v3.mp4) · [Svensk text](../../../002-TikTok-Tempo-v3.srt) · [Omslag](Omslag.jpg) · [Före och efter](Justeringar.mp4)

[Spela scener i halvfart och skapa en prompt](../../../recept/Hipstermania.html) · [Illustrerat recept och scenblad](../../../recept/Hipstermania-recept.pdf) · [Metod](../../../recept/README.md) · [Prompt för 001](../../../recept/001-prompt.txt)

**2 min 26,67 s.** De två vännerna ljuger om hur många cigg de har kvar. Sedan kommer ett sms. Tempot drivs av det de avslöjar för varandra medan de pratar. Sista frågan ger löftet i öppningen en annan betydelse.

Den här klippningen har kvar alla repliker från [Dela](../../../002-TikTok-Dela.mp4). Rösterna spelas i sin inspelade hastighet och tonhöjd. På 45 ställen har tom tid kortats med sammanlagt 399 rutor, alltså 16,625 sekunder. Samtliga 89 textblock har samma ord och ordning. [Jämför repliker och tider](Repliker.tsv) · [Se alla förkortningar](Pauser.tsv). Den separata [kortfilmen](../../../002-TikTok-Dela-kort.mp4) är rytmreferens.

## Se efter i filmen

| Tid | Regi |
| --- | --- |
| 0:00 | Från glöden till överenskommelsen. Emmas hals följer käken och möter kragen. Ingrids knut, lugg och örhängen ligger på egna lager. |
| 0:33 | Johan återberättar det i hallen med Emmas röst. |
| 0:40,25 | Nio varmvita streck. Vänta lite extra med det nionde. Samma färg, `#FFF7E7`, används för samtliga ord i replikerna. |
| 0:42,08 | Två gäster kommer precis in. Hälsningen stannar av, hon ger honom en blick och handen försvinner i fickan. |
| 0:50,63 | Två luftcitat och ett problem. Vem ska hålla ölen? Emma tar tyngden på 0:53,13. |
| 0:57,83 | [Vagn 315 på linje 11](sparvagn/I-filmen.jpg) passerar i regnet. Torkarna och ljusreflexerna följer vagnen. Två korta pling landar på bilden. |
| 1:02,04 | [Instagram i 2014-stil](Instagram-2014.mp4). Hela fotot ligger kvar i 51 rutor. Vid ”Vänta” på 1:04,17 zoomar skärmdumpen in mot armen. |
| 1:09,54 | Samma triangel, nu skarp. Det räcker för Ingrid. |
| 1:15,38 | En vidare bild från gården avslöjar vad de faktiskt gör. Duvan tittar upp på svaret. |
| 1:34,33 | ”Vad skickade du då?” Före svaret ligger 15 rutor utan text, tre på Ingrid och tolv på Emma. |
| 1:42,96 | Johan får ett P3-klipp på fyra minuter. Han pausar när räknaren visar en sekund. |
| 1:56,63 | Ett gemensamt ”Nej!”. Ett sms ändrar sedan vem den sista ciggen är till. |
| 2:22,67 | Från två till en. Handen kommer fram och båda får vara kvar i bilden efter frågan. |

## Så gjordes tagningarna

### Hallen

[H01 · Hälsningen](hallen-flow/H01-Hej.png) och [H02 · Blicken](hallen-flow/H02-Blicken.png) låser de båda nya vuxna gästernas proportioner, ansikten, kläder och paraply. [Bildprompter](hallen-flow/Bildprompter.md) · [Rörelseprompt](hallen-flow/Flow.txt).

En tagning i Google Flow med Omni 1.2 Flash använde 12 befintliga krediter. [F12 i Flow](https://flow.google.com/project/0b4ad7a0-8324-4f88-8ad4-5e8551c51ae3/edit/dcf51e65-24a2-445a-94d6-d7f28685cd87) · [Lokal originaltagning](hallen-flow/F12-Hallen.mp4). Källan är 720 × 1280, 24 bilder/s, 96 bildrutor. I filmen används bildruta 3–70 inklusive båda ändarna, räknat från noll. Den gröna bakgrunden tas bort före placeringen bakom den öppna dörren. Johan, belysningen och kameran läggs på i samma rum. Bara filmens ordinarie ljud används. Ett nytt lokalt bygge återanvänder F12.

### Elvan och mobilen

[Vagnens utsida](sparvagn/315.png) styr kaross, vindrutor, lyktor och nummer. [Inredningen](sparvagn/Inredning.png) styr den gula väggen, ledgången, de blå stolarna och metallstängerna i [bilden med basisten](sparvagn/Pa-elvan.png). [Bildprompter och arbetsgång](sparvagn/Bildprompter.md). Vi behåller elvan från dialogen. Jag valde riktningen Saltholmen efter [Västtrafiks linjekarta](https://static.moovitapp.com/v4/maps/Sweden_Gothenburg_tramFerries.pdf#page=1).

[Flödet](instagram-2014/01-Flodet.png), [menyraden](instagram-2014/02-Menyn.png) och [ordmärket](instagram-2014/03-Logotyp.png) är de tre bildreferenserna. [I filmen](instagram-2014/I-filmen.jpg) syns ordmärket i vitt på blått, inkorgen och de fem knapparna i botten. Den bruna appikonen ligger utanför den här vyn. Formen bygger på referenserna och [samtida exempel på Instagram på telefon](https://www.readyartwork.com/wp-content/uploads/2014/02/Presentation_IG_YELP.pdf#page=19). Kontonamnet ”basisten” och tidsstämpeln ”1 m” är påhittade för scenen.

Skärmdumpen består av en ram och ett separat originalfoto på 1 254 × 1 254. Hela bilden är synlig 2,125 sekunder innan zoomen börjar. Under 12 rutor går vi nära. Sedan används 16 medvetet pixliga rutor, bara på skärmens yta. Den andra närbilden läser åter från originalfotot. Ingrids tumme ligger på ett eget lager framför telefonen.

### Bild, ljud och kontroll

- `schema.py` ger alla spår en gemensam klipplista. En bildruta är 2 000 sampel per kanal vid 48 kHz. Bildnumren i regifilerna är källrutor. `tempo.json` i arbetsmappen översätter dem till den nya filmens bildrutor.
- `kanter.py` bearbetar täckningen på figurernas ytterkanter och frilägger F12. `kontur.js` ritar hals, hår och smycken i riggens koordinater. Detaljerna följer huvudet före kamerarörelsen.
- `render.cjs` använder grundriggen, Dela och den nya regin. `regi.js` styr spel och utsnitt. `hallen.js`, `vagn315.js`, `elvan.js`, `instagram.js`, `regn.js` och `lankar.js` bygger de olika scenerna.
- `mix.py` läser den tidigare mixen. Sex millisekunder rumston på var sida om varje skarv mjukar upp tysta partier. Röster, befintlig köksmusik och miljö finns kvar. Rörelserna har korta ljud för exempelvis dörren, burken och spårvagnen.
- `leverera.py` kontrollerar alla 3 520 bildrutor, 33 delar och 89 textblock. Den jämför läpprörelser, synk, grepp, läsytor, bildtider, ljudnivå och första och sista aktiva talrutan i varje block. Den färdiga MP4-filen avkodas till slutet. `kontroll.py` jämför det levererade exemplaret med arbetsfilen och skriver de två tabellerna.
- I [jämförelsen](Justeringar.mp4) syns [första Tempo](../../../002-TikTok-Tempo.mp4) till vänster och den nya klippningen till höger. Båda använder samma tidslinje och ett gemensamt ljudspår. [Tempo 2](../../../002-TikTok-Tempo-v2.mp4) har redan den nya hallen men den tidigare spårvagnen och telefonvyn.

## Bygg från den här mappen

Arbeta på en kopia om du vill behålla flera omtag. Filmskriptet ersätter utgåvan med just namnet `002-TikTok-Tempo-v3` efter godkänd kontroll. Originaltagningarna i de tidigare projektmapparna lämnas kvar. MP4- och MOV-filer ligger lokalt enligt projektets `.gitignore`. Du behöver bland annat de 16 källklippen i `produktion/05/flow-helkropp/prov/alfa-720p` och `hallen-flow/F12-Hallen.mp4` från länken till Flow ovan. För att köra bygget behöver projektets lokala media, FFmpeg och FFprobe, Node med Playwright och Chromium samt Python 3 med NumPy, OpenCV och SciPy behöver finnas tillgängliga.

```sh
./bygg.sh --prov
./bygg.sh
./bygg.sh --recept
```

Provbygget skriver ut arbetsmappens namn och gör stillbilder, omslag, SRT och mix. Det fullständiga bygget skriver en stående H.264-film i 1080 × 1920, BT.709, 24 bilder/s och AAC-stereo i 48 kHz. Svenska undertexter är inbrända. Den matchande SRT-filen finns för separat användning.

Kör `D="/sökväg/till/arbetsmappen" ./utdrag.sh` för att återskapa mobilscenen separat. För jämförelsen kan du köra `D="/sökväg/till/arbetsmappen" node jamfor.cjs` efter ett fullständigt bygge. Projektets Playwright behöver då kunna laddas av Node. Det sista kommandot för receptet bygger PDF och den lokala HTML-spelaren från färdiga filmer och promptfiler. Det använder även ReportLab, Bricolage Grotesque och Instrument Sans från `~/Library/Fonts` eller mappen `HM_FONT`. Kör `node prova-spelbok.cjs` med Chrome och Playwright för att prova alla nio scener, tidslänkar och promptfält.
