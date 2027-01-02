Aktuell version är [B5 med manus 13](../B5/README.md). Kör `sh kod/b5.sh` från bildmanusmappen. Nedan beskrivs de äldre proven.

# Kostymbyxorna / stillbilder och tysta textprov

Kör från produktion/07/bildmanus i projektets lokala miljö. Skripten använder Node, projektets tidigare ansiktsriggar och vagn, Canvas, Python, Pillow, OpenCV, ReportLab, ffmpeg och Poppler. För kontroll i Chrome används Playwright. Mellanfiler skapas i kod/prov.

```sh
export PYTHONDONTWRITEBYTECODE=1
PLATS=2 python3 kod/bygg.py
PLATS=3 python3 kod/bygg.py
python3 kod/bygg.py alternativ
python3 kod/val.py
python3 kod/bok.py
python3 kod/blad.py
VERSION=B python3 kod/textprov.py
VERSION=C python3 kod/textprov.py
sh kod/jamfor.sh
python3 kod/kontroll.py
node kod/prova.cjs
```

B använder rutor och C använder rutor-C. B och C använder identisk klipplista i manus.py. HTML och båda PDF-filerna går till sista ordet vid 2:13,4. Videorna innehåller sedan tolv svarta bildrutor. SRT-filen passar båda filmerna och har samma text som de inbrända textkorten, utan talaretiketter.

Utgångspunkter är manus-v12.txt och Bildmanus-v2.md med senare beslut om jackor, slopade halsdukar, tygpåsar och nålmärke enligt Karaktarsblad.jpg. Inget ljud eller någon figuranimation ingår. Ruta 10 visar blinkningens ögonblick som stillbild.
