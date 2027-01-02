set -eu
cd "$(dirname "$0")/.."
node kod/poser.cjs
for f in start/*.png; do sips -Z 900 "$f" --out "kontroll/$(basename "$f")" >/dev/null; done
