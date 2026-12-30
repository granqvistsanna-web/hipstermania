# Toalettkön · Burkarna

[Se scenen med ljud](Toalettkon-Rubberhose.mp4) · [Följ armarna i halvfart](Narbild-halvfart.mp4) · [Emmas pekning](Pekning.jpg)

Till vänster visas [Duo](../duo/README.md) från 00:19,875 till klippet vid 00:29,708. Till höger visas samma scen med böjliga ärmar. Titta på Ingrids jeansärm när hon tar emot burken, Emmas röda ärm när hon skålar och sedan armbågen när hon pekar.

Originalets bildutsnitt, klipp, repliker, ansikten och handgrepp ligger kvar. Provet använder filmens axlar, projicerade armbågar och handleder som underlag för Rubberhose 2D. Motorn ritar om ärmens kontur och sömmar med 97 procent rundning. Kragen följer filmens befintliga axelpanel. Mudden behåller handens ursprungliga vinkel. Ingrids lediga underarm ritas efter jackan. Benen ingår inte i provet.

Huvudfilen visar rutorna 477–712 i 24 bilder/s med ett gemensamt ljudspår från Duo. Båda sidorna använder originalets två närbilder av burköppningen, rutorna 530–571. Halvfarten visar de övriga 194 rutorna med 12 bilder/s utan ljud, beskurna till armarnas höjd.

## Bygge

Använd samma underlag som för Duo, inklusive dess positionsloggar i `renders/duo10`. Kör från projektroten med Node, Playwright, Chromium, sharp, Python med NumPy och Pillow, Avenir Next och FFmpeg.

```sh
d=produktion/04/v10/helfilm/rubberhose
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules:$PWD/node_modules"
node .agents/skills/rubberhose-2d/scripts/check.cjs
PAGES=3 node "$d/render.cjs" film 477 713
python3 -B "$d/compare.py"
```

Arbetsfilerna ligger i `renders/rubberhose10`. Jämförelseskriptet kontrollerar filmens leddata mot originalet, jämför de nya ärmarnas ändpunkter med handlederna och kontrollerar bildantal, ljudlängd, bakgrund och mörka ytor. Använd en ren arbetsmapp om antalet renderingssidor ändras.
