"""Bygg Samspel från den befintliga V10 Tajt och ett nytt bildspår från ruta 3812."""
from pathlib import Path
import json
import subprocess as sp

D = Path(__file__).resolve().parent
W = D.parents[4] / 'renders/samspel10'
source = D.parent / 'tajt/Toalettkon-v10-tajt-9x16.mp4'
movie = D / 'Toalettkon-samspel-9x16.mp4'
scene = D / 'Dorren-och-vakten.mp4'
start, end = 3812, 5377


def ff(*args):
    sp.run(['ffmpeg', '-v', 'error', '-nostdin', '-xerror', '-y', *args], check=True)


def packets(path, stream='v'):
    return json.loads(sp.check_output([
        'ffprobe', '-v', 'error', '-select_streams', stream,
        '-show_entries', 'packet=pts,dts,duration,data_hash,flags', '-show_data_hash', 'crc32',
        '-of', 'json', path]))['packets']


def build():
    tail = W / f'film-{start}-{end}.mp4'
    original = packets(source)
    assert len(original) == end and original[start]['pts'] == start*512
    assert 'K' in original[start]['flags']
    assert len(packets(tail)) == end-start
    ff('-i', source, '-map', '0:v', '-frames:v', str(start), '-c', 'copy', W/'start.mp4')
    playlist = W/'lista.txt'
    playlist.write_text(f'file start.mp4\nduration {start/24:.9f}\nfile {tail.name}\n')
    temp = W/movie.name
    ff('-f', 'concat', '-auto_convert', '0', '-i', playlist, '-i', source,
       '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movie_timescale', '352800',
       '-metadata', 'title=Toalettkön och Sejdeln • Samspel', '-movflags', '+faststart', temp)
    video = packets(temp)
    assert sorted(p['pts'] for p in video) == list(range(0, end*512, 512))
    assert video[:start] == original[:start]
    assert [p['data_hash'] for p in video[start:]] == [p['data_hash'] for p in packets(tail)]
    assert packets(source, 'a') == packets(temp, 'a')
    ff('-i', temp, '-f', 'null', '-')
    temp.replace(movie)
    # Från Emmas "Jag hör ingenting" till svartbilden efter vaktens sista replik.
    temp = W/scene.name
    ff('-ss', str(3890/24), '-i', movie, '-t', str((5120-3890)/24),
       '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast',
       '-crf', '17', '-threads', '4', '-c:a', 'aac', '-b:a', '224k',
       '-metadata', 'title=Dörren och vakten', '-movflags', '+faststart', temp)
    assert len(packets(temp)) == 1230
    temp.replace(scene)
    print('5377 rutor, oförändrat ljud, 1230 rutor i utdraget.')


if __name__ == '__main__':
    build()
