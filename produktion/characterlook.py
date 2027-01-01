"""Gemensam figurstil för förhandsvisning och export av Hipstermania."""
import json
import os
import sys
from pathlib import Path

settings = json.loads(Path(__file__).with_name("character-look.json").read_text(encoding="utf-8"))
look = os.environ.get("CHARACTER_LOOK") or settings["default"]
if __name__ == "__main__" and sys.argv[1:]:
    flags = {"--polish": "polished", "--no-character-texture": "clean", "--paper": "paper"}
    if len(sys.argv) != 2 or sys.argv[1] not in flags:
        sys.exit("Välj --polish, --no-character-texture eller --paper.")
    look = flags[sys.argv[1]]

if look not in settings["suffix"]:
    sys.exit(f"Okänd figurstil {look!r}")
variant = settings["suffix"][look]
character_texture = look == "paper"
polish = look == "polished"
neck_style = settings["emmaNeckShadow"]
emma_neck_shadow = polish and neck_style["enabled"]
shadow_rgb = tuple(neck_style["attenuationRGB"])
if len(shadow_rgb) != 3 or not all(0 <= value <= 1 for value in shadow_rgb):
    raise ValueError("Ange tre värden mellan 0 och 1 för emmaNeckShadow.attenuationRGB.")


def shade_emma_neck(image, x=None, y=None, width=None, *, tilt=0., strength=1.,
                    visible=None, tracker=None):
    """Lägg skuggan på Emmas BGR-lager en gång, före rekvisita och beskärning.

    Spåra automatiskt om x, y och width saknas. Skicka en separat Tracker
    per tagning för sekventiell rendering. Vid parallella anrop analyseras
    rutorna oberoende. En manuell mätning gäller bara den aktuella rutan.
    Negativ halsbredd spegelvänder
    formen. Lutningen anges i radianer. Synlighetsmasken är 0–1.
    """
    if not emma_neck_shadow or strength <= 0 or width == 0:
        return image
    import numpy as np

    if x is None and y is None and width is None:
        if neck_style['tracking'] != 'auto':
            return image
        if tracker is None:
            if __package__:
                from . import emmajaw as tracker
            else:
                import emmajaw as tracker
        point = tracker.locate(image)
        if point is None:
            return image
        x, y, width, tilt, opacity = point
        strength *= opacity
    elif x is None or y is None or width is None:
        raise ValueError('Ange hela käkpunkten (x, y, width) eller låt spårningen hitta den.')

    def ramp(v, low, high):
        return np.clip((v - low) / (high - low), 0, 1)

    scale = abs(width) / 64
    radius = 92 * scale
    h, w = image.shape[:2]
    left, top = max(0, int(x-radius)), max(0, int(y-radius))
    right, bottom = min(w, int(x+radius)+1), min(h, int(y+radius)+1)
    if left >= right or top >= bottom:
        return image
    patch = image[top:bottom,left:right,:3]
    j, i = np.ogrid[top:bottom,left:right]
    u, v = (i-x)/scale, (j-y)/scale
    c, s = np.cos(tilt), np.sin(tilt)
    dx, dy = np.sign(width)*(c*u+s*v), c*v-s*u
    edge = dy - .26*dx - .001*dx**2
    depth = 26 - .0038*dx**2
    shade = ramp(edge,-1,2.4) * ramp(depth-edge,-2,4) * ramp(dx,-73,-39) * ramp(dx,6,5)
    red = patch[:,:,2].astype('f')
    skin = ramp(red,169,218) * ramp(red-patch[:,:,1],19,46) * ramp(patch[:,:,1].astype('f'),65,110)
    if visible is not None:
        skin *= np.clip(visible[top:bottom,left:right],0,1)
    amount = (shade * skin * min(strength,1.) * (.86 + .14*ramp(edge,16,1))).astype('f')
    patch[:] = np.rint(patch * (1 - amount[:,:,None] * np.float32(shadow_rgb[::-1])))
    return image


if __name__ == "__main__":
    print(look)
