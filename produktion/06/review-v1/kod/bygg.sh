#!/bin/zsh
set -eu
cd "${0:A:h}"
work=$(mktemp -d /tmp/Lista003.XXXXXX)
echo "$work"
node grafik.cjs "$work"
python3 -B ljud.py "$work"
python3 -B export.py "$work"
python3 -B glas.py "$work"
python3 -B kontroll.py "$work"
