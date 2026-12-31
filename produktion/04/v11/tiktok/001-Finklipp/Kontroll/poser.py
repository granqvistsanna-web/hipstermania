"""Spara en bildrutelogg till skarvkontrollen. Läs den även efter att cachen har städats."""
from pathlib import Path
import gzip
import json


def read_poses(out):
    from cache import root
    from typotempo import N, timeline
    master = Path(__file__).resolve().parent / 'Master'
    saved = master / 'poser.json.gz'
    delivery = out / 'leverans.json'
    if saved.is_file() and delivery.is_file() and (master / 'leverans.json').is_file():
        reference = json.loads((master / 'leverans.json').read_text())
        if json.loads(delivery.read_text())['sha256']['mp4'] == reference['sha256']['mp4']:
            with gzip.open(saved, 'rt') as f:
                rows = json.load(f)
            assert [q for q, _, _ in rows] == list(range(48, N))
            return rows
    rows = sorted(row for f in (root / 'tagningar').glob('v*.json')
                  for row in json.loads(f.read_bytes()))
    if [q for q, _, _ in rows] != list(range(48, N)):
        raise ValueError('Saknar renderingslogg. Bygg filmen med bash Montage/build.sh.')
    assert all(timeline[q] == j for q, j, _ in rows)
    buffer = json.dumps(rows, separators=(',', ':')).encode()
    (out / 'poser.json.gz').write_bytes(gzip.compress(buffer, mtime=0))
    return rows
