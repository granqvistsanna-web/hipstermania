"""Bygg hela filmen med Samspels ljud. Kontrollera alla rutor före leverans."""
import json
from pathlib import Path
import subprocess as sp
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.argv.append('--tajt')
import export as film


def packets(path):
    return sp.check_output([
        'ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries',
        'packet=pts,duration,data_hash', '-show_data_hash', 'crc32', '-of', 'compact', path])


def stamp(n):
    seconds, ms = divmod(round(n * 1000 / 24), 1000)
    minutes, s = divmod(seconds, 60)
    return f'00:{minutes:02}:{s:02},{ms:03}'


def build():
    work = film.W.parent / 'samregi'
    source = here.parent / 'samspel/Toalettkon-samspel-9x16.mp4'
    if not source.exists():
        source = film.movie
    assert film.total == 5377
    video = work / 'film-0-5377.mp4'
    temp = work / 'Toalettkon-samregi-9x16.mp4'
    film.validate(video)
    sp.run(['ffmpeg', '-v', 'error', '-nostdin', '-xerror', '-y',
            '-i', video, '-i', source, '-map', '0:v:0', '-map', '1:a:0',
            '-c', 'copy', '-movie_timescale', '352800', '-movflags', '+faststart',
            '-metadata', 'title=Hipstermania • Toalettkön och Sejdeln • Samregi',
            '-metadata:s:a:0', 'language=swe', temp], check=True)
    film.validate(temp)
    assert packets(source) == packets(temp)
    film.soundcheck(temp)
    film.cues = json.loads(sp.check_output([
        'node', '-e', "console.log(JSON.stringify(require('./text.cjs')(require(process.argv[1]))))",
        film.W / 'text.json'], cwd=here))
    assert len(film.cues) == 90
    assert all(0 <= a < b <= film.total and (i == 0 or a >= film.cues[i-1][1])
               for i, (a, b, _) in enumerate(film.cues))
    film.D, film.W, film.movie = here, work, temp
    # Ge de närliggande scenvalen olika bilder och ingångar i handlingen.
    film.picks = [(n, label) for n, label in film.picks if n not in (916, 1775, 4001)]
    film.picks.extend([(244, 'Femtiofem kronor'), (753, 'Majas kille'),
                       (930, 'Fyra indieband'), (1769, 'Ingrid trycker'),
                       (1779, 'Gillamarkeringen borta'), (3880, 'Andra försöket'),
                       (4004, 'Nicken'), (4428, 'Vakten ser burkarna'),
                       (4445, 'Vaktens fråga'), (5140, 'Ut från Pustervik')])
    film.picks.sort()
    film.review()
    subtitles = ''.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{line}\n\n'
                        for i, (a,b,line) in enumerate(film.cues,1))
    (here/'Toalettkon-samregi.srt').write_text(subtitles)
    gallery = here / 'Scenbilder.html'
    text = gallery.read_text().replace('V10 · Tajt', 'V10 · Samregi')
    text = text.replace(film.mp3.name, '../tajt/' + film.mp3.name)
    gallery.write_text(text.replace('Lyssna på filmen</a>',
        'Lyssna på filmen</a> &nbsp; <a href="Toalettkon-samregi.srt">Svensk text</a>'))
    temp.replace(here / temp.name)
    print(temp.name, film.total, 'rutor, oförändrat stereoljud,', len(film.cues), 'texter')


if __name__ == '__main__':
    build()
