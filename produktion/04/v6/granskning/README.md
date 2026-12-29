# Manus 6 · Granskad arbetsversion

[Granskningslogg och filmer](Granskningslogg.md) · [Tekniska resultat](Kontroll.json) · [Källkopior](../../../../renders/kontroll6/fore/)

Projektet ändrades parallellt under arbetet. Denna mapp har egna versioner av mobilkameran, dörrscenen, tidslinjen och undertexterna. Originalexporterna ligger kvar på sina platser. Den liggande referensen sparades från `produktion/04/v6/Toalettkon-v6.mp4` och den stående från `produktion/04/staende/Toalettkon-v6-9x16.mp4` när den första pågående v6-exporten blev färdig. Kopiorna har filnamn som motsvarar slutversionerna i `renders/kontroll6/fore`. Den äldre filmen med 5 030 rutor hör till manus 5.

Grundriggen hämtas ur den sparade Hojdstudio.html. Renderaren läser också modellblad från characters/biroller, biroller/mesh.js och v5/tider.json. Klockan för dörrförsöket börjar i ruta 3787. Bilden i liggande format ersätts från 3614 till och med 4507. Övriga liggande bildpaket och hela ljudspåret kopieras. Mobilformatet har egen kamera och text. För sista omtaget ersattes endast de berörda grupperna av bilder i den stående exporten. En full omrendering använder samma källfiler.

## Bygg från projektroten

Mac med Helvetica, Node, Chromium för Playwright, Python 3 med NumPy och Pillow samt FFmpeg med VideoToolbox. Behåll mappen renders/kontroll6 med dess orörda referenser. MP4-filer och renders ingår inte i Git.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
cd produktion/04/v6/granskning
python3 text.py
node render.cjs prov 137 1753 2494 3656 3787 4249
node render.cjs film --wide
node render.cjs film
python3 -B bygg.py w p
python3 jamfor.py
python3 kontroll.py
```

Om den tillfälliga Node-katalogen har rensats, välj en lokal installation av Playwright med matchande Chromium. Kontrollverktygen använder de relativa länkarna i renders/kontroll6/efter. Råa granskningstumnaglar kan återskapas från renders/kontroll6 med `python3 inspect.py fore w p`, därefter `python3 inspect.py efter w p` och `python3 review.py`. Bildurval och ljudintervall finns i [Stickprov](Stickprov.txt).
