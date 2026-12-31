# Toalettkön · Manus 6 med bildmesh

[Stående film](Toalettkon-bildmesh-9x16.mp4) · [Liggande film](Toalettkon-bildmesh-16x9.mp4) · [Synkron jämförelse](Fore-efter-bildmesh.mp4) · [Granskningslogg](Granskningslogg.md)

Denna variant utgår från [granskning](../granskning/README.md). De två filmerna där är jämförelsekopior och byggs aldrig om av skripten här. Andra arbetsversioner, inklusive slutkontroll och ingrid1, ingår inte. Källbilderna kommer från projektets karaktärsblad, scen 4B och köbakgrunden.

I [utsnitt.json](utsnitt.json) anges första rutan och första rutan efter varje inklipp. [render.cjs](render.cjs) laddar de befintliga riggarna i minnet. De två tjejernas ärmar och Kepsens jacka följer lederna via triangelnätet i [leder.js](../../lager/leder.js). Handen och föremålet följer samma transformation. [regi.js](regi.js) styr spel, bildutsnitt, kläddetaljer, korttryck och burkar. Kepsen, Baskern och vakten använder också figurernas bildnät i [mesh.js](../../biroller/mesh.js). Deras replikdata kommer från manus 5. För vaktens två sista motbilder dras 255 rutor av inne i riggen så att rörelserna träffar manus 6. Mobilens texter och hela ljudet följer tiden i manus 6.

## Återskapa från projektroten

Behåll granskning och dess sparade renders/kontroll6/fore/Hojdstudio.html för burkmotivet. Kräver Node med Playwright och Chromium, Python med NumPy och Pillow, Helvetica samt FFmpeg med VideoToolbox på Mac. Om den temporära Node-katalogen är rensad går det bra att använda en annan lokal Playwright-installation.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
cd produktion/04/v6/bildmesh
node render.cjs prov 677 741 812 1230 2537 3342 3638 4993
node render.cjs film
python3 bygg.py
python3 jamfor.py
python3 skarvar.py
python3 kontroll.py
python3 intervall.py
```

Arbetsbilder och skarvkontroller hamnar i renders/bildmesh6. För omtag av ett enskilt intervall kan dess första ruta anges efter film. Bygg därefter om filmerna och kör kontrollerna igen. Byggsteget kodar om hela berörda grupper av bilder och kopierar resten. [Kontroll.json](Kontroll.json) gäller endast filmer med motsvarande SHA-256.

För enbart ansiktsomtaget kan samma lager läsas ur den sparade Lagerstudio.html med `LAGER=1 node render.cjs rutor {1224..1260}` i zsh. Stödet för det arkivet gäller endast Emma och Ingrid.
