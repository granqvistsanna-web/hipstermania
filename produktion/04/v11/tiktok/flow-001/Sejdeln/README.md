# Sejdeln · Stillbildsprov

[Emma vilar huvudet i handen](Sejdeln-hand-prov.png) · [Grön förlaga](Sejdeln-Emma-Ingrid-hand-green.png) · [Alternativ med båda armarna nere](Sejdeln-Emma-Ingrid-v5-green.png)

Provet ligger separat från helfilmen i Tempo 5. Emma har vänstra armbågen i bild på bordet. Båda har tomma ansiktsytor och grepp i förlagan. [still.cjs](still.cjs) lägger på originalriggarna, puben, glasen, ljuset och fingrarna framför glasen. Kameran är vågrät. Ingen ny Flow-tagning behövs.

Kör från den här mappen med projektets Playwright, Chromium, Python, OpenCV och NumPy.

```sh
export NODE_PATH="$(cat ../../../../../../renders/en-blick/node-path)/node_modules"
node still.cjs
```
