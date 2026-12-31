# Balkongen · Effektprov för 002

[Hela filmen](../../../002-TikTok-effekter.mp4) · [Triangeln](../../../002-Triangeln.mp4) · [Svensk text](../../../002-TikTok-effekter.srt)

Egen klippning av dialog v3 i stående format, 24 bilder per sekund. Alla kamerarörelser sker under textlagret. Grundversionens rösttagningar, bilder och filer ligger kvar.

| Tid i filmen | Händelse |
|---|---|
| 00.03 | Johan passerar bakom glaset. |
| 00.27 | Inzoomning på Ingrid. Omgivningen tystnar inför frågan. |
| 00.49 | Ljusreflex i Emmas glasögon. |
| 00.58 | Vibration från festen, rök i ansiktet, sedan ett varmt mobilskimmer. |
| 01.07 | Snabb zoom, blinkning, spårvagnsklocka och plåtklang. |
| 01.12 | Ingrid zoomar in på den svarta triangeln. Efter 34 rutor med mjuk förstoring blir konturen stegvis pixlig. |
| 01.15 | Efter askningen håller Emma upp ciggen bredvid telefonen. |
| 01.27 | Utifrån gatan syns bara Ingrid i regnet. |
| 01.40 | En silhuett dansar förbi med en öl. |
| 01.48 | Emma dröjer med sitt svar. |
| 02.08 | Gemensamt nej och synkad blinkning. |
| 02.11 | Telefonen lyser upp båda. Andra sms:et kommer för sig. |
| 02.16 | Basisten i motljus och långsam rörelse. |
| 02.29 | Kallt ljus och regn igen. |
| 02.37 | Slutblicken ligger kvar en sekund extra. |

## Bygg om

Kör `bash bygg.sh /sökväg/till/v3-arbetsmapp` härifrån. Använd arbetsmappen som skrivs ut av `../dialog-v3/bygg.sh`, med videoklipp, mätdata, munnycklar och RGBA-filer kvar. Samma verktyg som för dialog v3 används. Bygget skapar en separat arbetsmapp och ersätter de tre länkade effektfilerna.

`render.cjs` kopplar in `effekter.js` före textläggningen. `delar.json` anger intervall där bara en del av en tagning behöver renderas om. `mix.py` gör effektljuden och bearbetar omgivningen separat från rösterna. `export.py` lägger in 9 extra bildrutor före svaret och 24 efter sista repliken, flyttar texterna och kontrollerar ljudlängd, bildtider och avkodning.
