#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/../../../.."
d=produktion/04/v11/tiktok
export TIKTOK_WORK="${TIKTOK_WORK:-$PWD/renders/tiktok11}"
export PYTHONDONTWRITEBYTECODE=1
export NODE_PATH="$PWD/node_modules${NODE_PATH:+:$NODE_PATH}"
if [[ -f renders/en-blick/node-path ]]; then
    export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules:$NODE_PATH"
fi
mkdir -p "$TIKTOK_WORK"
node -e "require('playwright')"
python3 -B "$d/captions.py"
python3 -B "$d/mix.py"
WIDTH=1080 PAGES="${PAGES:-3}" node "$d/render.cjs" film
python3 -B "$d/finish.py"
python3 -B "$d/finish.py" Kortet Pakommen Telefonen Knackningarna Vara
node "$d/stills.cjs"
python3 -B "$d/qa.py"
python3 -B "$d/lugn.py"
python3 -B "$d/avsnitt.py"
