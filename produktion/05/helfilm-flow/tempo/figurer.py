"""Dämpa korn i frilagda 720p-tagningar. Behåll kanter, tryck och ursprunglig alfa."""
import os, zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2 as cv
import numpy as np

cv.setNumThreads(1)
root = Path(os.environ["D"])
dest = root / "figurer"

def clean(src):
    key = src.parent.name
    width = 1280 if key in ("F02", "F04", "F06", "F09", "F11") else 720
    pixels = np.frombuffer(zlib.decompress(src.read_bytes()), np.uint8).reshape(-1, width, 4).copy()
    rgb = pixels[:, :, :3].copy()
    # Ta bort enstaka ljusa fibrer i mörka färgfält. Behåll mörka bläcklinjer.
    median = cv.medianBlur(rgb, 5)
    base = cv.GaussianBlur(median, (5, 5), 1.15)
    diff = cv.absdiff(base, rgb)
    detail = cv.cvtColor(diff, cv.COLOR_RGB2GRAY)
    flecks = (rgb[:, :, 0] > base[:, :, 0]) & (base[:, :, 0] < 130)
    flat = (detail < 15) | (flecks & (detail < 48))
    # Emmas page har ljusa prickar med en mörk skugga. Jämna bara ut
    # mörka partier på avstånd från hårfäste, linjer och silhuett.
    if key.startswith("Emma") or key in ("F05", "F10"):
        top = 470
        inside = cv.dilate(median[:top, :, 0], np.ones((9, 9), np.uint8)) < 110
        flat[:top] |= inside & (base[:top, :, 0] > 28)
    flat &= cv.erode(pixels[:, :, 3], np.ones((5, 5), np.uint8)) > 238
    mask = cv.GaussianBlur(flat.astype('uint8') * 255, (3, 3), .68)
    mask[~flat] = 0
    pixels[:, :, :3] = cv.blendLinear(base, rgb, mask.astype('f') / 255, (255-mask).astype('f') / 255)
    (dest / key / src.name).write_bytes(zlib.compress(pixels, 1))

if __name__ == "__main__":
    dest.mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        for folder in sorted((root / "lager").iterdir()):
            if not folder.is_dir() or folder.name in ("Elvan","IgMeny","IgOrd","F12-bas"):
                continue
            (dest / folder.name).mkdir(exist_ok=True)
            list(pool.map(clean, (s for s in folder.iterdir() if s.name.isdigit())))
            print(folder.name, flush=True)
