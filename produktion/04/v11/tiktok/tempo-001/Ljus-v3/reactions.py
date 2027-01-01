"""Korta utdrag ur färdig v3 med samma ljud, klippta i pauserna."""

from pathlib import Path
import subprocess as sp
import os, shutil

here = Path(__file__).resolve().parent
cache = Path(os.environ["V3DIR"])
movie = here.parents[4] / "001-TikTok-Tempo-v3.mp4"
file = here / "001-Mimik-v3.mp4"
shots = [(390, 430), (1397, 1474), (2628, 2700), (3628, 3700), (4918, 5053)]
cmd = ["ffmpeg", "-loglevel", "error", "-xerror", "-y"]
filters = []
for n, (a, b) in enumerate(shots):
    cmd += ["-ss", f"{a / 24:.9f}", "-t", f"{(b - a) / 24:.9f}", "-i", str(movie)]
    filters.append(f"[{n}:v]trim=end_frame={b - a},setpts=PTS-STARTPTS[v{n}]")
    filters.append(
        f"[{n}:a]atrim=end_sample={round((b - a) * 44100 / 24)},asetpts=PTS-STARTPTS[a{n}]"
    )
filters.append(
    "".join(f"[v{i}][a{i}]" for i in range(len(shots))) + f"concat=n={len(shots)}:v=1:a=1[v][a]"
)
cmd += [
    "-filter_complex",
    ";".join(filters),
    "-map",
    "[v]",
    "-map",
    "[a]",
    "-c:v",
    "libx264",
    "-preset",
    "veryfast",
    "-crf",
    "15",
    "-color_primaries",
    "bt709",
    "-colorspace",
    "bt709",
    "-color_trc",
    "bt709",
    "-c:a",
    "aac",
    "-b:a",
    "256k",
    "-movflags",
    "+faststart",
    str(cache / file.name),
]
sp.run(cmd, check=True)
frames = sp.check_output(
    [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v",
        "-show_entries",
        "stream=nb_frames",
        "-of",
        "csv=p=0",
        str(cache / file.name),
    ]
)
assert int(frames) == sum(b - a for a, b in shots)
shutil.copyfile(cache / file.name, file)

# Lätt förhandsvisning i Git av exakt samma rutor som i kontrollklippet.
frames = [24, 53, 67, 140, 221, 382]
selection = "+".join(f"eq(n,{n})" for n in frames)
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        str(file),
        "-vf",
        f"select='{selection}',crop=1080:810:0:450,scale=540:405:flags=lanczos,tile=3x2:padding=4:color=0x211522",
        "-frames:v",
        "1",
        "-q:v",
        "2",
        str(here / "Mimik-v3.jpg"),
    ],
    check=True,
)
