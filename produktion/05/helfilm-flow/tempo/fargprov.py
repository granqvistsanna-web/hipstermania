"""Jämför 002 på samma bildrutor vid 24 b/s, med originalet till vänster."""
import os
import sys
import shutil
import subprocess as sp
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

here = Path(__file__).resolve().parent
cache = Path(os.environ["D"])
sys.path.insert(0, str(here.parents[2]))
from characterlook import polish

base = here.parents[2] / "002-TikTok-Tempo-v8"
original = base.with_suffix(".mp4")
clean = base.with_name(base.name + "-utan-figurtextur.mp4")
polished = base.with_name(base.name + "-polerad.mp4")
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 28)
background = "#211626"

def label(canvas, x, text):
    ImageDraw.Draw(canvas).text((x, 35), text, font=font, anchor="mm", fill="#fff7e7")

def read(path, q, count, left, top, width, height):
    cmd = ["ffmpeg", "-v", "error", "-threads", "2", "-ss", str(q / 24), "-i", str(path),
           "-an", "-frames:v", str(count), "-filter_threads", "1",
           "-vf", f"crop={width}:{height}:{left}:{top},scale=in_color_matrix=bt709:out_range=full",
           "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    with sp.Popen(cmd, stdout=sp.PIPE) as src:
        for _ in range(count):
            yield Image.frombytes("RGB", (width, height), src.stdout.read(width * height * 3))
        assert src.wait() == 0

def sheet():
    board = Image.new("RGB", (2168, 1754), background)
    for col, (movie, title) in enumerate([(original, "Original · v8"), (clean, "Utan figurtextur"), (polished, "Polerad")]):
        x = col * 724
        label(board, x + 360, title)
        for row, (q, left, top) in enumerate([(477, 128, 450), (88, 172, 424)]):
            frame, = read(movie, q, 1, left, top, 720, 840)
            board.paste(frame, (x, 70 + 844 * row))
    temp = here / f".fargprov-{os.getpid()}.png"
    board.save(temp)
    temp.replace(here / "002-Fargprov-v8.png")

def reel(polish):
    movie = polished if polish else clean
    name = "002-Polering-v8.mp4" if polish else "002-Figurtextur-v8.mp4"
    frame = Image.new("RGB", (1440, 1280), background)
    label(frame, 360, "Original · v8")
    label(frame, 1080, "Polerad" if polish else "Utan figurtextur")
    # Källnumren här avser färdig Tempo 8, räknat från noll.
    shots = [(73, 24, 180), (330, 56, 278), (453, 54, 128),
             (1190, 76, 180), (2349, 52, 124), (3375, 50, 180)]
    cmd = ("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1440x1280 -r 24 -i - -an "
           "-vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 "
           "-color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -movflags +faststart").split()
    with sp.Popen(cmd + [cache / name], stdin=sp.PIPE) as dst:
        for q, count, x in shots:
            readers = [read(path, q, count, x, 428, 720, 1210) for path in (original, movie)]
            for left, right in zip(*readers):
                frame.paste(left, (0, 70))
                frame.paste(right, (720, 70))
                dst.stdin.write(frame.tobytes())
            for reader in readers:
                assert next(reader, None) is None
        dst.stdin.close()
        assert dst.wait() == 0
    shutil.copyfile(cache / name, here / name)

if __name__ == "__main__":
    reel(polish)
    if clean.exists() and polished.exists():
        sheet()
