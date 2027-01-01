# Balkongen · Emma 1 och Kalle

[Hela filmen](../../../../002-TikTok-Tempo-v8-polerad-sms-2012-Emma-1-Kalle.mp4) · [Nya repliker i följd](002-Emma-1-Kalle.mp4) · [Svensk text](../../../../002-TikTok-Tempo-v8-polerad-sms-2012-Emma-1-Kalle.srt)

De nya tagningarna från 1 januari 2027 ligger i den polerade versionen med [sms från 2012](../sms-2012/README.md). Tiderna i filmen anges i minuter och sekunder.

| Tid | Roll | Tagning | Replik |
| --- | --- | --- | --- |
| 0:00,75 | Emma | [14.39.30](Emma-1-143930.mp3) | Om Johan frågar… så är ciggen slut. |
| 0:04,21 | Emma | [14.41.31](Emma-1-144131.mp3) | För sist öppnade du paketet och ba ”Kolla, jag har bara två kvar.” |
| 0:14,25 | Emma | [14.42.25](Emma-1-144225.mp3) | Åh! |
| 0:52,21 | Emma | [14.43.58](Emma-1-144358.mp3) | Har inte basisten svarat än? |
| 1:04,38 | Emma | [14.44.56](Emma-1-144456.mp3) | Alltså va? Man ser ju bara en arm på den bilden. |
| 2:05,71 | Johan | [14.46.39](Kalle-144639.mp3) | Nä, han skulle bara hämta sin pedal och dra. Han ville ha en cigg for the road. |

Den kortare repliken om paketet tar bort 40 rutor i början av Emmas närbild. Alla följande klipp flyttas tillsammans med ljud och text. Rösterna går i normal hastighet. Rummets reflexer följer dialogmixen i 002-v3.

Kör `python3 -B bygg.py SMS_BYGGMAPP LJUD_BYGGMAPP` med bildpaketen för Tempo 8 sms-2012 och motsvarande ljudmaster med Tempo.wav och Ah.wav. Använd samma Node- och Pythonmiljö som i [Tempo 8](../bygg.sh). Exporten bygger textspåret av raderna i bilden och kontrollerar bildantal, munformer och ljudlängd. Kör sedan `./utdrag.sh` för den korta visningskopian.
