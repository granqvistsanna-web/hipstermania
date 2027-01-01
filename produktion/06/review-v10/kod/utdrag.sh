#!/bin/zsh
set -eu
cd "${0:A:h}/.."
# Both selections start on the first frame of an independently encoded shot.
utdrag() {
  ffmpeg -v error -y -ss "$1" -i 003-Lista.mp4 -t "$2" -map 0:v -map 0:a -frames:v "$5" -c:v copy -af "afade=t=in:st=0:d=0.07,afade=t=out:st=$3:d=0.14" -c:a aac -b:a 256k -movflags +faststart "$4.mp4"
}
utdrag 3.291667 16.791666 16.65 Djungeltrumman 403
utdrag 121.916667 29.583333 29.44 Anton 710
utdrag 73.25 26.625 26.48 Emma-11 639
