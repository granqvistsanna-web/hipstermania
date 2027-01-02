# Hipstermania 003 – Lista

[Med text](../003-Lista.mp4)  
[Utan text](../003-Lista-utan-text.mp4)  
[Undertexter](../003-Lista.srt)  
[Bildjämförelse](../003-Lista-Fore-efter.jpg)

Tidskoderna på kartan anger minuter, sekunder och bildrutor vid 24 bilder per sekund. [Tempo](../../README.md) ligger kvar som förlaga. I versionen utan text syns den prickiga bakgrunden utan sms, precis som i Tempo.

## Visuell egenkontroll

| Område | Bildprov och åtgärd |
| --- | --- |
| Placering | Vid 00:04:12 täcker statistens krage affischen. Vid 00:13:02 går Emmas handled och mobilens nedre hörn bakom den stickade mudden. Fingrarna ligger kvar framför skalet. Ingrids ansiktsdrag har kvar sina fästpunkter på huvudet. I gesten följer riggen huvudets vinkel med hjälp av örsnibben och hårknuten. |
| Kontinuitet | Vid 00:13:12 följer pupillerna läsriktningen när Emma blinkar. Vid 00:09:04 syns Ingrids renare ögonlock, förstärkta fräknar, matta kind och två separata silverringar. Kanten mot hennes mörka mobil är mjukare. Kontaktskuggorna under händerna tonar ut över bordet. |
| Helhet | Bildprov från gata, tvåbild, närbild, pekning, öppen hand, handslag och sms. Glasen tar upp färgen från pendlarna. Ansikten och händer undantas från rummets slutkorn. Emmas halsskugga följer projektets automatiska spårning. |
| Text | Samma Helvetica Neue Bold, varmvit text och mörka platta som i 002. Mittpunkten är låst till x 501 och y 302 för en och två rader. Plattan ryms mellan x 81 och 921 och y 211 och 393, exklusive den mjuka skuggan. Samma höjd gäller från första rutan och över klipp. Utsnitten ger plats åt knuten och skylten. SRT anger text och tid. Vid separat uppspelning bestämmer spelaren placeringen. |

## Ingrid

[Se gesten före och efter](Ingrid-fore-efter.mp4). Till vänster syns Tempo och till höger den nya versionen. Båda använder samma ljud och klippgränser.

Vid 00:33:18 följer en liten axelryckning och en handrörelse med invändningen om Alexandra. Rörelsen kommer från projektets greenscreenfilm `Person_shrugs_on_green_screen_2ec07ed5_720p.mp4` i 24 bilder per sekund. Fingrarna går delvis utanför bild till vänster i gestens ytterläge. Ögon, bryn och mun kommer från den ordinarie riggen. I klipp 21 följer huvudet och axlarna rörelsespåret från Ingrid-lyssnar. Handen mot bordet ligger kvar.

[Se den nya sittställningen och high fiven](Ingrid-och-high-five.mp4). I klipp 47 skiftar Ingrid tyngden mot Emma och för ihop händerna i en [ny Flow-tagning](../Flow/README.md). Hon stannar i den nya posen i klipp 49 och 50.

## High five

Kontakten börjar på bildruta 3009 vid 02:05:09. Emmas hand kommer först nerifrån. Ingrid följer efter. Handflatorna möts med en kort kontaktskugga i två bildrutor. På 3011 är de isär igen. Klippet innehåller fortfarande 25 rutor och slaget ligger på samma ljudprov.

## Replik 38

Vid 01:19,333 står det ”Hur ska vi kunna krossa patriarkatet” i både textad film och SRT. Rösten säger ”Hur ska vi kunna bryta ner patriarkatet” i båda filmerna. Allt ljud kommer från Tempo. [Underlaget för omtagningen](../Ljudbyte/README.md) innehåller röst och pubmiljö på skilda spår. Övrig text och samtliga texttider är oförändrade.

## Kontroller av exporten

[Klipp 1–30](Klipp-01-30.jpg) och [klipp 31–57](Klipp-31-57.jpg) visar bildprov från halvfartsuppspelningen. Den sista svarta bilden hör till filmen. Visuell granskning av utvalda bildrutor, skarvar och rörelseserier kombinerades med maskinell jämförelse av samtliga 3 242 rutor.

[Bildrutor.csv](Bildrutor.csv) räknar från bildruta 0 och klipp 1. Rörelse är den genomsnittliga absoluta skillnaden i ljusvärde från föregående ruta. Jämförelsen med Tempo visar också de nya rörelserna och skillnaderna i beskärning. För varje textruta kontrolleras att bokstäverna är på rätt höjd i den avkodade bilden. Alla 60 texter följer SRT. Ruta 3229 är sista rutan med ”Äntligen.” Sedan syns Emma utan text i fyra rutor och svart i åtta.

[Verifiering.json](Verifiering.json) innehåller SHA-256 för källor, exporter, klipp och ljud samt uppspelning i 1080 × 1920 vid normal hastighet och halvfart. Uppspelningsprovet avser de textade klippen i Chromium. Båda helfilmerna avkodades separat och jämfördes med de sammanfogade bildspåren. Bild- och ljudtiderna följer Tempo. Ljudet är kopierat utan omkodning.

## Bygg om från projektmappen

Kör från Final-Polish med samma lokala Python-, Node- och Chrome-miljö som för Tempo och 002. Bygget skriver om filerna i Final-Polish. Behåll kopplingen till källorna i Tempo och review-v10.

```sh
work=$(mktemp -d)
python3 -B Kod/final.py "$work" > "$work/render.log"
python3 -B Kod/karta.py
python3 -B Kod/gest.py
python3 -B Flow/utdrag.py "$work"
python3 -B Ljudbyte/underlag.py "$work"
python3 -B Kod/kontroll.py "$work"
node Kod/spela.cjs "$work" 1 t > "$work/normal.log"
node Kod/spela.cjs "$work" 0.5 t > "$work/half-0.log"
python3 -B Kod/bevis.py "$work"
```
