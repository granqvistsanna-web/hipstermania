# Balkongen 003

[Spela filmen med ljud](Balkongen-003.mp4) · [Se ändringarna på 29 sekunder](Balkongen-003-utdrag.mp4) · [Föregående montage](../montage-02/README.md) · [Flow-tagningar](../Status-omgang-02.md)

Fristående liggande kopia, 1920 × 1080, 24 b/s, 3 348 rutor. Ljud och valbar svensk text hämtas direkt från [002](../../../002-Balkongen-Flow.mp4). Alla elva huvudtagningarna ingår, med T2 för F03, F06 och F10. Inga nya Flow-körningar eller kreditkostnader i den här versionen.

| Tid i filmen | Ändring |
|---|---|
| 00:16,50–00:19,50 | F04 över Ingrids axel. Ny vy från balkongen över en regnvåt gård. Tidigare sms ”vad gör du?” och ”repar” står ovanför frågan. Skärmen slocknar efter ungefär 2,5 sekunder. |
| 00:49–00:57 | Emmas bakhuvud och polokrage kommer från F06 T2. Den frilagda ryggbilden spelas framåt och tillbaka med en lätt nick i förgrunden. |
| 01:01–01:09,46 | Samma gård och sms i tätare utsnitt. Tummen rör sig ovanpå sms-lagret. |
| 01:21,38–01:22,92 | Ingrid syns på ”Åh, fy fan”. Föregående och efterföljande utsnitt av Emma skiljs åt av motbilden. |
| 01:55,33–01:59,33 | Samma gård bakom svaret. Tråden har rullat upp en rad för att ge båda nya sms plats. |

Mobilhistoriken är tillagd för den här versionen. De nya sms:en bygger på Ingrids replik ”Han repar”. Inga talade repliker har ändrats.

## Bygg om

Kör i denna mapp med Node, Playwright med Chromium, Python 3, ffmpeg och ffprobe. Projektets rigg, alfaklipp och källfilm behöver finnas kvar. Endast den här mappens filmkopia ersätts.

```sh
export D="$(mktemp -d)"
node render.cjs film
python3 montera.py
python3 kontroll.py
python3 utdrag.py
```
