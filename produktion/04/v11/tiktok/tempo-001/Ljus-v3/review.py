"""Decode the v3 sections in parallel with the render, cross-check them against the exact v2 frame."""

from src import cv, np, cache, v2, typ
from render import cuts
import time, subprocess as sp, json


def video(fn, q, n):
    args = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-xerror",
        "-threads",
        "2",
        "-ss",
        f"{q / 24:.9f}",
        "-i",
        str(fn),
        "-an",
        "-frames:v",
        str(n),
        "-filter_threads",
        "1",
        "-vf",
        "scale=270:480:flags=area",
        "-pix_fmt",
        "bgr24",
        "-f",
        "rawvideo",
        "-",
    ]
    return sp.Popen(args, stdout=sp.PIPE)


def grab(p):
    return np.frombuffer(p.stdout.read(270 * 480 * 3), dtype="uint8").reshape((480, 270, 3))


def check(a, b):
    v = video(v2, a, b - a)
    w = video(cache / f"p{a}.mp4", 0, b - a)
    data = []
    for q in range(a, b):
        old, new = grab(v), grab(w)
        # Bright letter shapes inside the caption area should survive encoding.
        letters = old[45:106, :, 1] > 172
        text_delta = 0
        if q in typ.cue:
            ref = old[45:106, :, 1]
            now = new[45:106, :, 1]
            text_delta = float(cv.absdiff(ref, now)[letters].mean()) if letters.any() else 255.0
        diff = cv.absdiff(old, new)
        b0, g0, r0 = cv.split(new.astype("int16"))
        spill = int(np.count_nonzero((g0 > 130) & (g0 > r0 + 50) & (g0 > b0 + 45)))
        if (
            q == a
            or q == b - 1
            or q % 24 == 0
            or q in (413, 414, 415, 2160, 2224, 2580, 3603, 3774, 4085, 4450, 4832, 4994)
        ):
            cv.imwrite(str(cache / f"qa{q}.jpg"), np.hstack((old, new)), [1, 95])
        data.append(
            (
                q,
                round(float(diff.mean()), 3),
                int((diff.max(2) > 68).sum()),
                round(text_delta, 3),
                spill,
                round(float(new.mean()), 2),
            )
        )
    assert v.wait() == 0 and w.wait() == 0
    (cache / f"qa{a}.json").write_text(json.dumps(data))
    print(a, b, "max delta, outliers, text, spill", np.max(data, axis=0)[1:5], flush=True)


if __name__ == "__main__":
    pending = list(zip(cuts, cuts[1:]))
    while pending:
        for a, b in pending.copy():
            if (cache / f"p{a}.mp4").exists():
                if not (cache / f"qa{a}.json").exists():
                    check(a, b)
                pending.remove((a, b))
        if pending:
            time.sleep(2)
