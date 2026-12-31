# 002 · Balkongen

[**Se hela filmen · Tempo 4**](../../../002-TikTok-Tempo-v4.mp4) · [Svensk text](../../../002-TikTok-Tempo-v4.srt) · [Omslag](Omslag.jpg) · [Före och efter](Justeringar-v4.mp4) · [Ingrids repliker](omtag/Ingrid-och-basisten.mp4) · [Balkongdörren](Balkongdorren.mp4)

[Spela scener i halvfart och skapa en prompt](../../../recept/Hipstermania.html) · [Illustrerat recept och scenblad](../../../recept/Hipstermania-recept.pdf) · [Metod](../../../recept/README.md) · [Prompt för 001](../../../recept/001-prompt.txt) · [Granska pauserna i 002](../../../recept/002-pauser.txt)

**2 min 26,67 s.** De två vännerna ljuger om hur många cigg de har kvar. Sedan kommer ett sms. Tempot drivs av det de avslöjar för varandra medan de pratar. Sista frågan ger löftet i öppningen en annan betydelse.

Version 4 följer klipplistan från Tempo 3. De 45 förkortningarna jämfört med [Dela](../../../002-TikTok-Dela.mp4) motsvarar 399 rutor, alltså 16,625 sekunder. Av 89 textblock har 84 samma ord. Block 31–34 och 36 följer Ingrid 1. Alla röster spelas i sin inspelade hastighet och tonhöjd. [Jämför repliker och tider](Repliker.tsv) · [Se alla förkortningar](Pauser.tsv). Den separata [kortfilmen](../../../002-TikTok-Dela-kort.mp4) är rytmreferens.

## Se efter i filmen

| Tid | Regi |
| --- | --- |
| 0:00 | Från glöden till överenskommelsen. Emmas hals följer käken och möter kragen. Ingrids knut, lugg och örhängen ligger på egna lager. |
| 0:33 | Johan återberättar det i hallen med Emmas röst. |
| 0:40,25 | Nio varmvita streck. Vänta lite extra med det nionde. Samma färg, `#FFF7E7`, används för samtliga ord i replikerna. |
| 0:42,08 | Två gäster kommer precis in. Hälsningen stannar av, hon ger honom en blick och handen försvinner i fickan. |
| 0:49,00 | ”Och sista gången gjorde han såhär…” Fingrarna böjs på 0:51,04 och 0:51,50. Ingrid släpper imitationen före ”Vad betyder ens det?” |
| 0:55,42 | ”Ja, han repar.” Vokalen börjar i tvåbilden precis före klippet till Ingrid. |
| 0:57,83 | [Vagn 315 på linje 11](sparvagn/I-filmen.jpg) passerar i regnet. Torkarna och ljusreflexerna följer vagnen. Två korta pling landar på bilden. |
| 1:02,04 | [Instagram i 2014-stil](Instagram-2014.mp4). Hela fotot ligger kvar i 51 rutor. Vid ”Vänta” på 1:04,17 zoomar skärmdumpen in mot armen. |
| 1:09,54 | Samma triangel, nu skarp. Det räcker för Ingrid. |
| 1:15,38 | En vidare bild från gården avslöjar vad de faktiskt gör. En råtta stannar och nosar på plåtlisten och försvinner bakom stupröret. |
| 1:34,33 | ”Vad skickade du då?” Före svaret ligger 15 rutor utan text, tre på Ingrid och tolv på Emma. |
| 1:42,96 | Johan får ett P3-klipp på fyra minuter. Han pausar när räknaren visar en sekund. |
| 1:56,63 | På det gemensamma ”Nej!” klipper vi till Johan. Han tappar hakan och drar igen dörren. Ett sms utan profilbild ändrar sedan vem den sista ciggen är till. |
| 2:06,50 | Emma ropar ”Johan!”. Ingrid knackar på glaset 2:07,08 och 2:07,33. Johan ser upp och kommer tillbaka till dörren. |
| 2:22,67 | Från två till en. Handen kommer fram och båda får vara kvar i bilden efter frågan. |

