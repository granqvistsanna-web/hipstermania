#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
repo="$(cd ../../../../../.. && pwd)"
export NODE_PATH="$repo/node_modules:${NODE_PATH:-}"
if [ -f "$repo/renders/en-blick/node-path" ]; then
  export NODE_PATH="$(cat "$repo/renders/en-blick/node-path")/node_modules:$NODE_PATH"
fi
node -e 'require("playwright")'
python3 cache.py
python3 verifyHD.py
python3 slutljud.py
(cd tempo && node faces.cjs)
if [ "$#" -eq 0 ]; then
  python3 montera.py --allt
else
  python3 montera.py "$@"
fi
