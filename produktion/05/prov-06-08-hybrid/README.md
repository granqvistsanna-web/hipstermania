# Balkongen · prov 06–08

[Se provet](Balkongen-hybrid-06-08.mp4) · [Jämför hår och hals](Emma.jpg) · [Hela hybridversionen](../helfilm-hybrid/Balkongen.html)

Utdraget är 21 sekunder, från 00:24 till 00:45. Den övre raden i jämförelsen visar det första hybridprovet. Den undre visar Toalettköns nacklinje och tröjan utan rem. Samma 504 bildrutor används i helfilmen. Läs [byggbeskrivningen](../helfilm-hybrid/README.md) för beroenden. För provet kan du köra följande i denna mapp med Playwright i NODE_PATH.

```sh
export D="$(mktemp -d /tmp/balkongprov.XXXXXXXX)"
node render.cjs film 6 7 8
printf "file '%s/film6.mp4'\nfile '%s/film7.mp4'\nfile '%s/film8.mp4'\n" "$D" "$D" "$D" > "$D/list.txt"
ffmpeg -f concat -safe 0 -i "$D/list.txt" -ss 24 -t 21 -i ../helfilm-v3/Hipstermania-Balkongen.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -movflags +faststart Balkongen-hybrid-06-08.mp4
```
