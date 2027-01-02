"""Läs inbäddade tajmingsexempel när den äldre helfilmen har arkiverats."""
import base64
import json
from functools import lru_cache


@lru_cache(None)
def examples(book):
    source = book.read_text(encoding='utf-8')
    data = source.split('<script id="data" type="application/json">', 1)[1].split('</script>', 1)[0]
    return json.loads(data)['media']


def archived(book, label, frame):
    for clip in examples(book):
        if clip['label'] == label and clip['first'] <= frame <= clip['last']:
            return clip
    raise FileNotFoundError(f'{label}, ruta {frame} saknas i {book}')


def photo_source(book, label, frame, cache):
    clip = archived(book, label, frame)
    movie = cache / f"scen-{clip['first']}.mp4"
    if not movie.exists():
        movie.write_bytes(base64.b64decode(clip['film']))
    return movie, frame - clip['first']
