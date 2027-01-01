"""Use the v2 stage and timing without writing to the v2 render directory."""

import os, sys
from pathlib import Path

__all__ = ["cv", "np", "f", "e", "typ", "here", "cache", "stage", "prod", "v2"]
here = Path(__file__).resolve().parent
cache = Path(os.environ["V3DIR"]).resolve()
stage = here.parent / "Regi"
os.chdir(stage)
sys.path.insert(0, str(here))
sys.path.insert(0, str(stage))
prod = stage.parents[4]
sys.path.insert(0, str(prod))
import numpy as np, cv2 as cv
import exportTempo as e, tempoFlow as f, typotempo as typ
from characterlook import polish, character_texture, variant

cv.setNumThreads(1)
v2 = prod / "001-TikTok-Tempo-v2.mp4"
read = cv.imread


def get(path, *a, **kw):
    if str(path).startswith("tempo/ansikten/"):
        path = str(cache / "ansikten" / Path(path).name)
    return read(path, *a, **kw)


cv.imread = get
