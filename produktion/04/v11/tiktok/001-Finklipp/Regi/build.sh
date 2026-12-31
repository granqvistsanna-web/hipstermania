#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -e tempo/v0.mp4 ]; then unzip -noq ../Bildlager.zip; fi
repo="$(cd ../../../../../.. && pwd)"
export NODE_PATH="$repo/node_modules:${NODE_PATH:-}"
if [ -f "$repo/renders/en-blick/node-path" ]; then
  export NODE_PATH="$(cat "$repo/renders/en-blick/node-path")/node_modules:$NODE_PATH"
fi
python3 verifyHD.py
(cd tempo && node faces.cjs)
for pair in "60 1658" "1658 3367" "3367 4191" "4191 5324" "5324 5529"; do
  python3 exportTempo.py $pair
done
python3 assembleTempo.py
python3 verify.py
python3 checkTempo.py
python3 reviewTempo.py
bash gest.sh
python3 compare.py
python3 lookref.py film
