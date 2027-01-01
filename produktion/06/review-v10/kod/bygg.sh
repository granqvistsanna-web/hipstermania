#!/bin/zsh
set -eu
cd "${0:A:h}"
work=$(mktemp -d /tmp/Lista003.XXXXXX)
echo "$work"
python3 -B manuscheck.py
node grafik.cjs "$work"
node sms.cjs "$work"
python3 -B ljud.py "$work"
python3 -B export.py "$work"
python3 -B glas.py "$work"
python3 -B kontroll.py "$work"
ffmpeg -v error -y -i "$work/t0.mp4" -i "$work/mix.wav" -t 3.291667 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart ../Intro.mp4
./utdrag.sh

python3 -B repliker.py "$work"
zsh omtag.sh
python3 -B regi.py
