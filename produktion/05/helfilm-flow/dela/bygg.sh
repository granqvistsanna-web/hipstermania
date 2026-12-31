#!/bin/bash
# Fristående kopior av 002. Inget skrivs till katalogerna för tidigare omtag.
set -euo pipefail
cd "$(dirname "$0")"
unset RANGES FAST OMSLAG DUMP DUMP_FINAL
D=$(mktemp -d "${TMPDIR:-/tmp}/Balkongen-Dela.XXXXXXXX")
export D DIALOG_002=v3
echo "Arbetsmapp $D"
chromium_ready() {
  node -e "if (!require('node:fs').existsSync(require('playwright').chromium.executablePath())) process.exit(1)" 2>/dev/null
}
if ! chromium_ready; then
  for dir in /tmp/hip29 /tmp/hip411 "$HOME"/.npm/_npx/*; do
    if [[ -d "$dir/node_modules/playwright" ]] && NODE_PATH="$dir/node_modules" chromium_ready; then
      export NODE_PATH="$dir/node_modules"
      break
    fi
  done
  chromium_ready || { echo "Playwright med Chromium krävs." >&2; exit 1; }
fi
(
  cd ../oppning
  cp spar.json "$D/tracks.json"
  cp mun-v3.json "$D/mun.json"
  python3 -B flow_hd.py > "$D/prepare.log"
  python3 -B ../effekter/mix.py
  python3 -B mix.py
  python3 -B omtag.py
)
python3 -B klipp.py
python3 -B ljud.py
OMSLAG=1 node render.cjs still 77
if [[ "${1:-}" == "--prov" ]]; then
  node render.cjs still 72 118 303 550 1178 1913 2744 3305 3446 3518 3860 4017 4095
  echo "Provbilder, omslag och båda ljudmixarna finns i $D"
  exit 0
fi
nice -n 5 node render.cjs film 1 2 3 4 5 6 7 8 81 9 10 11 20 25 28 > "$D/start.log" 2>&1 & a=$!
nice -n 5 node render.cjs film 12 13 14 15 16 17 18 19 21 22 23 24 26 27 > "$D/slut.log" 2>&1 & b=$!
failed=0
wait "$a" || { tail -30 "$D/start.log" >&2; failed=1; }
wait "$b" || { tail -30 "$D/slut.log" >&2; failed=1; }
[[ "$failed" == 0 ]] || exit 1
python3 -B export.py --komprimera --leverera
cp "$D/77.jpg" ../../../002-TikTok-Dela-omslag.jpg
if [[ "${1:-}" == "--jamfor" ]]; then
  nice -n 8 node jamfor.cjs
fi
echo "Båda filmerna, svenska textfiler och omslag finns i produktion."
