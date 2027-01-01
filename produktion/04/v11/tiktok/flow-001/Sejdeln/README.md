# Sejdeln · Slutscen i Tempo 6

[Se slutet med ljud](001-Sejdeln-v6.mp4) · [Hela 001](../../../../../001-TikTok-Tempo-v6-polerad.mp4) · [Stillbilden](Sejdeln-hand-prov.png) · [Grön förlaga](Sejdeln-Emma-Ingrid-hand-green.png)

I bildruta 4918 klipper vi till Emma med huvudet i handen. Hon tittar upp från glaset och säger ”Alltså, det är ändå mysigt här.” Ingrid svarar ”Mm.” med slutna läppar. Blickarna, ögonlocken, brynen och munnarna följer originalriggarna. Kroppar, händer, glas, ljus, fönster och kamera är stilla. Ruta 5053 går till svart som i v5.

[slut.py](slut.py) hämtar fonemen och tiderna från 001. [still.cjs](still.cjs) ritar ansiktena i stillbildens koordinater. Bara de två ansiktsytorna och undertexterna läggs ovanpå den godkända bilden. Hela ljudspåret, SRT och bilden fram till pubklippet kopieras från v5.

Kör från den här mappen med projektets Playwright, Chromium, Python, OpenCV, Pillow, NumPy och FFmpeg.

```sh
export NODE_PATH="$(cat ../../../../../../renders/en-blick/node-path)/node_modules"
python3 -B slut.py --publish
```

Utan `--publish` sparas filmen och scenprovet i den utskrivna arbetsmappen. `node still.cjs` återskapar enbart stillbilden.
