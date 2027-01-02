"""Omvandla omslagstitlarna till vektorkonturer i Arial Black."""
import json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from klipp import CUTS

font = TTFont('/System/Library/Fonts/Supplemental/Arial Black.ttf')
glyphs = font.getGlyphSet()
cmap = font.getBestCmap()
scale = 71 / font['glyf'][cmap[ord('H')]].yMax

def title_svg(title):
    pen = SVGPathPen(glyphs)
    x = 0
    for ch in title:
        glyph = glyphs[cmap[ord(ch)]]
        glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, 0)))
        x += glyph.width * scale - 1.7
    width = x + 1.7
    k = min(1, 890 / width)
    left = 540 - width * k / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">'
            f'<rect x="{left-35}" y="1267" width="{width*k+70}" height="149" rx="25" fill="#060606"/>'
            f'<path fill="white" transform="translate({left} 1370) scale({k} 1)" d="{pen.getCommands()}"/></svg>')

if __name__ == '__main__':
    print(json.dumps({c[-2]:title_svg(c[-2]) for c in CUTS}))
