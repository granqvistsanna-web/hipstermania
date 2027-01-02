#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export VERSION=B2 SPEL=1 KUR=1 PLATS=2 VADER=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=kod
if [ "${1:-}" != "rollspel" ] && [ "${1:-}" != "underlag" ]; then
 sh kod/b3.sh lager
 mv kod/prov/kur/par.png kod/prov/kur/parstart.png
 EXTERIOR=1 ANKOMST=1 python3 kod/ute.py
 node kod/atelje.cjs resenar
 clang++ -O3 -std=c++17 -dynamiclib kod/vader.cpp -o kod/prov/vader.dylib
fi
python3 -c "from manus import *; Path('kod/prov/speldata.json').write_text(json.dumps([[a+60,b+60,n,r,t] for a,b,n,r,t in track]));Path('kod/prov/repliker.json').write_text(json.dumps([t for t in track if t[-1]]))"
node kod/texter.cjs
node kod/atelje.cjs spel ankomst
if [ "${1:-}" = "underlag" ]; then
 python3 kod/vader.py prov
 python3 kod/rollspel.py
else
 python3 kod/vader.py
 sh kod/hel-rollspel.sh
fi
VERSION=B5 python3 kod/bok.py
python3 kod/kollb4.py
