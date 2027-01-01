"""Slutputs av 001 efter Tempo 10. Tider på klockan i Tempo 9."""
import cv2 as cv
import numpy as np

REST = 311.3, 265.2, -1.35   # kortets viloläge i T26, samma som i Tempo 10


def red_card(z):
    """Flow-kortets röda yta i T26 som en sluten form: mitt, vinkel och mask."""
    b, g, r = cv.split(z.astype('int16'))
    red = ((r > 101) & (r > g * 1.78) & (g < 107) & (b < 108)).astype('uint8')
    # Slut den vita texten och ränderna så att hela kortet mäts varje ruta.
    solid = cv.morphologyEx(red, cv.MORPH_CLOSE, cv.getStructuringElement(cv.MORPH_ELLIPSE, (25, 25)))
    hull = cv.convexHull(max(cv.findContours(solid, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)[0], key=cv.contourArea))
    (x, y), (w, h), a = cv.minAreaRect(hull)
    if h > w:
        a -= 90
    mask = np.zeros(red.shape, 'uint8')
    cv.fillConvexPoly(mask, hull, 1)
    return x / 2, y / 2, (a + 90) % 180 - 90, cv.dilate(mask, np.ones((7, 7), 'uint8'))


def calm(z):
    """Jämna ut kornet och fläckarna i Ingrids hår och hud. Konturer, hårlinjer och örhängen behåller sin skärpa."""
    even = z
    for _ in range(3):
        even = cv.bilateralFilter(even, -1, 26, 7)
    b, g, r = cv.split(z.astype('int16'))
    figure = ((r > 190) & (g > 120) & (b < 190) & (r > b + 40)).astype('float32')
    figure = cv.GaussianBlur(figure, (0, 0), 1)[:, :, None]
    return cv.convertScaleAbs(z + figure * (even.astype('float32') - z))


def install():
    import look, props
    from hair import cel
    f = look.f
    f.revision11 = True   # T09 börjar 14 rutor tidigare: klipp på greppet, före glappet i tagningen
    # Närbilden 1601 till 1650 byter från T14 till T15 i ruta 1631. T14 är slät, T15 har grovt korn i håret.
    f.cel = lambda k, t: calm(cel(k, t)) if k == 'T15' else cel(k, t)

    def track(t):
        # Medelvärde över grannrutorna. Tagningen rör sig på tvåor.
        if t >= 49:
            return REST
        rows = np.array([red_card(cel('T26', min(95, max(0, u))))[:3] for u in range(t - 2, t + 3)])
        x, y = (rows[1:4, :2].mean(0) + rows[2, :2]) / 2
        # Fingrarna stör vinkeln i enstaka rutor innan handen börjar röra sig. Medianen tar bort dem.
        a = np.median(rows[:, 2])
        # Den slutna formen mäter även ränderna. Räkna om till samma fäste som viloläget.
        rx, ry, ra = red_card(cel('T26', 60))[:3]
        turn = np.radians(a - ra)
        dx, dy = REST[0] - rx, REST[1] - ry
        return (x + dx * np.cos(turn) - dy * np.sin(turn), y + dx * np.sin(turn) + dy * np.cos(turn), a + REST[2] - ra)

    general = props.prepare

    def prepare(k, t, z, alpha, c):
        if k != 'T26':
            return general(k, t, z, alpha, c)
        x, y, a = track(round(t))
        card = red_card(z)[3]
        # Fingrarna ligger kvar framför. Samma hudmask som i props.prepare.
        b, g, r = cv.split(z.astype('int16'))
        skin = ((r > 178) & (g > 104) & (b > 72) & (g > b - 8) & (r - g > 32) & (r - g < 124)).astype('uint8')
        skin = cv.morphologyEx(skin, cv.MORPH_OPEN, np.ones((4, 4), 'uint8'))
        front = np.zeros(skin.shape, np.float32)
        for contour in cv.findContours(skin, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)[0]:
            if cv.contourArea(contour) > 500:
                cv.drawContours(front, [contour], -1, 1, -1)
        front = cv.GaussianBlur(front, (5, 5), .9)
        props.card_tracks[k, t] = (x, y, 58, 39, a, cv.convertScaleAbs(front, alpha=255))
        if len(props.card_tracks) > 6:
            del props.card_tracks[next(iter(props.card_tracks))]
        orig = np.dstack([c, (1 - alpha) * 255]).astype('uint8')
        # Ta bort Flow-kortet under det tecknade, så att ingen röd kant sticker fram.
        gone = (card > 0) & (front < .5)
        orig[gone] = (203, 188, 232, 0)
        props.stamp(orig, 'card', x * 2, y * 2, 116, 78, a, front)
        c[:] = orig[:, :, :3]
        alpha[:] = 1 - orig[:, :, 3].astype('float32') / 255

    props.prepare = prepare
    f.matte.cache_clear()
