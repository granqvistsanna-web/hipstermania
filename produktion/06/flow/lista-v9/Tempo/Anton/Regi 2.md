# Lista

[Filmen med text](../003-Lista-B.mp4)

[Anton vid fönsterbordet](Sittning.jpg)  
[Den valda ansiktsriggen](Ansikte.jpg)  
[Ansiktsproven](Fyra-ansikten.jpg)  
[Texttider efter klippning](Lista.srt)

## Regi

Dejten utspelar sig i en annan lokal än samtalet på Publik. Kameran sitter i Emmas ögonhöjd. Fönstret ligger till höger, baren till vänster. Det första inklippet visar hennes axel. När Anton förklarar vad ett tjejband är lämnas bildens vänstra sida fri för handflatan. På sista svaret ligger kroppen stilla. Efter ”fyra gånger” ser Anton tillbaka på Emma som om han väntar sig beröm.

Emmas röst ligger kvar i alla fyra citat. Ljudet från Flow används inte. All kroppsrörelse i dejten spelas i 24 bilder per sekund. De två tagningarna har ingen miljö, rekvisita eller ansiktsanimation inbakad. Jackan blir tvättsvart i färgsättningen. Ansikte D har kort näsa, kraftiga bryn och stubb. Blemmorna sitter på halsen, förankrade i halsöppningen.

| Tid i helfilmen | Första ruta | Antal rutor | Händelse |
|---|---:|---:|---|
| 00:56,083 | 1346 | 48 | ”Det var vi och ett tjejband.” Blick mot Emma. |
| 01:04,417 | 1546 | 76 | ”Ja, ett band med tjejer i.” Handen öppnas på upprepningen. |
| 01:25,583 | 2054 | 85 | ”Jag skulle inte bry mig …” En liten axelryckning. Direkt tillbaka till Ingrid. |
| 01:55,208 | 2765 | 52 | ”Där har vi spelat fyra gånger.” Fem rutor med blicken på Emma. Tillbaka till båda före svaret. |

Första filmrutan har nummer 0. På ”jag och Anton” lyfter Ingrid ett ögonbryn i sex rutor, 780–785. I de tre bredare bilderna från dejten står glaset en halv glasbredd längre åt höger och lite närmare Anton. Glasets skugga och bubblor följer med. Jackan syns mjukare genom glaset. Den sista närbilden håller bordet utanför bild.

De åtta sista rutorna av ”Vad sa han då?” håller kvar Ingrids blick. Ett starkt tillrop från ett annat bord är dämpat före svaret. Anton flyttar blicken på sista stavelsen och håller den mot Emma under ruta 2812–2816. Vid 01:57,375 klipper filmen till tvåbilden. Ingrids blinkning börjar fem rutor efter klippet. Huvudrörelsen och pausen ligger kvar i samma tid som tidigare.

I början får ”Mm.” 24 rutor och ”När man inte står på dom.” 36 rutor. Pausen efter ”prata om det?” är åtta rutor kortare. Efter ”portad” tillkommer fem rutor med fortsatt rörelse i glasen. Ljuset i fönstret, vagnen utanför, skickljudet och det avklingande skrattet ligger i egna lager. Under ”Han ställde inte en enda fråga om mig” tonas bara rummet ned med 3 dB på tolv rutor. I slutet följer Ingrids blick Emmas ned mot telefonen. Ingrids leende landar via två mellanlägen och Emma lyfter blicken på slutordet.

Sms-bilden kommer från ruta 111 till och med 183 i [Antons sms](../Balkongen/Antons-sms.mp4). Alla 73 rutor är kopierade utan ny bildkodning. Vi ser sedan Emmas reaktion i 22 rutor före tvåbilden.

| Sluttext | Första ruta | Antal rutor |
|---|---:|---:|
| Åh… | 3161 | 24 |
| En fråga! | 3185 | 22 |
| Äntligen. | 3207 | 20 |

## Ingrids örhängen

Båda ringarna är i guld som i [002, Balkongen](../../../../../ljus/002-Balkongen.mp4). Färgerna och de korta reflexerna följer funktionen `ringarT` i [originalritningen](../../../../../05/helfilm-flow/tempo/kontur.js). Bågarna behåller sin form och sitt fäste i 003. De bakre ändarna döljs av örsnibben.

[Örhängenas färgsättning](Kod/ringar.py) läggs på före bildkodningen. [Spåret](Kod/ringar.tsv) anger centrum och riktning för bågarna i den färdigklippta filmen. Varje stilla läge gäller fram till nästa läge inom tagningen. När huvudet rör sig finns ett läge per bildruta. Byggkontrollen mäter bägge ringarna i alla 1 653 rutor där de syns.

## Källor och ombyggnad

[Startbild](Anton-start.png)  
[Miljö](Dejten.png)  
[Handgest från Flow](Gest.mp4)  
[Axelrörelse från Flow](Axel.mp4)  
[Kod](Kod/bygg.py)  
[Anvisningar till bildmodellen och Flow](Prompter.md)

Kör kommandot i den här mappen för att kontrollera leveransen. Det använder huvudfilmen, originalens rösttagningar, publikljud och textgrafik som redan finns i projektet. Python, OpenCV, NumPy, SciPy, Node, projektets vanliga Chrome-miljö, FFmpeg och ffprobe används. Varken inloggning i Flow eller nya genereringar behövs.

```sh
python3 -B Kod/bygg.py --kontroll ../003-Lista-B.mp4
```

Bygg en ny export genom att ange ett ledigt filnamn som enda argument. Mellanfiler skapas i en tillfällig katalog. En befintlig film skrivs aldrig över av byggkommandot. Ansiktsdelarna i Kod/kallor kommer från projektets egna Emma- och Ingridriggar. Huvudfilmens målade halsskugga följer Emmas befintliga rutor. Bord, glas, telefon och text kommer från seriens underlag. Underlaget för dejten har komponerats efter de tre interiörbilderna i samtalet.
