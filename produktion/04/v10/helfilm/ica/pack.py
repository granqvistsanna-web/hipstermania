"""Portable prompt, character references and a short demonstration."""
from pathlib import Path
import zipfile
here=Path(__file__).resolve().parent
models=here.parents[4]/'characters'
short=(here/'Next-Episode.txt').read_text()
a=short.index('In the Hipstermania workspace')
b=short.index('Preserve earlier versions.')
short=short[:a]+('Use the accompanying Hipstermania-Prompt.md, Style-Frames.jpg and character model sheets. '
    'In Before-After.mp4, use the right side marked ICA for performance and the soundtrack for timing. ')+short[b:]
guide=(here/'Hipstermania-Prompt.md').read_text()
a=guide.index('In this workspace')
b=guide.index('The finished film')
guide=guide[:a]+('See the [reference frames](Style-Frames.jpg), the right-hand picture in the [comparison reel](Before-After.mp4) '
    'and the [Emma](Emma.png) and [Ingrid](Ingrid.png) turnarounds. ')+guide[b:]
guide=guide.replace('against the pause at 03:17.7','in the last shot of the comparison reel')
with zipfile.ZipFile(here/'Hipstermania-Recipe.zip','w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
    z.writestr('Next-Episode.txt',short)
    z.writestr('Hipstermania-Prompt.md',guide)
    for n in ['Emma','Ingrid']:
        z.write(models/n.lower()/'sheets/01-Modell.png',n+'.png')
    for f in ('Style-Frames.jpg','Before-After.mp4'):
        z.write(here/f,f)
with zipfile.ZipFile(here/'Hipstermania-Recipe.zip') as z:
    assert z.testzip() is None and len(z.namelist())==6
