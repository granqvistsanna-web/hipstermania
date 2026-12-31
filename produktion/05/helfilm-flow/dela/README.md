# 002 · Balkongen · Dela

[**Se kortfilmen**](../../../002-TikTok-Dela-kort.mp4) · 59,92 s · [Text till kortfilmen](../../../002-TikTok-Dela-kort.srt)

[**Se hela avsnittet**](../../../002-TikTok-Dela.mp4) · 2 min 43,29 s · [Text till hela avsnittet](../../../002-TikTok-Dela.srt) · [Omslag](../../../002-TikTok-Dela-omslag.jpg)

[Jämför sju utdrag sida vid sida](Fore-efter.mp4) · 31 s · Utkast 5 till vänster, Dela till höger. Ljudet kommer från Dela. Båda bilderna följer samma repliker.

**Förslag till inlägg**

> Två cigg kvar. Om Johan frågar är dom slut. Sen svarar basisten.

Båda filmerna börjar direkt vid glöden. Omslaget är en separat bild. Den svenska texten är inbränd och SRT-filerna innehåller samma repliker. Använd bara ett lager text vid publicering.

## Klippning

Kortfilmen följer löftet från första blosset till sista ciggen. Direkt efter ”Han repar” öppnar Johan dörren. Hela avsnittet har också kvar Emmas imitation av Johan, spårvagnsbilden, tatueringen och samtalet om länkarna.

| Kortfilm | Hela avsnittet | Vad som händer |
| --- | --- | --- |
| 0:00 | 0:00 | ”Du, om Johan frågar…” |
| 0:08,42 | 0:08,42 | Locket går upp. Två cigg kvar. |
| 0:18,25 | 0:18,25 | Ingrid skriver tre frågetecken och raderar dem. |
| – | 0:44,38 | Nio streck i imman, det sista lite för sent. |
| 0:20,58 | 0:59,08 | Emma frågar om basisten. |
| 0:24,33 | 2:07,71 | Dörren glider upp. |
| 0:30,25 | 2:13,62 | Svaret kommer i två meddelanden. |
| 0:34,25 | 2:17,62 | Ingrid ser basisten i köket. |
| 0:37,25 | 2:20,62 | Harpan och stråkarna tystnar. ”Johan!” |
| 0:49,50 | 2:32,88 | Basisten drar upp dragkedjan utan att släppa mobilen med blicken. |
| 0:52,88 | 2:36,25 | ”Du!” Dörren glider upp en aning. |
| 0:55,92 | 2:39,29 | Samma paket. Nu är det en kvar. |
| 0:57,00 | 2:40,38 | Emma erbjuder den. Ingrid tittar upp och ler. |

## Bygg om

Kör `bash bygg.sh` härifrån. För att kontrollera 13 bildrutor, omslaget och båda ljudmixarna utan att ersätta filmerna, kör `bash bygg.sh --prov`. Kör `bash bygg.sh --jamfor` om du också vill göra jämförelsefilmen. Den använder [filmen från utkast 5](../../../002-TikTok-v5-HD.mp4). Skriptet skriver ut sökvägen till en ny arbetsmapp.

- **Källor** · [Omtag 5](../oppning/README.md), 16 lokala ProRes-filer i `../../flow-helkropp/prov/alfa-720p`, synkspåren och mixen i `../../ljud/002-v3`, Emmas tidigare synkspår i `../../ljud/emma-002`, omtag i `../../ljud/002-v5`, `../../ljud/repliker/33-Ingrid.mp3` och Emmas ”Åh!” från `../../../04/storyboard/roster/50.wav`. Skylten bygger på [bokstäverna från 001](../../../04/v11/tiktok/cover.js).
- **Bild** · `klipp.py` väljer intervall ur omtagets klocka. `regi.js` styr kamera och poser, `docka.js` leder och masker, `spel.js` blickar och minspel, `insatser.js` telefon, paket, dörrljus och fönster, `jacka.js` basistens hand och dragkedja, `text.js` textningen och `omslag.js` omslaget.
- **Ljud** · `ljud.py` använder 2 000 sampel per ruta. Ingrids ”Nu” är hämtat ur hennes separata tagning. Paket, tangenttryck, streck och knäpp följer bilden. `Koksfonstret.wav` är ett nyskrivet instrumentalstycke genererat med Sound för ögonblicket i köket.
- **Export** · `export.py` kontrollerar källrutor, munrörelser, textytor, bildtider och ljudlängd. Det avkodar båda filmerna före leverans. Kortfilmen innehåller 1 438 rutor och 29 textblock. Hela avsnittet innehåller 3 919 rutor och 89 textblock.

Bygget använder Node, Playwright med Chromium, Python 3 med NumPy och SciPy, FFmpeg och ffprobe. Leveransformatet är 1080 × 1920, 24 b/s, H.264 i BT.709 och AAC-stereo i 48 kHz. De stora källfilerna och filmerna finns lokalt.
