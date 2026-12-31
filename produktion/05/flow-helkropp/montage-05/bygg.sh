#!/bin/bash
set -eu
cd "$(dirname "$0")"
export D="${D:-$(mktemp -d /tmp/balkongen05.XXXXXX)}"
echo "$D"
export PYTHONDONTWRITEBYTECODE=1
python3 kontroll.py
python3 prepare.py F01 F02 F03 F05 F06 F07 F08 F09 F10 F11 Emma-lutning Emma-bloss Emma-paket Ingrid-mobil Ingrid-rokpaus
node render.cjs film
python3 montera.py
python3 utdrag.py
