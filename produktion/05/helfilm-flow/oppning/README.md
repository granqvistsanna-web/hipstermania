# 002 · Balkongen · Utkast 5

[Se filmen i 9:16](../../../002-TikTok-v5-HD.mp4) · [Svensk text](../../../002-TikTok-v5-HD.srt) · [Öppningen](Oppning-HD.mp4) · [Dörren](Dorren-HD.mp4)

2 min 49,625 s, 4 071 rutor i 1080 × 1920 vid 24 b/s. Texten är inbränd i filmen. De 16 [Flow-klippen](../../flow-helkropp/montage-05/kallor.json) kommer från Flows uppskalningar till 720p. F03, F06 och F10 använder den andra tagningen.

| Tid | Omtag | Händelse |
| --- | --- | --- |
| 0:45 | 11 | Emma härmar Johan och berättar om hallen. |
| 1:10 | 17 | Ingrid frågar var bilden finns. Andra tagningen. |
| 1:17 | 19 | Ingrid ser att basisten har sällskap. |
| 1:54 | 32 | Emma berättar hur Johan svarade på länken. |
| 2:26 | 39b | Ingrid om basisten i köket. |
| 2:47 | 46 | Emma föreslår att de delar på den sista. Ingrid ler. |

Kameran stannar på balkongen vid 1:33. De två passerande silhuetterna är borta. Basisten och Johan syns genom glaset. Glittret har färre och mindre stjärnor med lägre ljusstyrka.

## Bygg om

Kör `bash bygg.sh` härifrån med Python 3, NumPy, SciPy, Node, Playwright med Chromium, FFmpeg och ffprobe. Bygget använder de lokala ProRes-filerna i `../../flow-helkropp/prov/alfa-720p`, ljudmixen och de tre synkspåren i `../../ljud/002-v3` samt `../../ljud/emma-002/Emma-synk.wav`. De stora arbetsfilerna finns lokalt. Inga nya röster eller Flow-klipp genereras.

De nya inspelningarna är Emma 1 kl. 22.33.28 och Ingrid 1 kl. 22.34.03 den 30 december. `omtag.py` klipper dem i originalhastighet. `v5.js` styr minspel och blickar. `export.py` kontrollerar alla källrutor, textblock, bildtider och ljudlängden och avkodar hela filmen innan den kopieras till produktion.

## Tidigare arbetskopia

[Arbetsfilm inför omtag](../../../002-TikTok-omtag.mp4) · [Textning](../../../002-TikTok-omtag.srt) · [Öppningen](Oppning.mp4) · [Första dörröppningen](Dorren.mp4)

[Utkast 5](../../Balkongen-utkast-5.pdf) · [Omtag och regi](../../inspelning-002-v5/Omtag.txt) · [Emmas lästext](../../inspelning-002-v5/Emma.txt) · [Ingrids lästext](../../inspelning-002-v5/Ingrid.txt)

Arbetsfilmen är 2 min 37,75 s. De 3 786 rutorna har kontrollerats mot de 64 textblocken i exporten. Tiderna gäller filmen före omtag. Numren följer inspelningsmanuset för utkast 3.

| Tid | I arbetsfilmen | Vid nästa ljudklippning |
| --- | --- | --- |
| 00.20,50 | Emma säger ”Åh!” från en äldre tagning i scen 4, med förlängd vokal. | Behåll 06b. |
| 00.30,58 | Emma om diskussionerna från tagningen 19.59.48. | Behåll 09. |
| 00.45,08 | Emma säger att Johan har sagt det nio gånger. Förklaringen är bortklippt. | Byt första delen av 11. Behåll ”Asså jag fattar inte”. |
| 01.04,33 | ”Jaha” och ”På Instagram”. Inget om att hon lajkat bilden. | Byt 17 och lägg till 19 före ”Vänta”. |
| 01.47,08 | ”Ja, men en grej från Rummet.” | Byt 32. Behåll P3-klippet. |
| 02.05,50 | Johan frågar efter en cigg. | Behåll båda hans repliker. |
| 02.14,79 | Basisten i köket. | Lägg in 39b över bilden. |
| 02.35,50 | Ingrid säger ”Hälsa”. | Lägg till slutbilden med 46 och Ingrids leende före svart. |

