#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in
  "") export CHARACTER_LOOK=paper ;;
  --no-character-texture) export CHARACTER_LOOK=clean ;;
  --polish) export CHARACTER_LOOK=polished ;;
  *) echo "Usage: bash build.sh [--no-character-texture | --polish]" >&2; exit 2 ;;
esac
repo="$(cd ../../../../../.. && pwd)"
export V3DIR="$(mktemp -d /tmp/hipsterv3.XXXXXX)"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export NODE_PATH="$repo/node_modules:${NODE_PATH:-}"
if [ -f "$repo/renders/en-blick/node-path" ]; then
  export NODE_PATH="$(cat "$repo/renders/en-blick/node-path")/node_modules:$NODE_PATH"
fi
echo "$V3DIR"
cp ../Regi/tempo/{faces.cjs,faces.json,ingrid.js} "$V3DIR/"
(cd "$V3DIR" && node faces.cjs --closed-smiles)
clang++ -O3 -ffast-math -std=c++17 -dynamiclib lighting.cpp -o "$V3DIR/light.dylib"
python3 render.py
python3 assemble.py
python3 compare.py
if [[ "$CHARACTER_LOOK" == paper ]]; then
  python3 reactions.py
fi
python3 review.py
python3 review-movement.py
