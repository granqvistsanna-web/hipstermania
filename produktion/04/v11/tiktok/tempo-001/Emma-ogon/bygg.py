"""Emmas uppspärrade ögon i en färdig polerad 001. Tre bildsekvenser byts, resten kopieras.

python3 -B bygg.py ../../../../../001-TikTok-Tempo-v7-polerad.mp4 [--publish]

Ger 001-TikTok-Tempo-v7-ogon-polerad.mp4 med samma ljud och SRT som förlagan.
Förlagan måste ha v4:s bildpaket kvar i de tre sekvenserna (v4 till v8 har det).
Utan --publish stannar filmen i arbetsmappen. Sätt V3DIR för att återanvända en arbetsmapp.
Kräver samma NODE_PATH som ../Ljus-v3/build.sh.
"""
import os
import shutil
import subprocess as sp
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
ljus, effekter = here.parent / "Ljus-v3", here.parent / "Effekter-v4"
base = Path(sys.argv[1]).resolve()
assert base.stem.endswith("-polerad"), base
target = base.with_name(base.stem[:-8] + "-ogon-polerad.mp4")

# Nyckelbilder i v4 runt dörren, "Vi trodde" och "Eh… baren?". Halvöppna intervall, 24 b/s.
NEW = [(2631, 2825), (3972, 4046), (4247, 4288)]
cuts = [0, *sum(NEW, ()), 5065]
# Samma kodning som ../Effekter-v4/render.py.
ENCODE = ("ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an "
          "-filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p "
          "-colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 2 "
          "-crf 14 -preset veryfast -tune animation -g 48 -video_track_timescale 24000").split()


def ff(*args):
    sp.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def probe(path, stream, entry):
    return sp.check_output(["ffprobe", "-v", "error", "-select_streams", stream,
                            "-show_entries", entry, "-of", "csv=p=0", path]).split()


def packets(path, stream):
    return sp.check_output(["ffmpeg", "-v", "error", "-i", path, "-map", "0:" + stream,
                            "-c", "copy", "-f", "hash", "-"])


def build(d):
    os.environ.update(V3DIR=str(d), V4DIR=str(d), CHARACTER_LOOK="polished")
    if not (d / "light.dylib").exists():
        for name in ["faces.cjs", "faces.json", "ingrid.js"]:
            shutil.copy(here.parent / "Regi" / "tempo" / name, d)
        sp.run(["node", "faces.cjs", "--closed-smiles"], cwd=d, check=True)
        sp.run(["clang++", "-O3", "-ffast-math", "-std=c++17", "-dynamiclib",
                ljus / "lighting.cpp", "-o", d / "light.dylib"], check=True)
    sys.path[:0] = [str(ljus), str(effekter)]
    import render  # v3:s rigg och ljus
    import art     # v4:s pålägg, här den kalla tonen när de lyssnar vid dörren

    for a, b in NEW:
        part = d / f"ogon{a}.mp4"
        if part.exists():
            continue
        # Gå samma väg som resten av filmen: v3 kodas, avkodas och får påläggen.
        # Varje varv sänker nivån tre steg, så en genväg ger ljusare bilder än grannarna.
        render.part((a, b))
        decode = ["ffmpeg", "-v", "error", "-i", d / f"p{a}.mp4", "-an", "-vf",
                  "scale=in_color_matrix=bt709:out_range=full", "-pix_fmt", "bgr24",
                  "-f", "rawvideo", "-"]
        with sp.Popen(decode, stdout=sp.PIPE) as v3, \
                sp.Popen(ENCODE + [d / f"w{a}.mp4"], stdin=sp.PIPE) as p:
            for q in range(a, b):
                im = art.np.frombuffer(v3.stdout.read(1080 * 1920 * 3), "uint8")
                p.stdin.write(memoryview(art.fx(im.reshape((1920, 1080, 3)).copy(), q)))
            p.stdin.close()
            assert v3.wait() == p.wait() == 0
        (d / f"w{a}.mp4").rename(part)
        print(a, b, flush=True)

    ff("-i", base, "-map", "0:v:0", "-c", "copy", "-f", "segment", "-segment_frames",
       ",".join(map(str, cuts[1:-1])), "-reset_timestamps", "1", d / "old%d.mp4")
    with (d / "list.txt").open("w") as playlist:
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            part = d / (f"ogon{a}.mp4" if (a, b) in NEW else f"old{i}.mp4")
            assert int(probe(part, "v", "stream=nb_frames")[0]) == b - a, (a, b)
            playlist.write(f"file '{part.name}'\nduration {(b - a) / 24:.9f}\n")
    movie = d / target.name
    ff("-f", "concat", "-safe", "1", "-i", d / "list.txt", "-i", base, "-map", "0:v",
       "-map", "1:a", "-c", "copy", "-movflags", "+faststart",
       "-video_track_timescale", "24000", movie)
    assert packets(movie, "a") == packets(base, "a")
    assert sorted(map(int, probe(movie, "v", "packet=pts"))) == list(range(0, 5065000, 1000))
    return movie


if __name__ == "__main__":
    d = Path(os.environ.get("V3DIR") or tempfile.mkdtemp(prefix="hip-001-ogon-"))
    print(d, flush=True)
    movie = build(d)
    if "--publish" in sys.argv:
        if target.exists() or target.with_suffix(".srt").exists():
            sys.exit(f"Utgåvan finns redan. Nytt bygge finns i {d}")
        shutil.copyfile(movie, target)
        shutil.copyfile(base.with_suffix(".srt"), target.with_suffix(".srt"))
        print(target)
