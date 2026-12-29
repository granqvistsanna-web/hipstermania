# 4B. Ingrids kväljning

[Arbetskopians version](Socialliberal-v9.mp4) använder ”Han sa socialliberal också”. [Alternativ tagning](Socialliberal.mp4) använder ”Och när han kallade sig socialliberal” från manus 5. Båda följs av Emmas omtagning 22.30.26.

Gesten ligger i `gest.cjs` och används av arbetskopians `lager.cjs`. Ljudet kommer från Emma 2, inspelad 29 december 2026 kl. 22.43.51. I `ljud.py` klipps kväljningen ut efter ”Asså, jag spyr” med originaltonhöjd och 68 procent av ursprungsamplituden. Den separata effekten `Klojning.wav` ligger på lokal ruta 74 efter markeringen Socialliberal i arbetskopians `klipp.py`. I alternativet ligger effekten på ruta 67. För båda versionerna sammanfaller det första kraftiga ljudet med att handen når munnen. Bildtakten är 24 bilder per sekund.

## Rendera scenen igen

Kör från projektroten med projektets Node, Playwright, Chrome, NumPy och FFmpeg. Första kommandogruppen bygger alternativet med den äldre tagningen. Den andra läser arbetskopians befintliga tider och ljud ur renders/tagning efter att arbetskopians klipp.py körts.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
scen=produktion/04/v9/socialliberal
python3 "$scen/ljud.py"
python3 "$scen/bygg.py"
node "$scen/film.cjs"
sh "$scen/export.sh"

node "$scen/arbetsprov.cjs"
```
