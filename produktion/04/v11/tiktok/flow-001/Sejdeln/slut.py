"""Sejdeln i 001 v9. Bara ansikten och undertexter rör sig i den godkända stillbilden."""
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile

import cv2 as cv
import numpy as np

here = Path(__file__).resolve().parent
prod = here.parents[4]
stage = here.parents[1] / "tempo-001"
rig = stage / "Regi"
sys.path[:0] = [str(stage / "Ljus-v3"), str(rig)]
from expressions import draw, ease

os.chdir(rig)
import typotempo as text

start, black = text.dest(5324), text.dest(5517)
assert (start, black, text.N) == (4918, 5053, 5065)
source = prod / "001-TikTok-Tempo-v5-polerad.mp4"
target = prod / "001-TikTok-Tempo-v9-polerad.mp4"
cv.setNumThreads(1)


def emma(path, q, pose, mouth):
    # Två matta underlag ger täckningsgrad även för de tunnaste linjerna i bågarna.
    def paint(value):
        im = np.full((420, 480, 3), value, np.uint8)
        draw(im, q, pose, mouth, 240, 170, 3, 0, 1)
        return im.astype('float32')

    dark = paint(0)
    alpha = np.clip(255 - (paint(255) - dark).mean(2), 0, 255)
    rgb = dark * 255 / np.maximum(1, alpha[:, :, None])
    assert cv.imwrite(str(path), np.clip(np.dstack((rgb, alpha)), 0, 255).astype('uint8'))


def faces(d, still=False):
    ingrid = json.loads((rig / 'tempo/faces.json').read_text())
    if still:
        emma(d / 'emma0.png', 5010, (.94, -.46, 0, 4), (0, 5, 0, 0))
        rows = [ingrid[5468]]
    else:
        times = json.loads((rig / 'full/time.json').read_text())
        lips = {round(i, 4): (who, m) for i, who, m in json.loads((rig / 'frames/lips.json').read_text())}
        rows = []
        for q in range(start, black):
            j = text.timeline[q]
            speaker, shape = lips[round(times[j][0], 4)]
            mouth = shape if speaker == 'E' and shape else (0, 5, 0, 0)
            # Emma ser först på glaset och möter sedan Ingrids blick.
            up = ease(q, 4931, 4943)
            blink = ease(q, 5022, 5026) * (1 - ease(q, 5027, 5030))
            pose = (.32 + .62*up, 1.25 - 1.71*up, blink, .6 + 4*up)
            emma(d / f'emma{q-start}.png', q, pose, mouth)
            # Utjämna Ingrids blick över hoppet i källtiden. Håll munnen sluten på ”Mm”.
            p = ingrid[j].copy()
            if 4934 <= q <= 4946:
                u = ease(q, 4934, 4946)
                for k in ('look', 'down', 'brow', 'intent', 'eyes', 'offsetLid'):
                    p[k] = (1-u)*ingrid[text.timeline[4934]][k] + u*ingrid[text.timeline[4946]][k]
            rows.append(p)
    (d / 'faces.json').write_text(json.dumps(rows))


def render(d):
    faces(d)
    sp.run(['node', here / 'still.cjs', '--sequence', d], check=True)
    boxes = json.loads((d / 'boxes.json').read_text())
    still = cv.imread(str(here / 'Sejdeln-v9.png'))
    assert still.shape == (1920, 1080, 3)
    cmd = 'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset medium -threads 4 -crf 12 -tune animation -g 135 -video_track_timescale 24000'.split()
    with sp.Popen(cmd + [d / 'end.mp4'], stdin=sp.PIPE) as encoder:
        for q in range(start, text.N):
            im = np.zeros_like(still)
            if q < black:
                im[:] = still
                pair = cv.imread(str(d / f'pair{q-start}.png'))
                assert pair.shape == (240, 480, 3)
                for (x, y), tile in zip(boxes, np.hsplit(pair, 2)):
                    roi = im[y:y+240, x:x+240]
                    border = cv.absdiff(roi, tile)
                    border[16:-16, 16:-16] = 0
                    assert border.max() <= 1, (q, x, y)
                    # Ingen rörelse utanför riggarna, inte heller i håret eller handen.
                    roi[16:-16, 16:-16] = tile[16:-16, 16:-16]
                text.title(im, q)
            encoder.stdin.write(memoryview(im))
        encoder.stdin.close()
        assert encoder.wait() == 0


def ff(*args):
    sp.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


def packet_hash(path, stream):
    return sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:'+stream,
                            '-c', 'copy', '-f', 'hash', '-'])


def assemble(d):
    # Klippet till Sejdeln är en nyckelbild i v5. Kopiera allt före klippet.
    ff('-i', source, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames',
       str(start), '-reset_timestamps', '1', d / 'src%d.mp4')
    count = sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=nb_frames',
                             '-of', 'csv=p=0', d / 'src0.mp4'])
    assert int(count) == start
    (d / 'list.txt').write_text(f"file 'src0.mp4'\nduration {start/24:.9f}\nfile 'end.mp4'\n")
    movie = d / target.name
    ff('-f', 'concat', '-safe', '1', '-i', d / 'list.txt', '-i', source,
       '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart',
       '-video_track_timescale', '24000', movie)
    assert packet_hash(movie, 'a') == packet_hash(source, 'a')
    stamps = sp.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries',
                              'packet=pts', '-of', 'csv=p=0', movie])
    assert sorted(map(int, stamps.split())) == list(range(0, text.N * 1000, 1000))
    preview = d / '001-Sejdeln-v9.mp4'
    ff('-ss', str(start/24), '-i', movie, '-map', '0:v', '-map', '0:a', '-c:v', 'copy',
       '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', preview)
    return movie, preview


def publish(movie, preview):
    files = [(movie, target), (preview, here / preview.name),
             (source.with_suffix('.srt'), target.with_suffix('.srt'))]
    if any(dst.exists() for _, dst in files):
        sys.exit(f'Utgåvan finns redan. Nytt bygge finns i {movie.parent}')
    for src, dst in files:
        shutil.copyfile(src, dst)
    print(target)


if __name__ == '__main__':
    if sys.argv[1:2] == ['--still']:
        faces(Path(sys.argv[2]), still=True)
    else:
        d = Path(tempfile.mkdtemp(prefix='hip-001-v9-'))
        print(d, flush=True)
        render(d)
        movie, preview = assemble(d)
        if "--publish" in sys.argv:
            publish(movie, preview)
