import sys
from src import cv, np, e, cache, v2
from look import frame, silhouettes
import time

v = cv.VideoCapture(str(v2))
thumbs = []
for j in map(int, sys.argv[1:]):
    q = e.dest(j)
    start = time.monotonic()
    z = frame(q)
    v.set(1, q)
    ok, src = v.read()
    assert ok
    print(
        j,
        round(time.monotonic() - start, 3),
        [
            (k[0], [(h[0], *[round(float(a), 1) for a in h[1:4]]) for h in k[-1]])
            for k in silhouettes
        ],
        flush=True,
    )
    cv.imwrite(str(cache / f"j{j}.jpg"), z, [1, 96])
    thumbs.append(cv.resize(np.hstack((src, z)), (450, 400), interpolation=cv.INTER_AREA))
while len(thumbs) % 3:
    thumbs.append(thumbs[-1])
cv.imwrite(
    str(cache / "check.jpg"),
    np.vstack([np.hstack(thumbs[i : i + 3]) for i in range(0, len(thumbs), 3)]),
    [1, 95],
)
