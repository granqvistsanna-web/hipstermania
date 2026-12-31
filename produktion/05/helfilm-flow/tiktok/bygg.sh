#!/bin/bash
set -eu
cd "$(dirname "$0")"
export D="${D:-$(mktemp -d)}"
echo "Arbetsfiler i $D"
bash kamera.sh film 2 6 8 9 10 12 15
bash kamera.sh film 1 3 4 5 7 11 14 16 18 19 20 22 26 27
bash kamera.sh film 13 17 21 23 24 25
python3 export.py
