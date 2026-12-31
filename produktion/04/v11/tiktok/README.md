# 001

**[Se hela TikTok-avsnittet](../../../001.mp4)** · 3 min 50,38 s · 9:16

Vi börjar utanför Pustervik. Dörren öppnas och sorlet följer med in i kön. Emma och Ingrid blir kvar vid en låst dörr. Efter vakten får vi följa dem ut på gatan och in på Sejdeln.

## Lugnare rörelser och kortare öppning

[Jämför tre repliker sida vid sida](../../../001-jamforelse.mp4) · [Lugnare version med lång öppning](../../../001-lugn.mp4) · [Kortare öppning, 16 s](../../../001-intro.mp4)

I den lugnare versionen vilar Emmas hand under ”Tråkigt att du känner så”, när Ingrid tar fram mobilen och efter ”Nä, socialliberal”. Kameran står still i fler dialogbilder. Blickarna, knackningarna och pauserna har samma inbördes tajming som i originalet. Den valda klippningen börjar 1,5 sekunder senare på gatan. [Tidigare version](../../../001-original.mp4).

Kör `python3 -B produktion/04/v11/tiktok/lugn.py` från projektroten för att skapa versionen med lugnare rörelser från grundklippningen. Kör sedan `python3 -B produktion/04/v11/tiktok/avsnitt.py` för att korta öppningen med 36 bildrutor och exportera [001](../../../001.mp4) med [svensk text](../../../001.srt). Mellanfilerna finns i `renders/001-lugn`.

## Scener att titta närmare på

| Tid i helfilmen | Scen |
| --- | --- |
| 0:02,50 | Emma bär tygkassen på axeln och tar sedan tag i fållen med båda händerna. |
| 1:05,88 | [Telefonen](../../../../renders/tiktok11/Telefonen-full.mp4) · Det går 1,44 sekunder mellan sista ordet om Facebook och ”Ja, fast du får gärna ta bort den.” |
| 1:49,50 och 1:58,50 | [Knackningarna](../../../../renders/tiktok11/Knackningarna-full.mp4) · Ingrid byter hand på burken och knackar med höger hand vid båda tillfällena. |
| 2:13,25 | [Tjuvlyssnaren](../../../../renders/tiktok11/Pakommen-full.mp4) · Kameran glider förbi Emma. Killen bakom henne nickar till ”Mm, verkligen” med armarna nere. Han möter hennes blick, rätar på sig och tittar ner. Kameran stannar kvar i 1,25 sekunder efter att texten försvunnit. |
| 2:29,67 | [Plastkortet](../../../../renders/tiktok11/Kortet-full.mp4) · Tjejen med keps släpper kortet först när Ingrid håller i det. |
| 2:38,79 | ”Ey, du måste vinkla den mer uppåt!” När han tittar bort följer Ingrid hans råd i två små rörelser. |
| 3:20,50 | [”Mina.” ”Våra.”](../../../../renders/tiktok11/Vara-full.mp4) · Emma sträcker fram höger hand. Ingrid griper om burkens övre del med vänster hand innan Emma släpper. |
| 3:41,83 | Sejdeln. |

## Filer

| Klippning | Längd | Plastkortet | Rådet om vinkeln | Svensk text |
| --- | ---: | ---: | ---: | --- |
| [001](../../../001.mp4) | 3:50,38 | 2:29,67 | 2:38,79 | [SRT](../../../001.srt) |
| [Vinkla](Toalettkon-TikTok-Vinkla.mp4) | 1:07,25 | 0:17,58 | 0:26,71 | [SRT](Toalettkon-TikTok-Vinkla.srt) |
| [Kort](Toalettkon-TikTok-Kort.mp4) | 0:59,96 | 0:17,58 | Replikskiftet utgår | [SRT](Toalettkon-TikTok-Kort.srt) |

De båda kortversionerna börjar vid den låsta dörren och slutar utanför Pustervik. Alla tre filmer har svensk text i bilden. SRT-filerna innehåller samma text och radbrytningar för redigering.

[Omslag](Omslag.png) · [Emma med tygkassen](Emma.png) · [Ingrids kläder i närbild](Ingrid.png) · [Ingrid i helfigur](Ingrid-helfigur.png)

## Bild och ljud

[Version 11c](../mesh/README.md) ligger till grund för kläderna och replikerna. Mixen använder avsnittets röster, rumsljud och effekter. Klubbens sorl och dova bas hörs även i pauserna. Efter frågan ”Kan du knacka två gånger om du lever?” syns och hörs två tryck på dörrhandtaget.

[Exportkontrollen för grundklippningen](kontroll.json) visar 1080 × 1920, 24 bilder/s, H.264 i BT.709 och AAC-stereo. Där finns även mätvärden för ljudnivå, synk, grepp och blickar.

## Återskapa filmerna

Kommandot `bash produktion/04/v11/tiktok/film.sh` i projektroten skapar filmerna, stillbilderna, undertexterna och de fem scenutdragen. Skriptet använder Node.js med Playwright, Chromium och Sharp, Python 3 med NumPy och SciPy samt FFmpeg och ffprobe. Projektets originalbilder, inspelningar och tidigare riggar behövs, liksom underlagen i `renders/helfilm10/tajt`, `renders/spel11` och `renders/mesh11`.

Klippgränserna finns i `edit.py`. Pausernas placering och längd i bildrutor finns i `beats.json`. Mellanfiler och ledpositioner sparas i `renders/tiktok11` om `TIKTOK_WORK` inte har angetts. Efter en rendering kan `python3 -B produktion/04/v11/tiktok/qa.py` kontrollera de färdiga filerna, textens placering och hur händerna följer föremålen. Ljudkontrollen jämför de separata rösttagningarna med ljudet i respektive MP4-fil.
