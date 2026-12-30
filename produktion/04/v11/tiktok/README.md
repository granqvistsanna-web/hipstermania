# Toalettkön · Hipstermania 04

**[Se hela filmen med intro och efterspel](Toalettkon-TikTok-Helfilm.mp4)** · 3 min 51,88 s · 9:16

Vi börjar utanför Pustervik. Dörren öppnas och sorlet följer med in i kön. Emma och Ingrid blir kvar vid en låst dörr. Efter vakten får vi följa dem ut på gatan och in på Sejdeln.

## Scener att titta närmare på

| Tid i helfilmen | Scen |
| --- | --- |
| 0:04 | Emma bär tygkassen på axeln och tar sedan tag i fållen med båda händerna. |
| 1:07,38 | [Telefonen](../../../../renders/tiktok11/Telefonen-full.mp4) · Det går 1,44 sekunder mellan sista ordet om Facebook och ”Ja, fast du får gärna ta bort den.” |
| 1:51 och 2:00 | [Knackningarna](../../../../renders/tiktok11/Knackningarna-full.mp4) · Ingrid byter hand på burken och knackar med höger hand vid båda tillfällena. |
| 2:14,75 | [Tjuvlyssnaren](../../../../renders/tiktok11/Pakommen-full.mp4) · Kameran glider förbi Emma. Killen bakom henne nickar till ”Mm, verkligen” med armarna nere. Han möter hennes blick, rätar på sig och tittar ner. Kameran stannar kvar i 1,25 sekunder efter att texten försvunnit. |
| 2:31,17 | [Plastkortet](../../../../renders/tiktok11/Kortet-full.mp4) · Tjejen med keps släpper kortet först när Ingrid håller i det. |
| 2:40,29 | ”Ey, du måste vinkla den mer uppåt!” När han tittar bort följer Ingrid hans råd i två små rörelser. |
| 3:22 | [”Mina.” ”Våra.”](../../../../renders/tiktok11/Vara-full.mp4) · Emma sträcker fram höger hand. Ingrid griper om burkens övre del med vänster hand innan Emma släpper. |
| 3:43,33 | Sejdeln. |

## Filer

| Klippning | Längd | Plastkortet | Rådet om vinkeln | Svensk text |
| --- | ---: | ---: | ---: | --- |
| [Helfilm med intro och Sejdeln](Toalettkon-TikTok-Helfilm.mp4) | 3:51,88 | 2:31,17 | 2:40,29 | [SRT](Toalettkon-TikTok-Helfilm.srt) |
| [Vinkla](Toalettkon-TikTok-Vinkla.mp4) | 1:07,25 | 0:17,58 | 0:26,71 | [SRT](Toalettkon-TikTok-Vinkla.srt) |
| [Kort](Toalettkon-TikTok-Kort.mp4) | 0:59,96 | 0:17,58 | Replikskiftet utgår | [SRT](Toalettkon-TikTok-Kort.srt) |

De båda kortversionerna börjar vid den låsta dörren och slutar utanför Pustervik. Alla tre filmer har svensk text i bilden. SRT-filerna innehåller samma text och radbrytningar för redigering.

[Omslag](Omslag.png) · [Emma med tygkassen](Emma.png) · [Ingrids kläder i närbild](Ingrid.png) · [Ingrid i helfigur](Ingrid-helfigur.png)

## Bild och ljud

[Version 11c](../mesh/README.md) ligger till grund för kläderna och replikerna. Mixen använder avsnittets röster, rumsljud och effekter. Klubbens sorl och dova bas hörs även i pauserna. Efter frågan ”Kan du knacka två gånger om du lever?” syns och hörs två tryck på dörrhandtaget.

[Exportkontrollen](kontroll.json) visar 1080 × 1920, 24 bilder/s, H.264 i BT.709 och AAC-stereo. Där finns även mätvärden för ljudnivå, synk, grepp och blickar.

## Återskapa filmerna

Kommandot `bash produktion/04/v11/tiktok/film.sh` i projektroten skapar filmerna, stillbilderna, undertexterna och de fem scenutdragen. Skriptet använder Node.js med Playwright, Chromium och Sharp, Python 3 med NumPy och SciPy samt FFmpeg och ffprobe. Projektets originalbilder, inspelningar och tidigare riggar behövs, liksom underlagen i `renders/helfilm10/tajt`, `renders/spel11` och `renders/mesh11`.

Klippgränserna finns i `edit.py`. Pausernas placering och längd i bildrutor finns i `beats.json`. Mellanfiler och ledpositioner sparas i `renders/tiktok11` om `TIKTOK_WORK` inte har angetts. Efter en rendering kan `python3 -B produktion/04/v11/tiktok/qa.py` kontrollera de färdiga filerna, textens placering och hur händerna följer föremålen. Ljudkontrollen jämför de separata rösttagningarna med ljudet i respektive MP4-fil.
