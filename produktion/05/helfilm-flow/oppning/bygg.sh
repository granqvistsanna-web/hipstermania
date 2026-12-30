#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export DIALOG_002=v3 D=$(mktemp -d)
echo "Arbetsmapp $D"
if ! node -e "require('playwright')" 2>/dev/null; then
 for dir in /tmp/hip29 /tmp/hip411 "$HOME"/.npm/_npx/*; do
  if [[ -d "$dir/node_modules/playwright" ]] && NODE_PATH="$dir/node_modules" node -e "if (!require('fs').existsSync(require('playwright').chromium.executablePath())) process.exit(1)";then export NODE_PATH="$dir/node_modules";break;fi
 done
fi
cp spar.json "$D/tracks.json"
python3 flow_hd.py > "$D/prepare.log"
cp mun-v3.json "$D/mun.json"
python3 ../effekter/mix.py
python3 -B mix.py
python3 -B omtag.py
node v5.cjs film 1 2 3 4 5 7 8 9 > "$D/start.log" 2>&1 & a=$!
node v5.cjs film 6 10 11 12 13 14 > "$D/mitt.log" 2>&1 & b=$!
node v5.cjs film 15 16 17 18 19 20 21 22 23 24 25 26 27 > "$D/slut.log" 2>&1 & c=$!
wait "$a";wait "$b";wait "$c"
python3 export.py
