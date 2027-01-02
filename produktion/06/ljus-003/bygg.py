"""Bygg en separat ljusversion av 003, med klippningens ljudström och texttider."""
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

base = Path(__file__).resolve().parent
version = sys.argv[1] if len(sys.argv)>1 else 'v10'
if version not in ('v9','v10'):
    sys.exit('Välj v9 eller v10.')
out = base if version=='v9' else base/version
src = base.parent / ('review-'+version)
code = src / 'kod'
sys.path[:0] = [str(code), str(base.parents[1])]
if __name__ == '__main__':
    from characterlook import polish
    if not polish:
        sys.exit('Denna jämförelse kräver CHARACTER_LOOK=polished.')
    if not (src / '003-Lista.mp4').is_file():
        sys.exit(f'Bygg {src}/kod/bygg.sh först för originalljudet.')
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='Publik-ljus-') as work:
        # Produktionsmodulerna läser arbetskatalogen från första argumentet.
        sys.argv[1:] = [work]
        for tool, name in [('node','grafik.cjs'), ('node','sms.cjs'), (sys.executable,'ljud.py')]:
            subprocess.run([tool, name, work], cwd=code, check=True)
        import export
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(partial(export.build, polish=polish), range(len(export.shots))))
        for track in ('c','t'):
            export.join(track, out, src / '003-Lista.mp4')
        shutil.copyfile(src / '003-Lista.srt', out / '003-Lista.srt')
