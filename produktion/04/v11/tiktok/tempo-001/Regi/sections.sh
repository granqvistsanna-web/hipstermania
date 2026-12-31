set -eu
cd tempo
part(){
 ffmpeg -loglevel error -y -ss "$1" -i 001-TikTok-Tempo.mp4 -t "$2" -threads 3 -c:v libx264 -preset veryfast -crf 15 -c:a aac -b:a 224k -movflags +faststart "$3.mp4"
}
part 13.25 6 Skal
part 135.5 6.75 ICA-kort
part 127.75 28 Rekvisita
part 199.5 11.542 Sejdeln
ffmpeg -v error -y -ss 137.5 -i 001-TikTok-Tempo.mp4 -frames:v 1 -vf 'crop=1080:700:0:550' ICA-kort.png
