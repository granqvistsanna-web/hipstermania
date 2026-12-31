# Balkongen 002 · Sex nya klipp

[Spela helfilmen med ljud](Balkongen-002-sex-nya-klipp.mp4) · [Källfilm](../../../002-Balkongen-Flow.mp4) · [Källklipp och anmärkningar](../Status-omgang-02.md)

Liggande 1920 × 1080, 24 b/s, 3 348 rutor, 2 min 19,5 s. Originalets stereoljud och valbara svenska textspår är kopierade utan omkodning och har verifierats. 2 155 videorutor kopierades oförändrade. 1 193 rutor renderades på nytt.

| Bild | Källa och bearbetning |
|---|---|
| 04, 11, 19 | F04 med text, tumrörelse och skärm som släcks i 04 |
| 07 | F03 T2, citationstecken följda av en närbild på greppet |
| 13 | F05 med samma rörelse baklänges när handen sänks |
| 16b | F06 T2, hela ryggbilden med öppen hand |
| 17 | F08 med Johans nya ögon vid första dörröppningen |
| 20, 22d | F09 med båda männen och därefter enbart basisten |
| 21, 22, 22b, 22c | F10 T2 med korrigerad spets, samspel med F07 och F08 |

Johans ögon följer [bild 17](../../bildmanus/rutor/17.png) och [bild 20](../../bildmanus/rutor/20.png) med smala ögonlock, två små pupiller och kortare bortre öga. Basistens ögon har också justerats i köket.

För att bygga kopian på nytt krävs projektets befintliga rigg, alfafiler, Node med Playwright och Chromium, Python 3, FFmpeg och ffprobe. Kör i den här mappen med Playwright i Nodes sökväg. Kommandona ersätter den lokala filmkopian.

```sh
export D="$(mktemp -d)"
node render.cjs film
python3 montera.py
```
