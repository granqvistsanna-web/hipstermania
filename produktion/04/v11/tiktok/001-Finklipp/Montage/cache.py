"""Verifiera och läs bildlagren lokalt. Behåll originalen i projektet orörda."""
from contextlib import ExitStack
from pathlib import Path
import csv
import hashlib
import shutil
import tempfile
import zipfile

root = Path(tempfile.gettempdir()) / 'hipstermania-001-finklipp'
montage = Path(__file__).resolve().parent


def asset(name):
    return str(root / name)


def check(path, size, digest):
    return (path.is_file() and path.stat().st_size == size and
            hashlib.sha256(path.read_bytes()).hexdigest() == digest)


def prepare():
    root.mkdir(exist_ok=True, parents=True)
    with ExitStack() as stack:
        manifest = stack.enter_context((montage / 'lager.csv').open(encoding='utf-8-sig'))
        archive = None
        count = restored = 0
        for row in csv.DictReader(manifest, delimiter=';'):
            key, size, digest = row['Fil'], int(row['Byte']), row['SHA256']
            path = root / key
            assert root.resolve() in path.resolve().parents
            count += 1
            if check(path, size, digest):
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            if key.startswith('flow-001/'):
                stream = (montage / '../..' / key).open('rb')
            else:
                if archive is None:
                    archive = stack.enter_context(zipfile.ZipFile(montage / '../../tempo-001/Bildlager.zip'))
                stream = archive.open(key)
            with stream, tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
                tmp = Path(out.name)
                shutil.copyfileobj(stream, out)
            if not check(tmp, size, digest):
                tmp.unlink()
                raise ValueError(f'Källfilen skiljer sig från underlaget för finklippet: {key}')
            tmp.replace(path)
            restored += 1
    print(f'{count} källfiler verifierade, {restored} inlästa i {root}')


if __name__ == '__main__':
    prepare()
