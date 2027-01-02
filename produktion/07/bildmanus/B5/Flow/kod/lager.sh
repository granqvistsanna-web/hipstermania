#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export VERSION=B2 SPEL=1 KUR=1 PLATS=2 VADER=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=../../kod
unset EXTERIOR CHARACTER_LOOK
mkdir -p lager start slut kontroll
# Kör bara B5:s befintliga figurrenderare. actor använder originalriggen
# till käkspårningen och returnerar lagret utan ansiktsdrag.
python3 - <<'PY'
from pathlib import Path
out=Path('lager').resolve()
import bygg
for n,e,name in [(1,True,'Emma'),(3,False,'Bloss'),(5,False,'Ingrid')]:
    layer,x,y,z=bygg.actor(n,e)
    print(name,x,y,z)
    assert bygg.cv.imwrite(str(out/(name+'.png')),layer)
PY
