#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export D="$(mktemp -d "${TMPDIR:-/tmp}/balkongen-fl.XXXXXXXX")"
echo "Mellanfiler i $D"
if [[ -z "${NODE_PATH:-}" && -d /tmp/hip411/node_modules/playwright ]]; then
 export NODE_PATH=/tmp/hip411/node_modules
fi
unset SLUT
export INGRID=original EMMA=original
if [[ "${1:-}" = "--emma" ]]; then export INGRID=ny EMMA=ny; shift; fi
if [[ "${1:-}" = "--ingrid" ]]; then export INGRID=ny; shift; fi
node -e 'require("playwright")'
if [[ "${1:-}" = "--frilagg" ]]; then
 node frilagg.cjs Emma-paket Emma-bloss Emma-lutning Ingrid-rokpaus Ingrid-mobil
 python3 spar.py
fi
python3 klipp.py original
node render.cjs film 2 3 5 6 8 9 12 14 15 18
if [[ "$EMMA" = ny ]]; then
 python3 Emma.py
 python3 kontroll.py emma/Balkongen-Emma-Ingrid.mp4
elif [[ "$INGRID" = ny ]]; then
 python3 Ingrid.py prov jamforelse hel
 python3 kontroll.py ingrid/finputs/Balkongen-Ingrid.mp4
else
 python3 klipp.py film jamfor
 python3 kontroll.py
fi
