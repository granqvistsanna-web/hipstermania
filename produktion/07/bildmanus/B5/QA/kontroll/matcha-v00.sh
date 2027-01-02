set -eu
cd "$(dirname "$0")/.."
for name in del0 nara del2 Kostymbyxorna-B5-Flow; do
 ffmpeg -v error -threads 3 -i "kallor/v00/$name.mp4" -an -map 0:v -f framecrc - | awk -F, '/^0,/ {print $NF}' > "kontroll/$name.crc"
done
cat kontroll/del0.crc kontroll/nara.crc kontroll/del2.crc | cmp - kontroll/Kostymbyxorna-B5-Flow.crc
wc -l kontroll/*.crc
