# Balkongen · Nytt slut · 5C

[Spela de sista 29,7 sekunderna](Balkongen-5C.mp4) · [Hela arbetskopian med text](Hipstermania-Balkongen-textad.mp4) · [Spelare](Balkongen.html) · [Nio rutor](Slutet.jpg) · [Alla 24 bilder](Kontaktkarta.jpg)

[Film utan text](Hipstermania-Balkongen.mp4) · [SRT](Hipstermania-Balkongen.srt) · [WAV](Hipstermania-Balkongen.wav) · [Manus för klippningen](5C.txt) · [Tidigare hybrid med alla röster](../Balkongen.html)

**Replik 36 saknar ljudtagning.** Spelaren startar med svensk text. Rumsljudet ligger kvar under Johans nya svar. Hans munrörelser och de 110 avsatta rutorna är preliminära. I den otextade kopian och i WAV hörs därför bara miljön här. Ingrids tidigare ”Nej” är bortklippt. Inga nya röster eller ny musik har skapats.

## Klippning

Bilderna 01–19 följer [hybridens klipptider](../README.md#klippning). 5C börjar på ruta 2472. Tiderna nedan avser helfilmen vid 24 b/s, med noll som första ruta. Sista rutan ingår.

| Bild | Rutor | Händelse |
| --- | ---: | --- |
| 20 | 2700–2771 | Basisten i jacka och Johan i köket |
| 21 | 2772–2803 | Emma ropar ”Johan!” |
| 22 | 2804–2875 | Emma fortsätter frågan innan dörren öppnas |
| 21 igen | 2876–3007 | Johan öppnar. Hans svar ligger på 2890–2999. |
| 22 igen | 3008–3029 | Ingrid tittar genom glaset |
| 20 igen | 3030–3063 | Basisten står kvar med jackan på |
| 23 | 3064–3110 | Emma räcker över cigaretten och säger ”Varsågod” |
| 24 | 3111–3183 | ”Du!” och ”Hälsa”. Svart från 3177. |

Spelarens kapitel 22 omfattar också de tre återklippen. Stega med piltangenterna, byt kapitel med skift och pil och pausa med mellanslag. Replikerna efter överlämningen är flyttade 76 rutor tillsammans med bilden och undertexterna.

## Bygg

Använd [hybridens verktyg](../README.md#bygg-och-kontroll) och behåll helfilmen och WAV i mappen ovanför. Kör `bash bygg.sh` här för att bygga om arbetskopian från manus.txt. [plan.py](plan.py) läser replik 36 från ../../ljud/repliker/36-Johan.wav om den finns. MP3, M4A och AIFF stöds också. Använd en fil för repliken. När den finns får bild och ljud ny längd och Johans mun följer ljudnivån som första pass. Granska språkljud, meningsgränsen i textningen, ljudnivån och pausen före Ingrids blick på nytt efter bytet.

[regi.js](regi.js) styr de nya klippen i hybridens renderare. [montera.py](montera.py) återanvänder oförändrade bildsekvenser från hybriden och exporterar film, textad version, utdrag och spelare. [plan.json](plan.json) innehåller klippgränserna.

## Kontroll

3 184 rutor, 132,667 sekunder, 1920 × 1080, 24 b/s, H.264, AAC stereo 48 kHz. Båda helfilmerna avkodades. Sju svarta slutrutor. Korrelationen mellan ljudet och WAV var 0,99984. [Bildrutor.csv](Bildrutor.csv) redovisar 364 omrenderade rutor. Övriga rutor finns i [hybridens logg](../Bildrutor.csv) med 76 rutors förskjutning från överlämningen. Chrome spelade hela 5C med och utan ljud och i två delar i halvfart utan rapporterade avbrott eller tappade rutor. Även alla 24 kapitel, paus, stegning och textväxling provades.

[Format](granskning/format.txt) · [Kontroll av exporter](granskning/export.txt) · [Uppspelning](granskning/uppspelning.jsonl)
