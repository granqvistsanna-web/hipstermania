"""Emma i v3. Ansiktsfästet och fonemen kommer från v2, regin följer den klippta tidslinjen."""

from math import sin, cos, radians, tanh
import cv2 as cv
import numpy as np
from spectacles import glasses


def ease(q, a, b):
    t = min(1.0, max(0.0, (q - a) / (b - a)))
    return t * t * (3 - 2 * t)


def play(q, pose):
    look, down, blink, smile = pose

    def beat(a, b, c, d):
        return ease(q, a, b) * (1 - ease(q, c, d))

    toast = beat(390, 407, 416, 430)
    if toast:
        glance = beat(401, 407, 411, 418)
        look = 0.89 - 0.24 * glance
        down = -0.31 + 1.40 * glance
        blink = max(blink, beat(411, 414, 415, 419))
        smile = 5.1 * toast
    # Ett lyft bryn i svaret, en kort paus vid mobilen, sedan ögonkontakt.
    dry = (
        beat(251, 265, 280, 296)
        + beat(433, 452, 471, 485)
        + beat(593, 612, 634, 650)
        + beat(1119, 1133, 1145, 1157)
    )
    wait = beat(1397, 1405, 1415, 1425)
    doubt = beat(761, 773, 794, 805) + beat(1181, 1198, 1211, 1224) + beat(1957, 1965, 1974, 1983)
    if 1397 <= q < 1426:
        lift = ease(q, 1415, 1422)
        look = 0.41 + 0.55 * lift
        down = 1.28 - 1.72 * lift
        blink = max(blink, beat(1413, 1415, 1416, 1419))
    # Ögonen leder huvudets svar. Låt oron sitta i de inre ögonbrynen.
    notice = (
        beat(2158, 2167, 2184, 2197) + beat(2911, 2919, 2931, 2944) + beat(3799, 3811, 3824, 3835)
    )
    worry = (
        beat(2626, 2638, 2685, 2716) + beat(3627, 3642, 3670, 3682) + beat(3977, 3986, 4003, 4021)
    )
    listen = beat(3628, 3635, 3654, 3669)
    caught = beat(4420, 4432, 4444, 4451)
    if 4439 <= q <= 4476:
        glance = beat(4440, 4445, 4450, 4457)
        look = look * (1 - glance) + 0.32 * glance
        down = down * (1 - glance) + 1.62 * glance
    if 4918 <= q <= 4953:
        turn = ease(q, 4935, 4943)
        look = 0.31 + 0.55 * turn
        down = 1.25 - 1.61 * turn
    if q >= 5000:
        smile = 2.2 + 1.6 * ease(q, 5017, 5030)
    brow = 3 * dry + 3.1 * wait + 3.2 * notice + 2 * caught
    narrow = 1.5 * doubt + 1.2 * listen + 0.48 * toast + 0.42 * beat(5004, 5024, 5052, 5060)
    # Ögonen slås upp på tre rutor med en liten överslängning och sjunker långsamt.
    # Insikten vid "Ingrid.", ny topp på "överdos", sedan ertappad och lögnen om baren.
    wide = float(np.interp(
        q,
        [2630, 2633, 2636, 2692, 2702, 2728, 2731, 2735, 2764, 2772, 2790, 2806],
        [0, 1.05, 0.9, 0.9, 0.55, 0.55, 1.2, 1, 1, 0.8, 0.8, 0],
    ))
    wide += 0.75 * beat(3960, 3968, 4012, 4040) + beat(4238, 4244, 4282, 4296)
    return look, down, blink, smile, toast, brow, narrow, worry, wide


def draw(img, q, pose, mouth, x, y, z, ang, side):
    look, down, blink, smile, toast, brow, narrow, worry, wide = play(q, pose)
    h, mw, te, to = mouth
    a = radians(ang)
    c = cos(a) * z
    s = sin(a) * z

    def pt(u, v):
        return round((x + c * u - s * v) * 64), round((y + s * u + c * v) * 64)

    def line(points, col, t):
        cv.polylines(
            img,
            [np.int32([pt(u, v) for u, v in points])],
            False,
            col,
            max(1, round(z * t)),
            cv.LINE_AA,
            6,
        )

    def oval(u, v, rx, ry, col):
        cv.ellipse(
            img,
            pt(u, v),
            (round(64 * rx * z), round(64 * ry * z)),
            ang,
            0,
            360,
            col,
            -1,
            cv.LINE_AA,
            6,
        )

    ink = (26, 16, 37)
    brown = (35, 31, 76)
    lip = (58, 19, 165)
    for d in (-1, 1):
        u = d * 28.85
        rise = brow * (1 if d == -1 else 0.27) + toast * 0.77 + 3.2 * wide
        line(
            [
                (u - 13, -15 - rise * 0.72 - 2.6 * worry * d),
                (u - 4, -17.4 - rise),
                (u + 2, -17.9 - rise),
                (u + 8, -17 - rise * 0.77 + 2.6 * worry * d),
            ],
            brown,
            2.4,
        )
        # Klipp pupillen i ögonlockets lokala koordinater även när huvudet lutar.
        lid = 1 + narrow + blink * 3.1 - rise * 0.25 - worry * 0.9 - 6.2 * wide * (1 - blink)
        height = 4.5 * (1 - blink) * (1 - 0.14 * narrow)
        curl = blink * (0.92 - 1.75 * toast) - 4.5 * wide * (1 - blink)
        if height > 0.45:
            px = u + look * 7
            py = max(lid + 0.28 * height, 4 + min(2.1, down) * 1.92 + blink)
            cut = lid + curl * (1 - abs(look) * 0.18)
            if py - height >= cut:
                oval(px, py, 2.6, height, ink)
            else:
                arc = np.arccos(np.clip((cut - py) / height, -1, 1))
                points = [
                    pt(px + 2.6 * sin(t), py + height * cos(t)) for t in np.linspace(-arc, arc, 27)
                ]
                cv.fillConvexPoly(img, np.int32(points), ink, cv.LINE_AA, 6)
        line(
            [
                (u - 20.5, lid),
                (u - 10, lid + curl * 0.74),
                (u, lid + curl),
                (u + 10, lid + curl * 0.74),
                (u + 20.5, lid),
            ],
            brown,
            2,
        )
        for du, dv in [(4, 14), (0, 17), (-4, 13), (-6, 18)]:
            oval(u + du, dv, 0.9, 0.9, (74, 104, 197))
    line([(3 * side, 13), (8 * side, 23), (2 * side, 25)], brown, 2.2)
    glasses(img, x, y, z, ang)
    mx = side * 3
    my = 40
    calm = tanh(smile / 7)
    if h < 0.75:
        # Munnen vilar i en låg båge. Hörnen möts i båda läpplagren.
        width = 6.1 + 1.65 * max(0, calm) + 0.9 * toast
        bend = 0.78 + 2.48 * calm + 0.45 * toast
        line(
            [
                (mx + width * t, my + 0.78 - bend * t * t - 0.4 * t * calm)
                for t in np.linspace(-1, 1, 13)
            ],
            lip,
            2.44,
        )
        return
    # Behåll öppningshöjd, bredd och tid för varje fonem från v2.
    oval(mx, my, mw + 1.82, h + 1.8, lip)
    oval(mx, my, mw, h, ink)
    if te > 0.08 and smile <= 0 and not toast:
        oval(mx, my - h * 0.55, mw * 0.67, max(0.45, te * h * 0.44), (193, 235, 255))
    if to > 0.1:
        oval(mx, my + h * 0.58, mw * 0.51, to * h * 0.5, (104, 76, 225))
