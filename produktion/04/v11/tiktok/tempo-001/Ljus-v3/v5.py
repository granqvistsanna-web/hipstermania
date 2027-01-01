"""Byt fem bildsekvenser i polerade v4. Behåll övriga bildpaket, ljud och SRT."""
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile

here = Path(__file__).resolve().parent
prod = here.parents[4]
v3 = prod / "001-TikTok-Tempo-v3-polerad.mp4"
v4 = prod / "001-TikTok-Tempo-v4-polerad.mp4"
target = prod / "001-TikTok-Tempo-v5-polerad.mp4"

# Nyckelbilder i v4. Intervallen är halvöppna, i leveransens 24 b/s.
cuts = [0, 73, 98, 297, 327, 1627, 1651, 1845, 1881, 2080, 2114, 5065]


def ff(*args):
    sp.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def build(d):
    os.environ.update(V3DIR=str(d), V4DIR=str(d), CHARACTER_LOOK="polished")
    for name in ["faces.cjs", "faces.json", "ingrid.js"]:
        shutil.copy(here.parent / "Regi" / "tempo" / name, d)
    sp.run(["node", "faces.cjs", "--closed-smiles", "--v5-closeup"], cwd=d, check=True)
    sp.run(["clang++", "-O3", "-ffast-math", "-std=c++17", "-dynamiclib",
            here / "lighting.cpp", "-o", d / "light.dylib"], check=True)

    # Återanvänd v3:s rigg och ljus före påläggen i v4.
    import look
    import render
    look.revision5 = True
    ff("-i", v4, "-map", "0:v:0", "-c", "copy", "-f", "segment", "-segment_frames",
       ",".join(map(str, cuts[1:-1])), "-reset_timestamps", "1", d / "old%d.mp4")
    with (d / "list.txt").open("w") as playlist:
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            part = d / f"old{i}.mp4"
            count = sp.check_output(["ffprobe", "-v", "error", "-show_entries",
                                     "stream=nb_frames", "-of", "csv=p=0", part])
            assert int(count) == b - a, (a, b, count)
            if a in (73, 1627):
                # Emmas bågar och Ingrids tunga.
                render.part((a, b))
                part = d / f"p{a}.mp4"
            elif a in (297, 1845, 2080):
                # Originalspelet under prislappen och de båda fantasibilderna.
                part = d / f"p{a}.mp4"
                ff("-ss", str(a / 24), "-i", v3, "-an", "-frames:v", str(b-a),
                   "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-tune",
                   "animation", "-video_track_timescale", "24000", part)
            playlist.write(f"file '{part.name}'\nduration {(b-a)/24:.9f}\n")
    movie = d / "joined.mp4"
    ff("-f", "concat", "-safe", "1", "-i", d / "list.txt", "-i", v4,
       "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart",
       "-video_track_timescale", "24000", movie)
    sp.run([sys.executable, "-B", "verify.py"], cwd=here.parent / "Effekter-v4", check=True)
    return movie


if __name__ == "__main__":
    d = Path(tempfile.mkdtemp(prefix="hip-001-v5-"))
    print(d, flush=True)
    movie = build(d)
    if "--publish" in sys.argv:
        if target.exists() or target.with_suffix(".srt").exists():
            sys.exit(f"Utgåvan finns redan. Nytt bygge finns i {d}")
        shutil.copyfile(movie, target)
        shutil.copyfile(v4.with_suffix(".srt"), target.with_suffix(".srt"))
        print(target)
