#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export D="${D:-$(mktemp -d)}"
mkdir -p "$D"
echo "Arbetsfiler i $D"
if ! node -e "require('playwright')" 2>/dev/null; then
 for dir in /tmp/hip29 /tmp/hip411 "$HOME"/.npm/_npx/*; do
  if [[ -d "$dir/node_modules/playwright" ]] && NODE_PATH="$dir/node_modules" node -e "if (!require('fs').existsSync(require('playwright').chromium.executablePath())) process.exit(1)";then export NODE_PATH="$dir/node_modules";break;fi
 done
fi
if [[ "${1:-}" != --resume ]]; then python3 prepare.py; fi
if [[ "${2:-}" != --export ]]; then
 node render.cjs film 1 4 7 11 15 21 24 >"$D/a.log" & a=$!
 node render.cjs film 2 5 8 12 16 19 23 >"$D/b.log" & b=$!
 node render.cjs film 3 9 13 17 20 25 27 >"$D/c.log" & c=$!
 node render.cjs film 6 10 14 18 22 26 >"$D/d.log" & e=$!
 wait "$a";wait "$b";wait "$c";wait "$e"
fi
python3 export.py
python3 kontroll.py
python3 synk.py
mkdir -p granskning
cp "$D"/efter-?.jpg "$D"/efter-skarvar.mp4 granskning/
