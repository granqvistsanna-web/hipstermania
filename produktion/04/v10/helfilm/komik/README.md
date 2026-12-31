# Toalettkön och Sejdeln · Komikprov

[Se fem jämförelser på 68 sekunder](Fem-komikprov.mp4) · [Se hela provklippningen](Toalettkon-komik.mp4) · [Svensk text](Toalettkon-komik.srt)

I jämförelsen spelas varje scen två gånger. **A** är [V10 Tajt](../tajt/README.md) och **B** är provet. Båda går i normalfart. Titta gärna en gång utan ljud. Då märks det särskilt om texten hinner före skämtet.

| Jämförelse A / B | I hela provet | Vad som ändrats |
| --- | --- | --- |
| 00:00 / 00:07 | 00:19 | **Tröjan.** Vi klipper till Ingrid elva rutor före texten ”Ja, just det”. Blicken går ned och handen känner efter. Hon hinner upptäcka sitt eget misstag. |
| 00:15 / 00:18 | 00:54 | **86 likes.** Emma får säga sitt antal först. Fem rutor utan text skiljer det från ”Han hade en.” Ljudet är orört. |
| 00:22 / 00:27 | 01:38 | **Kryddan.** Sju extra rutor efter ”i sängen också”. Ingrid sänker blicken, blinkar och tar emot resten i närbild. |
| 00:32 / 00:44 | 02:45 | **Nedräkningen.** Sorlet sjunker undan på bilden av kortet när Emma sagt ”helt tyst”. Fyra rutor försvinner efter ”två” så att vakten tar platsen för ”tre”. |
| 00:55 / 01:01 | 03:05 | **Burkarna.** Vi följer vaktens blick. Två SLOTS fyller bilden i 16 rutor före frågan. Ett kort metalljud återkommer svagare när Ingrid tar sin burk. |

## Mitt klippval

Behåll tröjan, de delade textraderna och avbrottet. De tre skämten får olika rytm. Det första behöver en blick, det andra behöver två skilda besked och det tredje behöver någon som pratar för tidigt.

Burkbilden är det tydligaste stilvalet. Den låter publiken komma på lögnen före Emma. Om ”baren?” får större skratt i A skulle jag behålla vaktens ansikte hela vägen. Vid ”krydda” är avvägningen en annan. I A ser man Emmas handgest och i B får man Ingrids reaktion.

## Fler ändringar i helfilmen

- **01:14** Ett lätt klick följer tummen när den enda gillningen försvinner. Pausen före Emmas omsvängning är kvar från V10 Tajt.
- **02:01** Fem rutor kortare mellan ”tre gånger” och ”Ja, men ni hälsar ju inte”. De två bankningarna får vara svaret.
- **03:31** Vakten säger ”Jackorna också” nio rutor tidigare. Emmas försvar får knappt landa.
- **03:42** Tio rutor av den ursprungliga bordsbilden kommer tillbaka. Publiken hinner se vad som händer i fönstret innan Ingrid svarar ”Mm”.

Provet är 3 min 44,458 s i 1080 × 1920 vid 24 bilder/s med svensk stereomix och inbränd text. Det är tio rutor längre än V10 Tajt. Samma röster och provtagningar används, inklusive de preliminära replikerna ”Vems är dom?” och ”Mina”. Inga repliker har ändrat hastighet.

## Bygg från projektroten

Utgå från V10 Tajt med 5 377 rutor och de renderade arbetsfilerna för V10. Använd samma miljö som för [V10](../README.md). Jämförelsens textremsa använder Helvetica Neue i macOS.

```sh
d=produktion/04/v10/helfilm/komik
python3 -B "$d/komik.py" bas
GREPP=1 node "$d/inslag.cjs"
python3 -B "$d/komik.py"
python3 -B "$d/kontroll.py"
python3 -B "$d/jamfor.py"
```

Arbetskopiorna ligger i `renders/komik10`. Kameraproven använder den befintliga riggen. Övriga bildgrupper kopieras från V10 Tajt, med omkodning vid skarvarna. Om den samlade filmen saknas kan bygget läsa delrenderingarna på 5 368 och 131 rutor. MP4-filerna finns lokalt och är undantagna från Git.
