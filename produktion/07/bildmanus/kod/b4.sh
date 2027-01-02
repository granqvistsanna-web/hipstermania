#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export VERSION=B2 SPEL=1 PLATS=2 VADER=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=kod
if [ "${1:-}" != "cache" ]; then
 sh kod/b3.sh lager
 ANKOMST=1 EXTERIOR=1 python3 kod/ute.py
 cp kod/prov/gata.png kod/prov/start.png
 cp kod/prov/gatapar.png kod/prov/startpar.png
 node kod/atelje.cjs B2 gata
 mv kod/prov/gata.png kod/prov/infart.png
 mv kod/prov/start.png kod/prov/gata.png
 mv kod/prov/startpar.png kod/prov/gatapar.png
 clang++ -O3 -std=c++17 -dynamiclib kod/vader.cpp -o kod/prov/vader.dylib
fi
python3 -c "from manus import *; Path('kod/prov/speldata.json').write_text(json.dumps([[a+60,b+60,n,r,t] for a,b,n,r,t in track]))"
node kod/atelje.cjs spel ankomst
python3 kod/vader.py
VERSION=B4 python3 kod/bok.py
python3 kod/kollb4.py
