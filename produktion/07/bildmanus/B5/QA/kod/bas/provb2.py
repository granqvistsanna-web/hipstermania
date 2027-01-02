from manus import *
import subprocess as sp
from PIL import Image,ImageDraw
import cv2 as cv,numpy as np
from functools import lru_cache
cv.setNumThreads(3)
temp=Path('kod/prov')
folder=Path('B2/rutor')
intro=60
