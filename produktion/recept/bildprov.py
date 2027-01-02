"""Kontaktkartor från de granskade klippen. Läs BT.709 ur MP4, behåll bildens proportioner."""
from pathlib import Path
from io import BytesIO
import subprocess
from PIL import Image, ImageDraw, ImageFont

here = Path(__file__).resolve().parent
prod = here.parent
sources = [
    ('001   /   Toalettkön', prod/'ljus/001-Toalettkon-v19.mp4', [(4,40,285), (32.25,40,390)]),
    ('002   /   Balkongen', prod/'ljus/002-Balkongen.mp4', [(5,0,430), (11,40,390)]),
    ('003   /   Lista', prod/'06/ljus-003/v10/003-Lista.mp4', [(8,70,335), (11,40,230)]),
]
before = ('003   /   Före', prod/'06/review-v10/003-Lista.mp4', sources[2][2])


def frame(movie, t):
    data = subprocess.check_output(['ffmpeg','-loglevel','error','-ss',str(t),'-i',str(movie),
        '-frames:v','1','-vf','scale=in_color_matrix=bt709,format=rgb24','-f','image2pipe','-c:v','png','-'])
    return Image.open(BytesIO(data))


def sheet(columns, dest):
    width, h = 536, 500
    card = Image.new('RGB', (len(columns)*(width+8)-8, 2*h+76), '#211527')
    pen = ImageDraw.Draw(card)
    font = ImageFont.truetype(str(Path.home()/'Library/Fonts/InstrumentSans-Bold.ttf'),34)
    for i, (title, movie, shots) in enumerate(columns):
        x = i*(width+8)
        pen.text((x+width/2,33), title, font=font, fill='#FFCB6A', anchor='mm')
        for j,(t,left,top) in enumerate(shots):
            img = frame(movie,t)
            assert img.size == (1080,1920)
            crop = img.crop((left,top,left+1005,top+938))
            card.paste(crop.resize((width,h),Image.Resampling.LANCZOS),(x,68+j*(h+8)))
    card.save(here/dest,quality=96,subsampling=0)


def necks():
    rows = [
        ('001   /   Toalettkön', prod/'001-TikTok-Tempo-v19-polerad.mp4', 268, 473, 1158),
        ('002   /   Balkongen', prod/'002-TikTok-Tempo-v14-polerad.mp4', 120, 402, 1062),
        ('003   /   Lista', before[1], 2940, 555, 891),
    ]
    card = Image.new('RGB',(1016,1080),'#211527')
    pen = ImageDraw.Draw(card)
    font = ImageFont.truetype(str(Path.home()/'Library/Fonts/InstrumentSans-Bold.ttf'),24)
    for i,(title,old,n,x,y) in enumerate(rows):
        for j,movie in enumerate([old,sources[i][1]]):
            left, top = j*512, i*360
            text = title+'   /   Före' if j==0 else 'Med halsskugga'
            pen.text((left+252,top+24),text,font=font,fill='#FFCB6A',anchor='mm')
            img = frame(movie, n/24)
            card.paste(img.crop((x-252,y-152,x+252,y+152)),(left,top+48))
    card.save(here/'Hals-001-003.jpg', quality=97,subsampling=0)


if __name__ == '__main__':
    necks()
    sheet(sources, 'Ljus-001-003.jpg')
    sheet([before, ('003   /   Polerad', *sources[2][1:])], 'Ljus-003-fore-efter.jpg')
