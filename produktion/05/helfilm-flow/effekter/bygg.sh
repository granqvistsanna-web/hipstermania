#!/bin/bash
# Återanvänd v3:s arbetsmapp utan att skriva i den.
set -euo pipefail
orig=$(cd "${1:?Ange sökväg till arbetsmappen från dialog-v3/bygg.sh}" && pwd)
cd "$(dirname "$0")"
export D=$(mktemp -d)
echo "Ny arbetsmapp $D"
ln -s "$orig" "$D/original"
for file in "$orig"/*.rgba "$orig"/{mun,tracks}.json;do ln -s "$file" "$D/";done
if ! node -e "require('playwright')" 2>/dev/null; then
 for dir in /tmp/hip29 /tmp/hip411 "$HOME"/.npm/_npx/*;do
  if [[ -d "$dir/node_modules/playwright" ]] && NODE_PATH="$dir/node_modules" node -e "if (!require('fs').existsSync(require('playwright').chromium.executablePath())) process.exit(1)";then export NODE_PATH="$dir/node_modules";break;fi
 done
fi
python3 mix.py
export RANGES="$(cat delar.json)"
for group in "2 4 5 6" "8 9 11 12" "14 15 17 18" "19 20 21 22" "23 24 25 26 27";do
 node render.cjs film $group
done
bash prov.sh
python3 export.py
