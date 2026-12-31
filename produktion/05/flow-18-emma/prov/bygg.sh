#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if ! node -e "require('playwright')" 2>/dev/null; then
 export NODE_PATH="/tmp/hip411/node_modules:$(cat ../../../../renders/en-blick/node-path)/node_modules:${NODE_PATH:-}"
fi
export D="$(mktemp -d /tmp/Emma18.XXXXXXXX)"
echo "$D"
node frilagg.cjs
node bygg.cjs
bash film.sh
