# Toalettkön v6 · Ingrid 1

[Socialliberal, 12 s](Socialliberal.mp4) · [16:9](Toalettkon-v6-Ingrid1.mp4) · [9:16](Toalettkon-v6-Ingrid1-9x16.mp4)

Replik 13 kommer från [Ingrid-140802.mp3](../../v5/roster/Ingrid-140802.mp3). I filmen börjar repliken vid 01:15. Skarven mellan 28,985 och 29,405 s i råfilen tar bort omstarten i ”socialliberal”. Ljudet från 31,52–32,04 s ligger vid fingergesten på ruta 1866. Emmas svar börjar som tidigare på ruta 1890. Munrörelserna för repliken följer den nya tagningen.

Utgå från [granskningsversionen](../granskning/README.md) i båda formaten, med originalfilerna i renders/kontroll6/fore och dörrmixen från v6/klipp.py i renders/dorren. Använd samma Playwright-installation som för granskningen. Kör från projektroten.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
python3 produktion/04/v6/ingrid1/klipp.py
node produktion/04/v6/granskning/render.cjs film --ingrid1 --wide
node produktion/04/v6/granskning/render.cjs film --ingrid1
python3 produktion/04/v6/ingrid1/bygg.py
```
