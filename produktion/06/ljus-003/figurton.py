"""Ljus från pendlarna på Publik. BGR, före beskärning och text."""
import cv2 as cv
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from characterlook import polish, shade_emma_neck


def ramp(channel, low, high):
    return np.clip((channel - low) / (high - low), 0, 1)


def polished(image):
    # Samma papper i den målade posen och i rörelsen. Filtrera bara små
    # variationer inne i färgfälten. Låt tusch, fräknar och sömmar vara.
    soft = cv.GaussianBlur(image, (7, 7), 1.45)
    detail = cv.transform(cv.absdiff(soft, image), np.float32([[.114, .587, .299]]))
    weight = ramp(detail.astype('f'), 12, 3) * .68
    surface = cv.blendLinear(image, soft, 1 - weight, weight)
    b, g, r = cv.split(surface.astype('f'))
    gold = ramp(g - b, 44, 75) * ramp(g, 118, 166)
    skin = ramp(r - g, 43, 72) * ramp(r, 146, 205) * (1 - gold)
    jacket = ramp(b - r, 9, 35) * ramp(b - g, 7, 28) * ramp(b, 47, 98)
    wine = ramp(r - g, 17, 44) * ramp(r - b, 12, 28) * ramp(r, 154, 102)
    # Behåll tryckets ljusfall. Ge knuten ett mjukt guld och jackan
    # en mörkblå botten utan att dra med ansiktet eller de ljusa slagen.
    return cv.merge((
        np.clip(b + 15*gold - 10*skin - 12*jacket - 6*wine, 0, 255),
        np.clip(g + 14*gold + 2*skin - 16*jacket - 6*wine, 0, 255),
        np.clip(r + 7*gold - 3*skin - 27*jacket - 8*wine, 0, 255)
    )).round().astype('uint8')


def cover(mask, alpha, x, y):
    """Samla synlig täckning i rummets koordinater, även vid överlapp."""
    h, w = alpha.shape
    x0, x1 = max(0, x), min(mask.shape[1], x+w)
    y0, y1 = max(0, y), min(mask.shape[0], y+h)
    if x0 < x1 and y0 < y1:
        target = mask[y0:y1, x0:x1]
        target += (1 - target) * alpha[y0-y:y1-y, x0-x:x1-x]


def neck(image, alpha):
    """Använd bara den frilagda bilden för att hitta ansiktet."""
    mask = np.uint8(alpha >= .25)
    layer = cv.copyTo(image, mask)
    shade_emma_neck(layer, visible=alpha)
    cv.copyTo(layer, mask, image)
    return image