## Så gjordes tagningarna

### Ingrids två tagningar

[Den nya luftcitatrepliken](omtag/Ingrid.mp3) ersätter den gamla växlingen om ölen. Vi använder 0,250–5,083 s från en sammanhängande tagning. De två små pauserna finns i rösten. [Det tidigare svaret om basisten](../../ljud/ingrid-195113/repliker/12-Ingrid.wav) kommer från [Ingrid 1, 19.51.13](../../ljud/ingrid-195113/README.md). De båda tagningarna har egna munrörelser. I tabellen anger sista kolumnen vilken fil källtiden avser. I övriga rader gäller tiden i Dela.

### Hallen

[H03 · Hälsningen](hallen-flow/H03-Hej.png) och [H04 · Blicken](hallen-flow/H04-Blicken.png) visar en enkel näsvinkel per person och var uppviket på mössan ska sitta. [Korrigerad rörelse](hallen-flow/F12-Hallen-omtag.mp4) · [Bildprompter](hallen-flow/Bildprompter.md) · [Rörelseprompt](hallen-flow/Flow.txt).

En tagning i Google Flow med Omni 1.2 Flash använde 12 befintliga krediter. [F12 i Flow](https://flow.google.com/project/0b4ad7a0-8324-4f88-8ad4-5e8551c51ae3/edit/dcf51e65-24a2-445a-94d6-d7f28685cd87) · [Lokal originaltagning](hallen-flow/F12-Hallen.mp4). Källan är 720 × 1280, 24 bilder/s, 96 bildrutor. I filmen används bildruta 3–70 inklusive båda ändarna, räknat från noll. Den gröna bakgrunden tas bort före placeringen bakom den öppna dörren. Johan, belysningen och kameran läggs på i samma rum. Bara filmens ordinarie ljud används. Vi behåller rörelsen från F12. `hallspar.py` och `hallrigg.cjs` följer huvudena, rundar kinderna och placerar mössan från H03. `hallprov.cjs` ger ett fristående prov på grönt.

### Elvan och mobilen

[Vagnens utsida](sparvagn/315.png) styr kaross, vindrutor, lyktor och nummer. [Inredningen](sparvagn/Inredning.png) styr den gula väggen, ledgången, de blå stolarna och metallstängerna i [bilden med basisten](sparvagn/Pa-elvan.png). [Bildprompter och arbetsgång](sparvagn/Bildprompter.md). Vi behåller elvan från dialogen. Jag valde riktningen Saltholmen efter [Västtrafiks linjekarta](https://static.moovitapp.com/v4/maps/Sweden_Gothenburg_tramFerries.pdf#page=1).

[Flödet](instagram-2014/01-Flodet.png), [menyraden](instagram-2014/02-Menyn.png) och [ordmärket](instagram-2014/03-Logotyp.png) är de tre bildreferenserna. [I filmen](instagram-2014/I-filmen.jpg) syns ordmärket i vitt på blått, inkorgen och de fem knapparna i botten. Den bruna appikonen ligger utanför den här vyn. Formen bygger på referenserna och [samtida exempel på Instagram på telefon](https://www.readyartwork.com/wp-content/uploads/2014/02/Presentation_IG_YELP.pdf#page=19). Kontonamnet ”basisten” och tidsstämpeln ”1 m” är påhittade för scenen.

Skärmdumpen består av en ram och ett separat originalfoto på 1 254 × 1 254. Hela bilden är synlig 2,125 sekunder innan zoomen börjar. Under 12 rutor går vi nära. Sedan används 16 medvetet pixliga rutor, bara på skärmens yta. Den andra närbilden läser åter från originalfotot. Ingrids tumme ligger på ett eget lager framför telefonen.

### Bild, ljud och kontroll

- `schema.py` ger alla spår en gemensam klipplista. En bildruta är 2 000 sampel per kanal vid 48 kHz. Bildnumren i regifilerna är källrutor. `tempo.json` i arbetsmappen översätter dem till den nya filmens bildrutor.
- `kanter.py` bearbetar täckningen på figurernas ytterkanter och frilägger F12. `leder.js` fördelar rörelsen genom ett sammanhängande lager vid axel, armbåge och hals. `kontur.js` ritar hår och smycken i riggens koordinater. Detaljerna följer huvudet före kamerarörelsen.
- `render.cjs` använder grundriggen, Dela och den nya regin. `regi.js` styr spel och utsnitt. `omtag.js` håller ihop fingrar och mun med de två tagningarna. `balkong.js` låser handen mot skjutdörren och synkar reaktionen med knackningarna. `hallen.js`, `vagn315.js`, `elvan.js`, `instagram.js`, `regn.js` och `lankar.js` bygger de olika scenerna.
- `mix.py` läser den tidigare mixen. Sex millisekunder rumston på var sida om varje skarv mjukar upp tysta partier. Den gemensamma repliken ”Nej!” höjs 2,6 dB och dörrslaget kommer fem rutor senare. Regnet och hjulen tonas ned under den sista stavelsen i ”elvan”.
- `leverera.py` kontrollerar alla 3 520 bildrutor, 33 delar och 89 textblock. Den jämför läpprörelser, synk, grepp, läsytor, bildtider, ljudnivå och första och sista aktiva talrutan i varje block. Den färdiga MP4-filen avkodas till slutet. `kontroll.py` jämför det levererade exemplaret med arbetsfilen och skriver de två tabellerna.
- [Jämför Tempo 3 och 4](Justeringar-v4.mp4). Vänster sida visar [Tempo 3](../../../002-TikTok-Tempo-v3.mp4). Höger sida står för den nya bilden och ljudet. Ingrids två omtag har ett [eget utdrag](omtag/Ingrid-och-basisten.mp4). [Tidigare jämförelse](Justeringar.mp4) · [Tempo 1](../../../002-TikTok-Tempo.mp4) · [Tempo 2](../../../002-TikTok-Tempo-v2.mp4).

## Bygg från den här mappen

Arbeta på en kopia om du vill behålla flera omtag. Filmskriptet ersätter utgåvan med just namnet `002-TikTok-Tempo-v4` efter godkänd kontroll. Originaltagningarna i de tidigare projektmapparna lämnas kvar. MP4- och MOV-filer ligger lokalt enligt projektets `.gitignore`. Du behöver bland annat de 16 källklippen i `produktion/05/flow-helkropp/prov/alfa-720p` och `hallen-flow/F12-Hallen.mp4` från länken till Flow ovan. För att köra bygget behövs även projektets ljudfiler, FFmpeg, FFprobe, Node med Playwright och Chromium samt Python 3 med NumPy, OpenCV och SciPy.

```sh
./bygg.sh --prov
./bygg.sh
./bygg.sh --recept
```

Provbygget skriver ut arbetsmappens namn och gör stillbilder, omslag, SRT och mix. Det fullständiga bygget skriver en stående H.264-film i 1080 × 1920, BT.709, 24 bilder/s och AAC-stereo i 48 kHz. Svenska undertexter är inbrända. Den matchande SRT-filen finns för separat användning.

Kör `./utdrag.sh` för att återskapa exemplen med Ingrid, Instagram och balkongdörren ur den godkända exporten. För jämförelsen kan du köra `D="/sökväg/till/arbetsmappen" node jamfor.cjs` efter ett fullständigt bygge. Projektets Playwright behöver då kunna laddas av Node. Det sista kommandot för receptet bygger PDF och den lokala HTML-spelaren från färdiga filmer och promptfiler. Det använder även ReportLab, Bricolage Grotesque och Instrument Sans från `~/Library/Fonts` eller mappen `HM_FONT`. Kör `node prova-spelbok.cjs` med Chrome och Playwright för att prova alla tio scener, tidslänkar och promptfält.
