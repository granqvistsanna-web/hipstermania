"""Normal and half-rate motion review around the grips, the door and the final cut."""

import subprocess as sp
from src import cv, cache
from render import cuts

points = [344, 383, 414, 1416, 2224, 2640, 3603, 3659, 4450, 4918, 5012, 5034]


def reel():
    for rate in [24, 12]:
        cmd = (
            f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r {rate} -i - -vf scale=540:960 -an -crf 15 -preset veryfast -threads 2".split()
            + [str(cache / f"check{rate}.mp4")]
        )
        p = sp.Popen(cmd, stdin=sp.PIPE)
        for q in points:
            a = None
            for k in range(q - 10, q + 12):
                u = max(i for i in cuts if i <= k)
                if a != u:
                    a = u
                    cap = cv.VideoCapture(str(cache / f"p{a}.mp4"))
                    cap.set(1, k - u)
                ok, im = cap.read()
                assert ok
                p.stdin.write(memoryview(im))
        p.stdin.close()
        assert p.wait() == 0


jobs = []
reel()
for r in [24, 12]:
    jobs.append(
        sp.Popen(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-xerror",
                "-readrate",
                "1",
                "-i",
                str(cache / f"check{r}.mp4"),
                "-vf",
                "select='eq(mod(n,22),4)+eq(mod(n,22),10)+eq(mod(n,22),16)',scale=162:288,tile=6x6",
                "-frames:v",
                "1",
                str(cache / f"normal{r}.png"),
            ]
        )
    )
for p in jobs:
    assert p.wait() == 0
