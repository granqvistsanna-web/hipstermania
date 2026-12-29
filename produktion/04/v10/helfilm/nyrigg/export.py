"""Lägg V10 Tajts ljudspår till nyrenderingen och kontrollera den färdiga filmen."""
from pathlib import Path
import subprocess as sp
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.argv.append('--tajt')
import export as v10


def audio_packets(path):
    return sp.check_output([
        'ffprobe', '-v', 'error', '-select_streams', 'a:0',
        '-show_entries', 'packet=pts,duration,data_hash', '-show_data_hash', 'crc32',
        '-of', 'compact', path])


def build():
    source = v10.movie
    work = v10.W.parent / 'nyrigg'
    assert v10.total == 5377
    video = work / f'film-0-{v10.total}.mp4'
    temp = work / 'master.mp4'
    v10.validate(video)
    sp.run(['ffmpeg', '-v', 'error', '-nostdin', '-xerror', '-y',
            '-i', video, '-i', source, '-map', '0:v:0', '-map', '1:a:0',
            '-c', 'copy', '-movie_timescale', '352800', '-movflags', '+faststart',
            '-metadata', 'title=Toalettkön och Sejdeln • Emma och Ingrid', temp], check=True)
    v10.validate(temp)
    assert audio_packets(source) == audio_packets(temp)
    v10.soundcheck(temp)
    v10.D, v10.W = here, work
    v10.movie = here / 'Toalettkon-nyrigg-9x16.mp4'
    temp.replace(v10.movie)
    v10.review()
    page = here / 'Scenbilder.html'
    html = page.read_text().replace('V10 · Tajt', 'V10 · Tajt · Nya riggar')
    html = html.replace(v10.mp3.name, '../tajt/' + v10.mp3.name)
    html = html.replace('Välj en bild för att se scenen.', 'Välj en scen och tryck på Jämför för att se före och efter.')
    page.write_text(html.replace('</html>', (here / 'jamfor.html').read_text() + '</html>'))
    print(v10.movie, len(v10.picks), 'scenbilder')


if __name__ == '__main__':
    build()
