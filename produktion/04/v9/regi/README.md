# Toalettkön · Regi, manus 9

[Helfilm](Toalettkon-regi.mp4) · [Åtta utdrag](Regi-utdrag.mp4) · [Svensk text](Toalettkon-regi.srt)

Klippningen utgår från [versionen med originaltempo](../originaltempo/Toalettkon-04-originaltempo.mp4). Scenen med vakten har blivit fem sekunder längre. Filmen är 4 min 16,125 s i 1920 × 1080, 24 bilder/s med svensk stereomix och valbart textspår. Utdragen är i 1280 × 720.

| Tid i helfilmen | Regi |
| --- | --- |
| 00:24 | Två olika metallknäpp med var sitt pys. |
| 01:19 | Emma tittar ner innan hon lutar sig fram. I motbilden tar Ingrid bort den enda gillamarkeringen på svaret. |
| 01:30 | Ingrids axlar och haka rör sig före kväljningen. Klipp till Emma när hon försöker hålla sig för skratt. |
| 02:18 | Sista bankningen klingar ut. Emma sänker burken och Ingrid tar in det Emma säger. |
| 02:59 | En bred sidobild visar hur kön reagerar när Ingrid frågar efter något att öppna låset med. |
| 03:09 | Plastkortet skrapar mot dörren, slinter och tar om. |
| 03:23 | Blick, nick, steg bakåt och böjda knän. Basen försvinner före avbrottet. |
| 03:56 | Vaktens fråga, två närbilder och överlämningen. Ingrid behåller burken under Emmas försvar. |

## Röster att följa upp

”Mina” är en provisorisk klippning ur Emma 1, replik 15 och 18. Vaktens ”Vems är dom?” kommer från Vakten 1 med ett förstärkt v från ”Var har ni fått ölen ifrån?”. Båda bör få rena tagningar inför slutmix. Ingrids ”Våra” är replik 57. Nedräkningen kommer från arbetskopian. Burkarna och vakten behåller SLOTS. Mobilens korta kommentar är en sammanfattning av Emmas replik.

## Bygg klippningen igen

Behåll tidslinjerna i renders/tagning och renders/tempo04 samt originalfilmen och röstfilerna. Kör från projektroten med FFmpeg, Python med NumPy och SciPy samt Node med Playwright och Chromium. GPU=1 väljer installerad Chrome. Aktivera projektets Node-miljö innan kommandona körs.

```sh
D=produktion/04/v9/regi
python3 "$D/plan.py"
GPU=1 node "$D/render.cjs" film
python3 "$D/bild.py"
python3 "$D/ljud.py"
python3 "$D/mux.py"
python3 "$D/utdrag.py"
python3 "$D/kontroll.py"
```

Ändra blickriktningarna i spel.js, telefonen i mobil.js och överlämningen i ansvar.js. I plan.py ligger klippgränser, tal och texter. Ljudet bygger på originalmixen med korridorsorlet, en ny dämpad konsertbas och synkrona effekter. Om en ny replik får annan längd behöver även munrörelserna renderas om.
