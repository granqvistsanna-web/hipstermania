#!/bin/zsh
set -eu
cd "${0:A:h}"
work=$(mktemp -d /tmp/Lista003.XXXXXX)
echo "$work"
node grafik.cjs "$work"
node sms.cjs "$work"
python3 -B ljud.py "$work"
python3 -B export.py "$work"
python3 -B glas.py "$work"
python3 -B kontroll.py "$work"
ffmpeg -v error -y -ss 48.75 -i ../003-Lista.mp4 -t 12.791667 -frames:v 307 -c:v copy -af 'afade=t=in:st=0:d=0.1,afade=t=out:st=12.4:d=0.32' -c:a aac -b:a 256k -movflags +faststart ../Pekgest-0055.mp4
ffmpeg -v error -y -i "$work/t0.mp4" -i "$work/mix.wav" -t 3.291667 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart ../Intro.mp4
