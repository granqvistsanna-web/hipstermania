"""Tyst jämförelse. V2 till vänster, v3 till höger."""

from src import np, cache, v2, here, prod
import subprocess as sp

targets = [(0, 48), (390, 535), (2201, 2250), (3576, 3624), (4832, 5040)]
new = prod / "001-TikTok-Tempo-v3.mp4"
file = here / "001-Ljus-v2-v3.mp4"
args = "ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1440x1280 -r 24 -i - -an -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -movflags +faststart".split()
with sp.Popen(args + [str(cache / file.name)], stdin=sp.PIPE) as p:
    for a, b in targets:
        readers = []
        for fn in (v2, new):
            r = sp.Popen(
                [
                    "ffmpeg",
                    "-loglevel",
                    "error",
                    "-ss",
                    str(a / 24),
                    "-i",
                    str(fn),
                    "-an",
                    "-frames:v",
                    str(b - a),
                    "-vf",
                    "scale=720:1280:flags=lanczos",
                    "-pix_fmt",
                    "bgr24",
                    "-f",
                    "rawvideo",
                    "-",
                ],
                stdout=sp.PIPE,
            )
            readers.append(r)
        for q in range(a, b):
            imgs = [
                np.frombuffer(r.stdout.read(720 * 1280 * 3), dtype="uint8").reshape((1280, 720, 3))
                for r in readers
            ]
            p.stdin.write(memoryview(np.hstack(imgs)))
        for r in readers:
            assert r.wait() == 0
    p.stdin.close()
    assert p.wait() == 0
import shutil

shutil.copyfile(cache / file.name, file)
