"""Render disjoint sections at v2 delivery frame indices. Only complete parts can be reused."""

import os, subprocess as sp, time, concurrent.futures as cf
from pathlib import Path

out = Path(os.environ["V3DIR"])
cuts = [
    0,
    48,
    180,
    323,
    430,
    556,
    720,
    864,
    1010,
    1180,
    1300,
    1450,
    1560,
    1700,
    1830,
    1980,
    2140,
    2260,
    2420,
    2550,
    2710,
    2860,
    2990,
    3100,
    3230,
    3360,
    3500,
    3640,
    3775,
    3920,
    4075,
    4230,
    4415,
    4530,
    4670,
    4816,
    4918,
    5065,
]


def part(pair):
    from look import frame

    a, b = pair
    name = out / f"p{a}.mp4"
    if name.is_file():
        return
    start = time.monotonic()
    tmp = out / f"w{a}.mp4"
    cmd = "ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 2 -crf 14 -preset veryfast -tune animation -g 48 -video_track_timescale 24000".split()
    with sp.Popen(cmd + [str(tmp)], stdin=sp.PIPE) as p:
        for q in range(a, b):
            im = frame(q)
            assert im.shape == (1920, 1080, 3) and im.dtype.name == "uint8", q
            p.stdin.write(memoryview(im))
        p.stdin.close()
        assert p.wait() == 0
    tmp.rename(name)
    print(a, b, "ready", round(time.monotonic() - start, 1), flush=True)


if __name__ == "__main__":
    pairs = list(zip(cuts, cuts[1:]))
    priority = [430, 2140, 3500, 4816, 4918, 0, 323, 2420, 4415]
    pairs.sort(key=lambda t: priority.index(t[0]) if t[0] in priority else 100)
    with cf.ProcessPoolExecutor(max_workers=int(os.environ.get("JOBS", 6))) as pool:
        jobs = [pool.submit(part, x) for x in pairs]
        for job in cf.as_completed(jobs):
            try:
                job.result()
            except Exception as err:
                print("ERROR", repr(err), err.__cause__, flush=True)
    assert all((out / f"p{a}.mp4").exists() for a, b in pairs)
