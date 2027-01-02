# 003 Lista E

[Hela filmen](../003-Lista-E.mp4)  
[Svenska undertexter](../003-Lista-E.srt)  
[Antons jacka före och efter ändringen](Antons-jacka-D-E.jpg)  
[Granska tempo och berättande](Tempogranskning.txt)

I jämförelsen syns D till vänster och E till höger. De fyra utsnitten kommer från bildruta 1368, 1584, 2064 och 2880 i respektive MP4. [Filtret för jackan](../Anton/Kod/denim.py) dämpar de ljusa fibrerna i tyget före förstoring och jämnar ut sömmarna längs deras riktning. Handen och glaset läggs på efteråt. Ljud, texttider och slutscen är oförändrade.

[Bygg E](jacka.py) från D i den här mappen.

```sh
python3 -B jacka.py ../003-Lista-E-kopia.mp4
```

## 003 Lista D

[Hela filmen](../003-Lista-D.mp4)  
[Slutet](../003-Lista-D-slut.mp4)  
[Svenska undertexter](../003-Lista-D.srt)

Ingrid håller ögonen öppna under de sista 58 bildrutorna före svart. Hon följer Emma med blicken och behåller sitt lilla leende. Emma blundar mot axeln. Ljud, text och övriga bildrutor är identiska med C.

[Bygg slutet](blick.py) från C och originalriggen med följande kommando i den här mappen.

```sh
python3 -B blick.py ../003-Lista-D-kopia.mp4
```

## 003 Lista C

[Hela filmen](../003-Lista-C.mp4)  
[Se de fem omtagen](../003-Lista-C-omtag.mp4)  
[Svenska undertexter](../003-Lista-C.srt)  
[Tidigare klippning B](../003-Lista-B.mp4)

Tiderna nedan anger när texten visas i C. Inspelningarna är från den 2 januari 2027 och spelas i normal hastighet.

| Tid | Källa | Replik |
| --- | --- | --- |
| 00:00,375 | [Ingrid 1](Ingrid-1-111832.mp3) | Var vill du helst gå ikväll då? |
| 00:11,417 | [Emma 1](Emma-1-111944.mp3) | Hm. Cardboard kör på Skjul Fyra Sex ikväll. |
| 00:58,750 | [Ingrid 1](Ingrid-1-112108.mp3) | Aa. |
| 01:19,333 | [Emma 1](Emma-1-112312.mp3) | Det är typ så här… Hur ska en kunna krossa patriarkatet om vi inte ens kan prata om det? |
| 01:33,583 | [Emma 1](Emma-1-112413.mp3) | Ja, det är väl en annan grej, och det är att han ställer inga frågor. Han ställde nog inte mig en enda fråga på hela kvällen. |

Ingrids första fråga landar på ”då” när vi kommer in på Publik. Vid ”Hm” håller Emma munnen stängd. Ingrids ”Aa” följer direkt på Antons första citat. ”Mm. När man inte står på dom” ligger kvar tidigare i filmen. Tagningen 11.23.12 har en ren avslutning på ”prata om det”.

Emmas sista svar får 106 extra rutor i närbild. Hon blinkar och lyfter sedan blicken mot Ingrid. Från ”Du skojar” vid 01:41,667 följer alla repliker, reaktioner och textskyltar klippning B med samma förskjutning. C har 3 403 bildrutor vid 24 bilder per sekund. Film och ljud slutar vid 02:21,792.

## Bygg från B

Kör kommandot i den här mappen med ett ledigt filnamn.

```sh
python3 -B bygg.py ../003-Lista-C-kopia.mp4
```

[Byggkoden](bygg.py) läser film B, den textfria klippningen, [ljudlagren](../Anton/Kod/ljudmix.py) och de fem lokala röstfilerna. Den behåller den befintliga halsskuggan och plockar munformer och blinkningar från originalriggarna i samma ljus. Kontrollen jämför bildpaket, ljudsynk och bränd text före leverans av film, SRT och utdrag.
