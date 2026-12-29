# Toalettkön med Emma 1

[Se de fyra replikerna och sucken](Emmas-repliker.mp4) · [Se filmen från Pustervik till Centralen](Pustervik-Emma-1.mp4) · [Läs manus](manus.txt) · [Lyssna på inspelningen](Emma-1.mp3)

Emma 1 hörs i 4A och 4B fram till och med sucken efter ”Det var så konstigt skrivet”. Från Ingrids ”Jag gillade båda dina” fortsätter den befintliga mixen. Nästa replik med Emma börjar med ”Jag hade 86 likes”.

Källan är en kopia av `ElevenLabs_2026-12-29T10_54_59_Emma 1_gen_sp100_s50_sb75_v2.mp3`. I [bygg.py](bygg.py) anges klippunkterna i sekunder och munposerna i bildrutor från varje ljudstart. Rösten har kvar sin hastighet och tonhöjd. Pauser, nivåer och korta rumsreflexer är anpassade till scenen. 4A följer inomhusbildens klocka och 4B följer dialogens R-klocka.

## Bygg om från projektroten

Använd den lokala installationen för 4A med NumPy, Praat, Playwright, Chromium och FFmpeg. Filmerna skrivs till den här mappen. Ordinarie mixar och filmer ligger kvar.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
export PYTHONPATH="$PWD/renders/4a-review/lib"
python3 -B produktion/04/emma1/bygg.py
node scenes/film/render.cjs --4b --helhet produktion/04/emma1
python3 -B produktion/04/emma1/prov.py
```
