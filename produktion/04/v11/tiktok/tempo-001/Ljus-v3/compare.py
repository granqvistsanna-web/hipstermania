"""Tyst jämförelse. Originalet till vänster, ändringen till höger."""

from src import np, cache, v2, here, prod, character_texture, polish, variant
import subprocess as sp
import sys

targets = [(0, 48), (390, 535), (2201, 2250), (3576, 3624), (4832, 5040)]
before = v2
new = prod / "001-TikTok-Tempo-v3.mp4"
file = here / "001-Ljus-v2-v3.mp4"
if not character_texture:
    version = "v4" if "--v4" in sys.argv else "v3"
    before = prod / f"001-TikTok-Tempo-{version}.mp4"
    new = prod / f"{before.stem}{variant}.mp4"
    title = "Polering" if polish else "Figurtextur"
    file = here / f"001-{title}-{version}.mp4"
    # Show the faces and fabric at native resolution.
    targets = [(226, 290), (442, 511), (1651, 1696), (2201, 2250), (3650, 3675), (3880, 3940)]
    from PIL import Image, ImageDraw, ImageFont

    strip = Image.new("RGB", (1440, 70), "#211626")
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 28)
    for x, label in [(360, f"Original · {version}"), (1080, "Polerad" if polish else "Utan figurtextur")]:
        ImageDraw.Draw(strip).text((x, 35), label, font=font, anchor="mm", fill="#fff0cc")
    header = np.asarray(strip)[:, :, ::-1]
    crop_x = {226: 180, 442: 56, 1651: 0, 2201: 0, 3650: 160, 3880: 180}
args = "ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1440x1280 -r 24 -i - -an -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -movflags +faststart".split()
with sp.Popen(args + [str(cache / file.name)], stdin=sp.PIPE) as p:
    for a, b in targets:
        readers = []
        view = "scale=720:1280:flags=lanczos" if character_texture else f"crop=720:1280:{crop_x[a]}:432"
        for fn in (before, new):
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
                    view,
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
            pair = np.hstack(imgs)
            if not character_texture:
                pair[:len(header)] = header
            p.stdin.write(memoryview(pair))
        for r in readers:
            assert r.wait() == 0
    p.stdin.close()
    assert p.wait() == 0
import shutil

shutil.copyfile(cache / file.name, file)

# Compare the two independent changes on exactly the same frames, without scaling.
if polish and "--v4" in sys.argv:
    clean = prod / f"{before.stem}-utan-figurtextur.mp4"
    if clean.exists():
        sheet = Image.new("RGB", (1928, 1706), "#211626")
        for col, (movie, label) in enumerate([
            (before, "Original · v4"), (clean, "Utan figurtextur"), (new, "Polerad")
        ]):
            x = col * 644
            ImageDraw.Draw(sheet).text((x + 320, 35), label, font=font, anchor="mm", fill="#fff0cc")
            for row, (q, left, top) in enumerate([(453, 32, 536), (240, 244, 476)]):
                pixels = sp.check_output([
                    "ffmpeg", "-v", "error", "-ss", str(q / 24), "-i", str(movie),
                    "-frames:v", "1", "-vf", f"crop=640:816:{left}:{top}",
                    "-pix_fmt", "rgb24", "-f", "rawvideo", "-"
                ])
                sheet.paste(Image.frombytes("RGB", (640, 816), pixels), (x, 70 + 820 * row))
        sheet.save(here / "001-Fargprov-v4.png")
