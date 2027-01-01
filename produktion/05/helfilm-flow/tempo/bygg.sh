#!/bin/bash
# Hela Tempo 8 med den godkända dialogen. Tidigare exporter lämnas kvar.
set -euo pipefail
cd "$(dirname "$0")"
unset RANGES FAST OMSLAG DUMP DUMP_FINAL
export CHARACTER_LOOK=paper
case "${1:-}" in
  --no-character-texture) export CHARACTER_LOOK=clean ;;
  --polish) export CHARACTER_LOOK=polished ;;
  --recept) unset D; python3 -B recept.py; exec python3 -B spelbok.py ;;
  --prov|"") ;;
  *) echo "Använd bygg.sh [--prov|--recept|--no-character-texture|--polish]" >&2; exit 2 ;;
esac
D=$(mktemp -d "${TMPDIR:-/tmp}/Balkongen-Tempo.XXXXXXXX")
export D DIALOG_002=v3
echo "Arbetsmapp $D"
chromium_ready() {
  node -e "if (!require('node:fs').existsSync(require('playwright').chromium.executablePath())) process.exit(1)" 2>/dev/null
}
if ! chromium_ready; then
  project_node=""
  if [[ -f ../../../../renders/en-blick/node-path ]]; then
    project_node=$(cat ../../../../renders/en-blick/node-path)
  fi
  for dir in "$project_node" /tmp/hip29 /tmp/hip411 "$HOME"/.npm/_npx/*; do
    [[ -n "$dir" ]] || continue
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
(
  cd ../dela
  python3 -B klipp.py
  python3 -B ljud.py
)
python3 -B schema.py > "$D/schema.txt"
python3 -B kanter.py
python3 -B hallspar.py
node hallrigg.cjs
if [[ "$CHARACTER_LOOK" != paper ]]; then
  python3 -B figurer.py
fi
node hallprov.cjs
python3 -B mix.py
OMSLAG=1 node render.cjs still 77
mv "$D/77.jpg" "$D/Omslag.jpg"
if [[ "${1:-}" == "--prov" ]]; then
  node render.cjs still 77 165 243 281 290 435 611 754 977 1188 1232 1260 1445 1467 1506 1595 1661 1872 1907 1924 2047 2245 2466 2735 2786 2876 2908 2998 3148 3162 3170 3241 3263 3304 3313 3322 3331 3337 3456 3565 3572 3575 3584 3592 3744 3815 3886 4002 4018 4026 4033 4065 4083 4095
  echo "Provbilder, klipplista, ljudmix och SRT finns i $D"
  exit 0
fi
nice -n 6 node render.cjs film 1 2 3 4 5 6 61 62 7 8 81 9 10 11 12 > "$D/start.log" 2>&1 & a=$!
nice -n 6 node render.cjs film 121 13 14 15 151 16 17 18 19 20 21 22 23 24 25 26 27 28 > "$D/slut.log" 2>&1 & b=$!
failed=0
wait "$a" || { tail -30 "$D/start.log" >&2; failed=1; }
wait "$b" || { tail -30 "$D/slut.log" >&2; failed=1; }
[[ "$failed" == 0 ]] || exit 1
python3 -B leverera.py --leverera
if [[ "$CHARACTER_LOOK" == paper ]]; then
  python3 -B kontroll.py
  cp "$D/Omslag.jpg" Omslag.jpg
  cp "$D/F12-Hallen-omtag.mp4" hallen-flow/
else
  python3 -B fargprov.py
fi
echo "Hela 002 och svensk text finns i produktion."
