# Toalettkön · Manus 2

[Film](Toalettkon-v2.mp4) · [Replikprov](Replikprov-v2.mp4) · [Bildmanus](Bildmanus-v2.pdf) · [Riggstudio](Riggstudio.html) · [Manus](manus.txt) · [Ljudmix](mix.wav) · [Svensk text](Toalettkon.srt)

Filmen följer det inskickade manuset med Nordstan och Lindex. Speltiden är 3 min 9 s. Replikprovet samlar fem utdrag med samma pauser som i filmen. Bildmanuset har 48 bilder från klippningen.

## Regi

| Tid | Spel |
| --- | --- |
| 00:23 | Låt Ingrid svara direkt på Emmas ”Ja”. Hon satt ju mellan dem. |
| 00:37 | Vänta elva rutor efter ”Om vadå?”. Låt Ingrid ta en klunk just när Emma säger ”Skolan”. |
| 01:01 | Dra ner sorlet när Emma säger att hon också vill bli hämtad. Ingrid har redan gjort det. |
| 01:17 | Emmas hand stannar. Håll kvar 21 rutor efter Ingrids förklaring. |
| 01:32 | Emma dricker i stället för att möta Ingrids blick. |
| 01:43 | Lyssna på skillnaden mellan spolningen bredvid och Ingrids viskning. |
| 02:10 | Efter frågan om en knackning väntar Emma i 33 rutor innan hon säger ”Bara en gång”. |
| 02:49 | Ingrid säger ”Vad konstigt” utan att hjälpa Emma ur knipan. |
| 02:55 | Först tar hon sin burk, sedan säger hon ”Den här är min”. |
| 03:06 | Vakten bryter rytmen efter två täta ”Mm”. Låt 23 rutor gå innan ”Jackorna också”. |

## Röster och bildlager

Emma 1, Ingrid 1 och Vakten 1 spelar huvudrollerna. Lily gör baskern, Jessica kepsen och Liam killen i kön. Av de 60 tagningarna finns 45 i den här mappens roster. Övriga 15 hämtas från första manusets tagningar. Filen repliker.json visar vilken tagning varje replik använder.

Öppna Riggstudio i en webbläsare. Välj ett avsnitt, stäng av bakgrunden och stega med piltangenterna. 4 067 av 4 540 rutor använder separata lager. Vissa översikter, biroller och närbilder har enklare rörelser från tecknade poser. I de bilderna är lagerknapparna inaktiva. Killen med glasögonen har kvar sin mörka jacka för att synas bredvid kompisen i blått.

## Lokal export

Kör från projektroten med samma verktyg som för [första manuset](../Plan.md). Inga av kommandona skapar nya rösttagningar. Filmerna sparas utanför Git. Repliktiderna i klipp.py styr klippen i scenes/film/v2.js. Vid en ny klippning behöver även bildrutorna i regi.txt, utdrag.py och förhandsvisningens meny ses över.

```sh
python3 produktion/04/v2/klipp.py
node scenes/film/render.cjs --v2
python3 produktion/04/v2/utdrag.py
python3 produktion/04/storyboard/blad.py --v2
node scenes/film/package.cjs --v2
node scenes/film/check-studio.cjs --v2 --full
```
