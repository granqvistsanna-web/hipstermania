"""Tempo 12. Andra granskningsrundan på Tempo 11: rak kropp i knackningen, åkning över stillbilden,
lugnare korn på killen, sur Emma, generad kille utan pekfinger och mjuk hårkant i närbilden."""
import functools

import cv2 as cv
import numpy as np

GUY = ('T21', 'T30', 'T31')


def quiet(z, amount=1):
    """Dämpa de vita prickarna i killens hår och väven i jackan. Konturer och sömmar behåller sin skärpa."""
    b, g, r = cv.split(z.astype('int16'))
    top = np.maximum(np.maximum(b, g), r)
    figure = g - np.maximum(b, r) < 12
    # Håret är brunsvart, jackan blågrå. Prickarna är en till tre pixlar stora och försvinner i en median.
    hair = cv.GaussianBlur((figure & (cv.medianBlur(z, 7).max(2) < 95) & (r >= b)).astype('float32'), (0, 0), 1)[:, :, None]
    z = cv.convertScaleAbs(z + .75 * amount * hair * (cv.medianBlur(z, 5).astype('float32') - z))
    even = z
    for _ in range(2):
        even = cv.bilateralFilter(even, -1, 30, 5)
    dark = .8 * amount * cv.GaussianBlur((figure & (top < 150)).astype('float32'), (0, 0), 1)[:, :, None]
    return cv.convertScaleAbs(z + dark * (even.astype('float32') - z))


def smooth(z):
    """Jämn kontur på en figur som förstoras över dubbla storleken. Masken rundas av och färgen dras ut till den nya kanten."""
    c = z[:, :, :3].astype('float32')
    a = 1 - z[:, :, 3:].astype('float32') / 255
    even = cv.GaussianBlur(a, (0, 0), 2)[:, :, None]
    new = np.clip((even - .5) * 2.6 + .5, 0, 1)
    # Förmultiplicerad färg: dela med täckningen där figuren är tät, annars med grannarnas medelfärg.
    near = cv.GaussianBlur(c, (0, 0), 3) / np.maximum(cv.GaussianBlur(a, (0, 0), 3)[:, :, None], 1e-3)
    solid = np.clip((a - .8) * 5, 0, 1)
    straight = solid * c / np.maximum(a, 1e-3) + (1 - solid) * near
    return np.dstack([np.clip(straight * new, 0, 255), 255 * (1 - new)]).round().astype('uint8')


def install():
    import hair
    import look
    import regi11
    f = look.f
    if f.revision12:
        return   # en arbetsprocess ritar flera stycken
    regi11.install()
    f.revision12 = True
    frame = hair.frame

    @functools.lru_cache(None)
    def lean(t):
        """Affin från bålen i viloläget (ruta 13) till bålen i ruta t av T17, mätt utan arm och huvud."""
        def half(u):
            return cv.resize(frame('T17', u), (360, 640), interpolation=cv.INTER_AREA)
        b, g, r = cv.split(half(13).astype('int16'))
        torso = (g - np.maximum(b, r) < 40).astype('uint8')
        torso[:280] = 0
        torso[:, 200:] = 0
        grey = [cv.cvtColor(half(u), cv.COLOR_BGR2GRAY).astype('float32') for u in (13, t)]
        M = cv.findTransformECC(*grey, np.eye(2, 3, dtype='float32'), cv.MOTION_AFFINE,
                                (cv.TERM_CRITERIA_COUNT | cv.TERM_CRITERIA_EPS, 200, 1e-6), torso, 5)[1]
        M[:, 2] *= 2
        return M

    def steady(k, t):
        # Huvudet ligger kvar från ruta 0. Låt bålen göra detsamma, så att halsen inte skär mot kragen.
        z = frame(k, t)
        if k == 'T17' and 13 < t < 53:
            z = cv.warpAffine(z, lean(t), (720, 1280), flags=cv.INTER_CUBIC | cv.WARP_INVERSE_MAP,
                              borderMode=cv.BORDER_REPLICATE)
        return z
    hair.frame = steady
    hair.cel.cache_clear()
    # Knogarna når så här mycket kortare i anslaget (ruta 34). Dörrkanten följer med.
    reach = [np.nonzero((z[380:560, :, 1].astype('int16') - z[380:560, :, 2] < 40).any(0))[0].max()
             for z in (frame('T17', 34), steady('T17', 34))]
    f.door17 = 610 - (reach[0] - reach[1]) * .5 * .79

    # Tagningen 2788 till 2946 börjar i rutor som inte ritas om. Där står killen i bildkanten med sitt gamla korn.
    # Tona in det lugna kornet under åkningen 2846 till 2884, så att det aldrig byts i en stillastående bild.
    def calm():
        return float(np.interp(look.current, [2846, 2884], [0, 1])) if 2788 <= look.current < 2946 else 1
    cel = f.cel
    f.cel = lambda k, t: quiet(cel(k, t), calm()) if k in GUY else cel(k, t)

    play = look.expressions.play

    def sour(q, pose):
        # 2:02. Emma hör killen bakom sig: sänkta inre bryn, smala ögon och mungiporna ner.
        gaze, down, blink, smile, toast, brow, narrow, worry, wide = play(q, pose)
        u = look.expressions.ease(q, 2908, 2918) if q < 2946 else 0
        return gaze, down, blink, smile - 5 * u, toast, brow * (1 - u), narrow + .9 * u, worry - 1.2 * u, wide
    look.expressions.play = sour
    f.matte.cache_clear()
    # 2:32. Närbilden förstorar T34 2,2 gånger och kantljuset följde maskens trappsteg runt Emmas hår.
    matte = f.matte
    f.matte = lambda k, t: smooth(matte(k, t)) if k == 'T34' else matte(k, t)
    paint = look.frame

    def fresh(q):
        if 2846 <= q <= 2884:
            matte.cache_clear()   # samma tagningsruta, ny styrka i varje bildruta
        return paint(q)
    look.frame = fresh
