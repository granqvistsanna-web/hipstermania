#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
film=001-Toalettkon.mp4
ut=Kontroll/Ny-kontroll
mkdir -p "$ut"
(cd Montage && python3 cache.py && python3 slutljud.py)
python3 Kontroll/leverans.py "$film" Montage/tempo/Toalettkon.m4a "$ut"
python3 Kontroll/roster.py "$film" "$ut"
python3 Kontroll/textbild.py "$film" "$ut"
python3 Kontroll/rorelse.py "$ut"
bash Kontroll/spela.sh "$film" "$ut/Hela"
python3 -u Kontroll/skarvar.py "$film" "$ut"
python3 Kontroll/slutprov.py "$ut"
