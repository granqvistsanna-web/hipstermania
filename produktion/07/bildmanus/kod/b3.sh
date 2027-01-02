#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export VERSION=B2 PLATS=2 VADER=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p kod/prov B3
python3 kod/bygg.py
node kod/atelje.cjs B2 ute vagnar
EXTERIOR=1 python3 kod/ute.py
if [ -z "${KUR:-}" ]; then node kod/atelje.cjs B2 gata; fi
PYTHONPATH=kod python3 -c "from manus import *;Path('kod/prov/repliker.json').write_text(json.dumps([t for t in track if t[-1]]))"
node kod/texter.cjs
if [ "${1:-}" = "lager" ]; then exit 0; fi
clang++ -O3 -std=c++17 -dynamiclib kod/vader.cpp -o kod/prov/vader.dylib
python3 kod/vader.py
VERSION=B3 python3 kod/bok.py
python3 kod/kollb3.py
