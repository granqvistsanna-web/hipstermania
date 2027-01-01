"""Ljus och ytor för 001 Tempo v3. Alla tider styrs av v2."""

from src import cv, np, f, e, typ, cache, v2, character_texture, polish
import functools
import ctypes as ct
import props, expressions

H, W = 1280, 720
shader = ct.CDLL(str(cache / "light.dylib")).relight
shader.restype = None
shader.argtypes = [ct.c_void_p] * 12 + [ct.c_int, ct.c_float, ct.c_float, ct.c_int, ct.c_float, ct.c_int]


def soft(x, s):
    return cv.GaussianBlur(x, (0, 0), s)


def clip(x):
    return np.clip(x, 0, 1)


def surface(h, w):
    n = rng.standard_normal((h, w), dtype="float32")
    return n * 0.85 + soft(n, 0.87) * 1.5 + soft(n, 3) * 2.65


rng = np.random.default_rng(374)
# Keep the random sequence for the wall identical in both versions.
fibres = surface(800, 1300)
wall = surface(H, W)
silhouettes = []
revision5 = False
face_alpha = None
sourceblend, ingrid, male = f.blend, f.ingrid, f.male
oldfinish, oldprint, oldfx = e.finish, e.redraw, e.fx


def blend(bg, k, t, z, dx, dy, shift=None):
    sourceblend(bg, k, t, z, dx, dy, shift)
    silhouettes.append((k, t, z, dx, dy, shift, []))


def anchor(role, x, y, z, ang):
    if silhouettes:
        silhouettes[-1][-1].append((role, x, y, z, ang))


def emma(bg, role, i, x, y, z, ang, side=1):
    if revision5 and 73 <= current < 98:
        # T05. Mätningen av hudens mitt växlar en halv pixel även i viloläget.
        # Följ huvudets rörelse i bildlagret och lås ansiktet före kamerastoppet.
        key, _, scale, dx, dy, *_ = silhouettes[-1]
        assert key == "T05"
        settle = expressions.ease(current, 73, 85)
        x = dx + scale * (210 - 10 * settle)
        y = dy + scale * (131 - 9 * settle)
    anchor(role, x, y, z, ang)
    assert role == "E"
    speaker, phoneme = f.f.lips[i]
    mouth = phoneme if speaker == role and phoneme else (0, 5, 0, 0)
    expressions.draw(bg, current, f.f.poses[i, role][9:13], mouth, x, y, z, ang, side)


def blond(bg, j, x, y, z, ang, rev):
    anchor("I", x, y, z, ang)
    global face_alpha
    face = ingrid(bg, j, x, y, z, ang, rev)
    if (revision5 and 1793 <= j < 1815) or (f.revision10 and 2245 <= j < 2257):
        face_alpha = face


def others(bg, r, i, x, y, z, angle, j):
    anchor(r, x, y, z, angle)
    return male(bg, r, i, x, y, z, angle, j)


