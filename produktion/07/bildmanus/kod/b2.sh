#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export VERSION=B2 PLATS=2 PYTHONDONTWRITEBYTECODE=1
python3 kod/bygg.py
node kod/atelje.cjs B2 ute vagnar
python3 kod/ute.py
PYTHONPATH=kod python3 -c "from manus import *;Path('kod/prov/repliker.json').write_text(json.dumps([t for t in track if t[-1]]))"
node kod/texter.cjs
python3 kod/provb2.py
python3 kod/bok.py
python3 kod/kollb2.py
