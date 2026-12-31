"""A visual reference sheet made from actual finished frames, without retouching."""
from PIL import Image,ImageFont,ImageDraw
from build import here,name,work
from pathlib import Path
import subprocess as sp
def font(size,bold=0):
    return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',size,index=bold)
def frame(n,source):
    args=['ffmpeg','-nostdin','-v','error','-ss',str(n/24),'-threads','2','-i',source,
          '-vf','scale=432:768:flags=lanczos','-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-']
    return Image.frombytes('RGB',(432,768),sp.check_output(args))
def sheet():
    paper,amber,ink='#f6ead1','#eeab63','#19141e'
    out=Image.new('RGB',(1888,1910),ink)
    draw=ImageDraw.Draw(out)
    draw.text((49,26),'HIPSTERMANIA',font=font(53,2),fill=paper)
    draw.text((1836,51),'04     /     TOALETTKÖN OCH SEJDELN       •       24 FPS',font=font(25),fill=amber,anchor='rm')
    samples=[(661,'Emma'),(1017,'Ingrid'),(2355,'Gesture'),(3675,'Shared grip'),
             (3959,'Thumb pressure'),(4044,'Boot profile'),(4087,'Weight shift'),(5185,'Night exterior')]
    for j,(n,label) in enumerate(samples):
        x=50+(j%4)*452
        y=114+(j//4)*880
        out.paste(frame(n,here/name),(x,y))
        draw.text((x,y+789),label,font=font(29,2),fill=paper)
        draw.text((x+431,y+793),f'{n//1440:02}:{n//24%60:02}:{n%24:02}',font=font(23),fill=amber,anchor='ra')
    out.save(here/'Style-Frames.jpg',quality=95,subsampling=0)
if __name__=='__main__':sheet()