def maps(j):
    m = np.zeros((H, W), np.float32)
    grain = m.copy()
    ids = np.zeros((H, W), np.uint8)
    people = [[360, 600, 1, 0, 0]]
    for k, t, z, dx, dy, shift, heads in silhouettes:
        if k == "T21" and (j < 2734 or 3407 <= j < 3538):
            continue
        if k == "T04":
            continue
        cel = f.matte(k, t)
        if shift:
            cel = f.latch.forearm(cel, shift)
        if k == "T39" and t == 95 and z > 3:
            cel = cel[:, :622]
        s = 0.5 * z
        l = max(0, int(dx) - 4)
        r = min(W, int(dx + cel.shape[1] * s) + 5)
        a = max(0, int(dy) - 4)
        b = min(H, int(dy + cel.shape[0] * s) + 5)
        if k in ("T29", "T32", "T33") and 3737 <= j < 4117:
            r = min(r, f.placed["edge"])
        if r <= l or b <= a:
            continue
        M = np.float32([[s, 0, dx - l], [0, s, dy - a]])
        region = np.s_[a:b, l:r]
        alpha = (
            cv.warpAffine(255 - cv.extractChannel(cel, 3), M, (r - l, b - a)).astype("float32")
            / 255
        )
        # Tungspetsen går utanför hakans silhuett. Ge den ansiktets ljus
        # hela vägen ut i stället för att låta bakgrundens skugga skära in.
        if k in ("T15", "Ingrid-tal") and face_alpha is not None:
            x0, y0, face = face_alpha
            h, w = face.shape
            layer = np.zeros_like(m)
            layer[y0:y0+h, x0:x0+w] = face / 255.0
            np.maximum(alpha, layer[region], out=alpha)
        view = m[region]
        view += alpha * (1 - view)
        if not heads:
            heads = [("", 360, 585, 1.52, 0)]
        heads = sorted(heads, key=lambda h: h[1])
        for n, (role, x, y, u, ang) in enumerate(heads):
            left = 0 if not n else max(0, round((x + heads[n - 1][1]) * 0.5 - l))
            right = (
                r - l if n == len(heads) - 1 else min(r - l, round((x + heads[n + 1][1]) * 0.5 - l))
            )
            if left >= right:
                continue
            size = float(np.clip(u * 0.84, 0.65, 1.85))
            people.append(
                [
                    x + (37 * size if role == "E" else 10 * size),
                    y - 13 * size,
                    size,
                    role == "E",
                    bool(role),
                ]
            )
            sl = np.s_[a:b, l + left : l + right]
            part = alpha[:, left:right]
            ids[sl][part > 0.10] = len(people) - 1
            if not character_texture:
                continue
            # Rotate the face grain in head coordinates. Keep the knit attached to the torso.
            T = M.copy()
            T[0, 2] -= left
            cloth = cv.warpAffine(fibres, T, (right - left, b - a), borderMode=cv.BORDER_REFLECT)
            if role:
                Z = cv.getRotationMatrix2D((350, 238), -ang, np.clip(1.09 * size, 0.8, 1.91))
                Z[:, 2] += [x - l - left - 350, y - a - 238]
                ymax = min(b - a, max(0, round(y - a + 159 * size)))
                if ymax:
                    head = cv.warpAffine(
                        fibres, Z, (right - left, ymax), borderMode=cv.BORDER_REFLECT
                    )
                    mix = clip(
                        (y - a + 159 * size - np.arange(ymax, dtype="float32")) / (63 * size)
                    )
                    cloth[:ymax] += (head - cloth[:ymax]) * mix[:, None]
            grain[sl] += part * (cloth - grain[sl])
    return m, grain, ids, np.float32(people)


def profile(j):
    if j < 60:
        return 4, 0
    if j >= 5324:
        return 2, 0
    if j >= 5180:
        return 1, 0.19
    cool = float(
        np.interp(
            j,
            [0, 2358, 2359, 3160, 3260, 3367, 3538, 3737, 4190, 4191, 4406, 4775, 5179],
            [0, 0, 1, 0.86, 0.84, 0.48, 0.48, 1, 1, 0.48, 0.4, 0.19, 0.15],
        )
    )
    if (
        434 <= j < 476
        or 1627 <= j < 1658
        or 2359 <= j < 2373
        or j == 2514
        or 2558 <= j < 2576
        or 3327 <= j < 3367
    ):
        return 3, cool
    return 0, cool


