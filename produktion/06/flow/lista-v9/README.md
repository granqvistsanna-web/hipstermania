# 003 · Lista · Två tagningar för klippning 9

[Helfilm med text](Helfilm/003-Lista.mp4) · [Helfilm utan text](Helfilm/003-Lista-utan-text.mp4) · [Svensk SRT](Helfilm/003-Lista.srt)

Båda filmerna är 1080 × 1920, 3 324 rutor i 24 b/s och 138,5 sekunder långa. Ljudströmmen och SRT-filen är identiska med ljusversionen av v9. Kör `python3 -B helfilm.py` från denna mapp för att bygga båda på nytt.

[Ingrid byter ämne](17-Okej.mp4) · [Två svar utan ord](51-Svaren.mp4) · [Greppen i normal fart och halvfart, utan ljud](Greppkontroll.mp4)

De två stående proven visar inskotten med några sekunder av den omgivande scenen. Röster, pauser, text och tidigare bilder följer [ljusversionen av v9](../../ljus-003/003-Lista.mp4). Varken v9 eller v10 har skrivits över. De nya bilderna är gjorda för tiderna i v9.

## Råtagningar

[Google Flow](https://flow.google.com/project/90f0b25f-9e0b-4832-be0a-927515440698) · [Regi och prompter](../../review-v9/Flow.md)

| Klipp | Namn i Flow | Underlag | Nedladdad fil |
| --- | --- | --- | --- |
| 17 | Woman reaches and grips | [Start](../fem/Flow-start/Ingrid.png) och [slut](../fem/Flow-start/Ingrid-mobilgrepp.png) | [Ingrid](17-Ingrid.mp4) |
| 51 | Hands performing pinching action | [Ny startbild](../fem/Flow-start/Tva-hander.png) med [Axeln](../fem/Flow-start/Axeln.png) som stilförlaga | [Händer](51-Tva-hander.mp4) |

En variant vardera, fyra sekunder vid 24 b/s, 360p i Flow. Högsta exporten var uppskalad 720p. Råfilerna innehåller Flows eget ljudspår. Klipproven använder enbart ljudet från v9.

## Bild och rytm

**17** börjar på ruta 1182 och slutar före 1274. Flow lyfte direkt och lät pekfingret röra sig senare. I provet följer ärmen en korrigerad bana till bordet vid 1189. Fingrarna ligger framför mobilens baksida. Slutgreppet hämtas från nästa tvåbild efter lyftet. Två små tumrörelser ligger bakom kanten. Huvud, hår och motstående hand hålls stilla. Ansiktet följer v9. Titta särskilt på manschetten och kontakten under vändningen.

**51** ligger på rutorna 3190–3229. Jeansarmen använder källrutorna 18–57 och den vinröda armen 23–62. Varje bildruta spelas i normal fart. Glaset vänder ned kring långsidan. Ingrids mobil landar på 3202 och Emmas på 3217. På 3230 återkommer axelbilden ur v9. De övre ärmarna förlängs för det stående utsnittet.

## Bygg om

Kör i denna mapp med samma beroenden som v9. Kör `python3 -B prov.py` och därefter `zsh kontroll.sh`. Mobilernas fram- och baksidor kommer från scenens befintliga vektorgrafik via [mobiler.cjs](mobiler.cjs). [prov.py](prov.py) läser den gemensamma figurinställningen och återanvänder scenens ljus, masker, rum, text och ansiktsuttryck.
