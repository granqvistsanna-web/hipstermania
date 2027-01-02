# Hipstermania 003 – Lista

[Med text](../003-Lista.mp4)  
[Utan text](../003-Lista-utan-text.mp4)  
[Undertexter](../003-Lista.srt)  
[Bildjämförelse](../003-Lista-Fore-efter.jpg)

Tidskoderna på kartan anger minuter, sekunder och bildrutor vid 24 bilder per sekund. [Tempo](../../README.md) ligger kvar som förlaga. I versionen utan text syns den prickiga bakgrunden utan sms, precis som i Tempo.

## Visuell egenkontroll

| Område | Bildprov och åtgärd |
| --- | --- |
| Placering | Vid 00:04:12 täcker statistens krage affischen. Vid 00:13:02 går Emmas handled och mobilens nedre hörn bakom den stickade mudden. Fingrarna ligger kvar framför skalet. Ingrids ansiktskoordinater är oförändrade. |
| Kontinuitet | Vid 00:13:12 följer pupillerna läsriktningen när Emma blinkar. Vid 00:47:23 går Ingrids ögonvitor ända upp till ögonlocken. Kanten mot hennes mörka mobil är mjukare. Kontaktskuggorna under händerna tonar ut över bordet. |
| Helhet | Bildprov från gata, tvåbild, närbild, pekning, öppen hand, handslag och sms. Glasen tar upp färgen från pendlarna. Ansikten och händer undantas från rummets slutkorn. Emmas halsskugga följer projektets automatiska spårning. |
| Text | Samma Helvetica Neue Bold, varmvit text och mörka platta som i 002. Plattan ligger högre i utsnitt med mindre luft över huvudet. Höjden är låst per replik. Långa rader kan brytas om i den inbrända versionen. SRT-filen är oförändrad. |

## Kontroller av exporten

[Klipp 1–30](Klipp-01-30.jpg) och [klipp 31–57](Klipp-31-57.jpg) visar bildprov från halvfartsuppspelningen. Den sista svarta bilden hör till filmen. Visuell granskning av utvalda bildrutor, skarvar och rörelseserier kombinerades med maskinell jämförelse av samtliga 3 242 rutor.

[Bildrutor.csv](Bildrutor.csv) räknar från bildruta 0 och klipp 1. Rörelse är den genomsnittliga absoluta skillnaden i ljusvärde från föregående ruta. Alla större utslag i jämförelsen med Tempo inföll vid befintliga klippgränser. Alla 60 texter följer SRT. Ruta 3229 är sista rutan med ”Äntligen.” Sedan syns Emma utan text i fyra rutor och svart i åtta.

[Verifiering.json](Verifiering.json) innehåller SHA-256 för källor, exporter, klipp och ljud samt uppspelning i 1080 × 1920 vid normal hastighet och halvfart. Uppspelningsprovet avser de textade klippen i Chromium. Båda helfilmerna avkodades separat och jämfördes med de sammanfogade bildspåren. Bild- och ljudtiderna följer Tempo. Ljudet är kopierat utan omkodning.

## Bygg om från projektmappen

Kör från Final-Polish med samma lokala Python-, Node- och Chrome-miljö som för Tempo och 002. Bygget skriver om filerna i Final-Polish. Behåll kopplingen till källorna i Tempo och review-v10.

```sh
work=$(mktemp -d)
python3 -B Kod/final.py "$work" > "$work/render.log"
python3 -B Kod/karta.py
python3 -B Kod/kontroll.py "$work"
node Kod/spela.cjs "$work" 1 t > "$work/normal.log"
node Kod/spela.cjs "$work" 0.5 t > "$work/half-0.log"
python3 -B Kod/bevis.py "$work"
```
