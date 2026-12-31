# Balkongen · Johans svar i 5C

[Se närbilden](Johan-36.mp4) · [Se hela 5C](Balkongen-5C.mp4) · [Se filmen](Hipstermania-Balkongen.mp4) · [Med svensk text](Hipstermania-Balkongen-textad.mp4) · [Öppna spelaren vid repliken](Balkongen.html#johan)

[Originaltagning 36](../../ljud/repliker/36-Johan.mp3) · [Mix](Hipstermania-Balkongen.wav) · [SRT](Hipstermania-Balkongen.srt) · [Kontaktkarta](Kontaktkarta.jpg) · [Manus](5C.txt)

> Nä, han skulle bara hämta sin pedal och dra. Han ville ha en cigg for the road.

En ny tagning via ElevenLabs. Samma röst-ID som i [replik 31](../../ljud/repliker/31-Johan.mp3) kontrollerades mot den tidigare genereringen i ElevenLabs. Kalle · Cinematic & Engaging Narrator, eleven_multilingual_v2, hastighet 1,0, stabilitet 0,5, likhet 0,75, stil 0 och speaker boost på. [Tagning och teckentider](36-Johan.json) innehåller röst-ID:ts kontrollsumma. Ljudet har samplats om från 44,1 till 48 kHz, höjts 6,4 dB för att matcha första repliken och fått samma diskreta glasreflex. Ingen tidssträckning. Ingrids tidigare tagning 36 finns kvar för den gamla versionen.

## Tider och animering

Klockan är 24 b/s och första rutan är 0. Den nya bilden ligger på 2876–3007. **Johans svar** i spelaren hoppar till dörröppningen. I utdraget av 5C börjar ljudfilen 17,54 sekunder in. Övriga bildklipp och tider i [arbetskopian](../nytt-slut/README.md) ligger kvar. Båda helfilmerna är 1920 × 1080, 3 184 rutor, 132,667 sekunder, H.264 med AAC stereo vid 48 kHz.

| Filmruta | Händelse |
| ---: | --- |
| 2893 | ”Nä” börjar när dörren är öppen |
| 2915 | Läpparna sluts för b i ”bara” |
| 2923–2924 | M i ”hämta” |
| 2931 | Läpparna möts före p i ”pedal” |
| 2945 | Käken sänks på ”dra” |
| 2951–2956 | Munnen vilar och Johan blinkar |
| 2958 | ”Han ville ha en cigg …” |
| 2970–2972 | S-ljudet i ”cigg” |
| 2978–2979 | Tänder mot läpp på f |
| 2987–2989 | Avrundning på ”road” |
| 2993 | Munnen stängd efter slutkonsonanten |

[regi.js](regi.js) har separata kurvor för öppning, bredd, tänder, tunga och rundning. Rösten och dess teckentider användes för att sätta nycklar på 24-rutors tidslinjen. Mycket korta ljud delar ibland en ruta. Käke, skägg, ögonlock och blick rör sig i huvudets koordinater. Handflatan följer ärmen genom dörren. [Bildrutor.csv](Bildrutor.csv) sparar varje rutas munform, ljudnivå och läge i bilden.

## Egen granskning

1. **Placering**. I [äldre profilen](granskning/Profil-fore.jpg) syntes rester av en tryckt pupill vid blinkning och en kant på hårknuten. Huvudets mask och ögats teckning är korrigerade. Se [nya profilen](granskning/Johan.jpg).
2. **Rörelse**. I [tidiga armposer](granskning/Arm-fore.jpg) syntes fondfärg mellan fingrarna och en spets på armbågen. Konturen frilades på nytt. Ärm och hand roterar nu vid samma led. [Hela bildserien](granskning/Scen.jpg) och [alla munrutor](granskning/Mun.jpg) läses från vänster till höger, uppifrån och ner. Munserien har 11 kolumner och 12 rader.
3. **I filmen**. Slutet spelades i Chrome i normal fart med och utan ljud och i halvfart med ljud. Inga rapporterade avbrott eller tappade rutor. Båda fraserna jämfördes med originaltagningen i de fyra avkodade videofilerna. Ingen uppmätt ljudförskjutning. Jämförelse av videopaketen bekräftade att bara de 132 avsedda rutorna ändrades i mastern utan text. Sju svarta slutrutor. [Textning](granskning/Textning.jpg) · [Spelare](granskning/Spelare.jpg) · [Synk](granskning/synk.txt) · [Format](granskning/format.txt) · [Export](granskning/export.txt) · [Uppspelning](granskning/uppspelning.jsonl)

## Bygg om lokalt

Behåll den tidigare 5C-arbetskopian i ../nytt-slut intakt. Använd verktygen i [hybridens bygginstruktion](../README.md#bygg-och-kontroll) och sätt NODE_PATH till den node_modules-mapp där Playwright finns vid behov. Kör i den här mappen.

```sh
bash bygg.sh
```

[plan.py](plan.py) använder den sparade ljudfilen och uppdaterar mix och textning. SLUT=johan väljer denna regi i ../render.cjs. [montera.py](montera.py) byter det aktuella klippet och skapar filmer och spelare. Bygget gör inga nya anrop till ElevenLabs. Granskningsbilderna är dokumentation från denna version.
