"""Mux the original audio, verify frame and sample timing, then publish the new files."""

import sys
from pathlib import Path
from src import cv, np, cache, v2, prod, typ, variant
from render import cuts
import json, subprocess as sp, hashlib, shutil

result = cache / f"001-TikTok-Tempo-v3{variant}.mp4"


def run(args):
    return sp.check_output(args)


def probe(path):
    return json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)]))[
        "streams"
    ]


def digest(fn):
    return hashlib.sha256(Path(fn).read_bytes()).hexdigest()


def audio(fn):
    return hashlib.sha256(
        run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                str(fn),
                "-map",
                "0:a",
                "-c:a",
                "copy",
                "-f",
                "adts",
                "-",
            ]
        )
    ).hexdigest()


def pts(fn):
    return sorted(
        map(
            int,
            run(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-select_streams",
                    "v",
                    "-show_entries",
                    "packet=pts",
                    "-of",
                    "csv=p=0",
                    str(fn),
                ]
            ).split(),
        )
    )


def check_smiles(fn):
    # The mouth positions include the v2 camera push. Exclude the eyes and the can glint.
    cap = cv.VideoCapture(str(fn))
    cap.set(cv.CAP_PROP_POS_FRAMES, 390)
    try:
        for q in range(390, 430):
            ok, img = cap.read()
            assert ok, q
            for roi in (img[1000:1074, 158:277], img[1011:1077, 810:939]):
                assert not np.any(roi[:, :, 1] > 220), f"Bright mouth at frame {q}"
    finally:
        cap.release()


def build():
    lines = []
    for a, b in zip(cuts, cuts[1:]):
        p = cache / f"p{a}.mp4"
        vid = probe(p)[0]
        assert int(vid["nb_frames"]) == b - a and vid["avg_frame_rate"] == "24/1"
        lines.append(f"file 'p{a}.mp4'\nduration {(b - a) / 24:.9f}\n")
    (cache / "parts.txt").write_text("".join(lines))
    run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-y",
            "-f",
            "concat",
            "-safe",
            "1",
            "-i",
            str(cache / "parts.txt"),
            "-i",
            str(v2),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-map_metadata",
            "1",
            "-c",
            "copy",
            "-video_track_timescale",
            "24000",
            "-movie_timescale",
            "352800",
            "-metadata",
            "title=Hipstermania 001 · Toalettkön · Tempo v3" + variant.replace("-", " "),
            "-movflags",
            "+faststart",
            str(result),
        ]
    )
    v, a = probe(result)
    vo, ao = probe(v2)
    for before, after, fields in [
        (
            vo,
            v,
            "time_base duration_ts nb_frames avg_frame_rate width height pix_fmt codec_name start_pts",
        ),
        (ao, a, "time_base duration_ts nb_frames codec_name channels start_pts sample_rate"),
    ]:
        for key in fields.split():
            assert before[key] == after[key], (key, before[key], after[key])
    assert pts(result) == pts(v2) == list(range(0, 5065000, 1000))
    assert audio(v2) == audio(result)
    check_smiles(result)
    srt = v2.with_suffix(".srt")
    text = "".join(f"{n}\n{typ.ms(u)} --> {typ.ms(v)}\n{s}\n\n" for n, u, v, s in typ.cues)
    assert len(typ.cues) == 110 and text == srt.read_text()
    # Validate every subtitle directly against the v2 glyph mask, away from antialiased edges.
    proc = sp.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-i",
            str(result),
            "-map",
            "0:v",
            "-filter_threads",
            "2",
            "-vf",
            "crop=1080:240:0:180,extractplanes=y",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
            "-map",
            "0:a",
            "-f",
            "null",
            "-",
        ],
        stdout=sp.PIPE,
    )
    checked = 0
    worst = 0
    inside = {}
    for q in range(typ.N):
        y = np.frombuffer(proc.stdout.read(1080 * 240), dtype="uint8").reshape((240, 1080))
        if q not in typ.cue:
            continue
        n, caption = typ.cue[q]
        if n not in inside:
            blank = np.zeros((480, 1080, 3), "uint8")
            typ.title(blank, q)
            yy, xx = np.where(
                cv.erode((blank[180:420, :, 1] > 232).astype("uint8"), np.ones((3, 3), "uint8"))
            )
            assert len(xx) > 100
            inside[n] = (yy, xx)
        rate = float(np.mean(y[inside[n]] < 185))
        assert rate < 0.015, (q, rate)
        worst = max(worst, rate)
        checked += 1
    assert proc.stdout.read() == b"" and proc.wait() == 0 and len(inside) == 110
    print("verified", v["nb_frames"], a["duration"], checked, worst, flush=True)
    report = dict(
        frames=typ.N,
        video_timebase=v["time_base"],
        audio_sha256_adts=audio(result),
        original=digest(v2),
        v3=digest(result),
        srt=digest(srt),
        cues=110,
        caption_frames=checked,
        max_dark_glyph_fraction=worst,
    )
    report["closed_smiles_checked"] = [390, 429]
    for file, dest in [
        (result, prod / result.name),
        (srt, (prod / result.name).with_suffix(".srt")),
    ]:
        if dest.exists():
            if digest(dest) == digest(file):
                continue
            assert dest.suffix == ".mp4" and sys.argv[1:] == ["--replace", digest(dest)], (
                str(dest) + " already exists"
            )
        temp = dest.with_name("." + dest.name + ".partial")
        shutil.copyfile(file, temp)
        assert digest(temp) == digest(file)
        temp.replace(dest)
    (cache / "report.json").write_text(json.dumps(report, indent=2))


if __name__ == "__main__":
    build()
