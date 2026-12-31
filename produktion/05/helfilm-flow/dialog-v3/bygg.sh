#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export DIALOG_002=v3
export D="${D:-$(mktemp -d)}"
echo "$D"
if ! node -e "require('playwright')" 2>/dev/null; then
 for dir in /tmp/hip29 /tmp/hip411 "$HOME"/.npm/_npx/*; do
  if [[ -d "$dir/node_modules/playwright" ]] && NODE_PATH="$dir/node_modules" node -e "if (!require('fs').existsSync(require('playwright').chromium.executablePath())) process.exit(1)";then export NODE_PATH="$dir/node_modules";break;fi
 done
fi
if [[ "${1:-}" != --resume ]]; then
 python3 ../polerad/prepare.py > "$D/prepare.log"
 python3 -B mix.py
fi
render(){
 node ../polerad/render.cjs film "$@" > "$D/$1.log" 2>&1
}
render 3 8 13 17 20 24 26 & a=$!
render 6 9 14 21 25 27 & b=$!
render 12 5 7 11 16 19 & c=$!
render 15 1 2 4 10 18 22 23 & e=$!
wait "$a";wait "$b";wait "$c";wait "$e"
python3 export.py
