#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export D="$(mktemp -d /tmp/balkongen-5c.XXXXXXXX)"
export PYTHONPATH="..:${PYTHONPATH:-}" PYTHONDONTWRITEBYTECODE=1
df -h . "$D"
python3 plan.py
SLUT=johan node ../render.cjs film
python3 montera.py
mkdir -p granskning
python3 qa.py | tee granskning/export.txt
python3 mat.py | tee granskning/synk.txt
node kontroll.cjs | tee granskning/spelare.txt
node granska.cjs | tee granskning/uppspelning.jsonl
if [[ "$D" == /tmp/balkongen-5c.* ]]; then
 for item in "$D"/film[0-9]*.mp4 "$D"/data[0-9]*.json "$D"/{fore.mp4,efter.mp4,list.txt,proof.jpg,clean.npy,player.jpg,player-sub.jpg}; do unlink "$item"; done
 rmdir "$D"
fi
