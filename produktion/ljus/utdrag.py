"""Kopiera bild från ljusversionen och behåll respektive utdrags ljudmix."""
from skugga import FF, PROD
from pathlib import Path
import tempfile
import subprocess as sp

src = PROD/'06/review-v10'
dst = PROD/'06/ljus-003/v10'
intervals = [('Djungeltrumman',79,403), ('Emma-11',1758,639), ('Anton',2926,710)]
if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as work:
        clip = Path(work)/'bild.mp4'
        for name, start, count in intervals:
            file = name+'.mp4'
            sp.run(FF+['-ss',f'{start/24:.9f}','-i',dst/'003-Lista.mp4','-map','0:v',
                       '-frames:v',str(count),'-c','copy',clip],check=True)
            sp.run(FF+['-i',clip,'-i',src/file,'-map','0:v','-map','1:a','-c','copy',
                       '-movie_timescale','48000','-movflags','+faststart',dst/file],check=True)