def grade(im, j):
    scene, cool = profile(j)
    m, grain, ids, actors = maps(j)
    pair = len(actors) > 2
    if j >= 5517:
        return im
    assert im.shape == (H, W, 3)
    b, g, r = cv.split(im.astype("float32"))
    skin = clip((r - g - 32) / 25) * clip((r - 120) / 45) * clip((b - 42) / 35)
    size = 1 if pair else actors[-1, 2]
    phone = float(np.interp(j, [0, 1459, 1484, 1626, 1627, 1741, 1762], [0, 0, 1, 1, 0, 1, 0]))
    out = np.empty_like(im)
    arr = [
        im,
        out,
        m,
        soft(m, 1.25),
        soft(m, 7.6 * size),
        skin,
        soft(skin, 1.55 * size),
        soft(r, 2.1),
        grain,
        wall,
        ids,
        actors,
    ]
    assert all(q.flags.c_contiguous for q in arr)
    shader(*(v.ctypes.data for v in arr), scene, cool, typ.dest(j) / 24, pair, phone, polish)
    return out


def camera(im, z, x, y):
    if z != 1:
        sc = 1080 * z / im.shape[1]
        return cv.warpAffine(
            im,
            np.float32([[sc, 0, 1080 * (1 - z) * x], [0, sc, 1920 * (1 - z) * y]]),
            (1080, 1920),
            flags=cv.INTER_CUBIC,
            borderMode=cv.BORDER_REPLICATE,
        )
    if im.shape[1] != 1080:
        return cv.resize(im, (1080, 1920), interpolation=cv.INTER_CUBIC)
    return im


def finish(z, j):
    global relit
    if j >= 5517:
        relit = None
        return z
    source = z if z.shape[:2] == (H, W) else cv.resize(z, (W, H), interpolation=cv.INTER_AREA)
    lit = grade(source, j)
    if source is not z:
        delta = cv.subtract(lit, source, dtype=cv.CV_16S)
        lit = cv.add(
            z, cv.resize(delta, z.shape[1::-1], interpolation=cv.INTER_CUBIC), dtype=cv.CV_8U
        )
    relit = oldfinish(lit, j)
    return oldfinish(z, j)


def lettering(im, layers, z, x, y):
    global delta
    # Keep the original colour samples for the v2 finger and sleeve masks.
    delta = None if relit is None else cv.subtract(camera(relit, z, x, y), im, dtype=cv.CV_16S)
    oldprint(im, layers, z, x, y)


def highlights(im, j):
    if delta is not None:
        cv.add(im, delta, im, dtype=cv.CV_8U)
    return oldfx(im, j)


@functools.lru_cache(maxsize=1)
def entrance():
    v = cv.VideoCapture(str(v2))
    ret = []
    for i in range(48):
        ok, img = v.read()
        assert ok
        ret.append(img)
    v.release()
    return ret


def frame(q):
    global current, face_alpha
    face_alpha = None
    current = q
    silhouettes.clear()
    if q < 48:
        # Source from the approved intro, already cropped in v2.
        return opening(entrance()[q], q)
    return e.paint(q)


def opening(im, q):
    small = cv.resize(im, (W, H), interpolation=cv.INTER_AREA)
    bias = cv.subtract(grade(small, q), small, dtype=cv.CV_16S)
    return cv.add(im, cv.resize(bias, (1080, 1920), interpolation=cv.INTER_CUBIC), dtype=cv.CV_8U)


def setup():
    f.clean_gaps = polish
    if not character_texture:
        f.finish_hair = functools.partial(f.finish_hair, texture=False)
    f.blend = blend
    f.f.draw = emma
    f.ingrid = blond
    f.male = others
    e.finish = finish
    e.redraw = lettering
    e.fx = highlights
    # Satin highlights mapped to each can, shared by both prop rendering paths.
    art = props.sprite("slots")
    h, w = art.shape[:2]
    u = np.arange(w, dtype=np.float32) / w
    stripe = np.exp(-(((u - 0.223) / 0.058) ** 2))[None, :, None] * np.float32([0.044, 0.097, 0.16])
    stripe += np.exp(-(((u - 0.861) / 0.037) ** 2))[None, :, None] * np.float32(
        [0.144, 0.107, 0.068]
    )
    arr = art[:, :, :3].astype("float32") * 0.976
    art[:, :, :3] = np.clip(arr + (255 - arr) * stripe, 0, 255)


setup()
