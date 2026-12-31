#!/bin/bash
set -eu
cd "$(dirname "$0")"
export D="${D:-$(mktemp -d)}" FLOW=1 EMMA=ny KONTAKT=ja SKARP=ja
mkdir -p "$D/slut"
echo "Arbetsfiler i $D"
node frilagg.cjs F01 F02 F03 F06 F07 F08 F10 F11
syncfilm=../ljud/emma-002/synk.cjs
# Två längre repliker flyttar utpunkterna men övriga scener behåller sina källtider.
node "$syncfilm" film 2 6
node "$syncfilm" film 1 3 5 7 8 9 10 12 13 14 15 16 17 18 21 22 23 24
D="$D/slut" SKIFT=ja node "$syncfilm" film 21 22
python3 skarpt.py
if [ -f kontakt/Fyra-utdrag.mp4 ]; then bash jamfor-hander.sh; fi
