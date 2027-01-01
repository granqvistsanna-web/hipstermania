# Sejdeln · Slutscen i Tempo 9

[Se slutet med ljud](001-Sejdeln-v9.mp4) · [Hela 001](../../../../../001-TikTok-Tempo-v9-polerad.mp4) · [Stillbilden](Sejdeln-v9.png) · [Grön förlaga](Sejdeln-hand-papper-green.png)

I bildruta 4918 klipper vi till Emma med huvudet i handen. Hon tittar upp från glaset och säger ”Alltså, det är ändå mysigt här.” Ingrid svarar ”Mm.” med slutna läppar. Blickarna, ögonlocken, brynen och munnarna följer originalriggarna. Kroppar, händer, glas, ljus, fönster och kamera är stilla. Ruta 5053 går till svart som i v5.

I v9 är båda figurerna 10 % större än i v6. Värmeljuset står framför ärmarna. En fin pappersstruktur följer med förlagan. Bågarna och ansiktsdragen sitter högre och följer respektive huvuds lutning. [Jämför med första stillbilden](Sejdeln-hand-prov.png).

[slut.py](slut.py) hämtar fonemen och tiderna från 001. [still.cjs](still.cjs) ritar ansiktena i stillbildens koordinater. Bara de två ansiktsytorna och undertexterna läggs ovanpå den godkända bilden. Hela ljudspåret, SRT och bilden fram till pubklippet kopieras från v5.

Kör från den här mappen med projektets Playwright, Chromium, Python, OpenCV, Pillow, NumPy och FFmpeg.

```sh
export NODE_PATH="$(cat ../../../../../../renders/en-blick/node-path)/node_modules"
python3 -B slut.py --publish
```

Utan `--publish` sparas filmen och scenprovet i den utskrivna arbetsmappen. `node still.cjs` återskapar enbart stillbilden.
