"""Korskontrollera exporten, replikernas första och sista rutor samt realtidsloggarna."""
from pathlib import Path
import csv
import hashlib
import json
import sys


def csv_rows(name):
    with (d / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=';'))


def playback(filename, count, rate):
    values = dict(row.split('=', 1) for row in (d / filename).read_text().splitlines() if '=' in row)
    assert values['progress'] == 'end', filename
    assert int(values['frame']) == count
    assert abs(float(values['out_time_us']) / 1e6 - count / 24) < .02
    assert values['dup_frames'] == values['drop_frames'] == '0'
    assert abs(float(values['speed'].strip(' x')) - rate) < .035
    return {'fil': filename, 'bildrutor': count, 'hastighet': rate, 'tappade': 0, 'dubblerade': 0}


d = Path(sys.argv[1]).resolve()
package = Path(__file__).resolve().parents[1]
metadata = json.loads((d / 'leverans.json').read_text())
for extension in ['mp4', 'srt']:
    file = package / ('001-Toalettkon.' + extension)
    assert hashlib.sha256(file.read_bytes()).hexdigest() == metadata['sha256'][extension]
lines = csv_rows('repliker.csv')
video = csv_rows('Textbild.csv')
voice = csv_rows('Stavelser.csv')
assert len(lines) == len(video) == len(voice) == 110
for n, (line, image, sound) in enumerate(zip(lines, video, voice), 1):
    assert line['Block'] == image['Block'] == sound['Nummer'] == str(n)
    assert line['Text'] == image['Text'] == sound['Text']
    assert line['In'] == image['In'] == sound['Tempo in']
    assert line['Ut'] == image['Ut (exkl.)'] == sound['Tempo ut']
    assert int(line['Sista bild']) - int(line['Första bild']) + 1 == int(image['Rutor'])
    assert int(image['Rader']) in (1, 2)
    assert float(image['Lägsta formöverensstämmelse']) > .93
    assert float(image['Lägsta täckning i bokstäverna']) > .98
    for side in ['Första', 'Sista']:
        assert float(sound[side + ' 125 ms mot slutmix']) > .995
assert lines[-1]['Text'] == 'Mm.'
edits = csv_rows('Skarvar.csv')
cuts = csv_rows('Ljudskarvar.csv')
assert {row['Film'] for row in edits if 'ljud' in row['Märkning']} == {row['Klipp i Tempo'] for row in cuts}
assert len(cuts) == 48 and max(float(row['Borttagen rösttopp dBFS']) for row in cuts) < -50
frames = [int(row['Ruta']) for row in edits]
assert frames == sorted(set(frames))
assert len(list(d.glob('K??.jpg'))) == (len(edits) + 6) // 7
logs = [playback('Hela/spelning.log', metadata['bildrutor'], 1),
        playback('visning-1.log', 48 * len(edits), 1),
        playback('visning-0.5.log', 48 * len(edits), .5)]
report = {'film_sha256': metadata['sha256']['mp4'], 'textblock': len(lines),
          'textade_bildrutor': sum(int(row['Rutor']) for row in video),
          'kontrollerade_replikkanter': 2 * len(lines), 'ljudskarvar': len(cuts),
          'hallpunkter': len(edits), 'teknisk_avkodning': logs}
text = json.dumps(report, indent=2, ensure_ascii=False)
(d / 'slutprov.json').write_text(text + '\n')
print(text)
