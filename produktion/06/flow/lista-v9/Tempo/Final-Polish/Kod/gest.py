"""Två synkrona utsnitt ur original och leverans med originalmix."""
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import tempfile,subprocess as sp
out=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as w:
 label=Image.new('RGB',(1440,84),'#211423')
 draw=ImageDraw.Draw(label)
 font=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',30,index=1)
 for x,txt,col in [(360,'FÖRE     /     TEMPO','#fff4dc'),(1080,'EFTER     /     FINAL POLISH','#ffbf76')]:
  draw.text((x,42),txt,font=font,fill=col,anchor='mm')
 banner=Path(w)/'text.png'
 label.save(banner)
 inputs=[]
 for d in [out.parent,out]:
  inputs+=['-ss','31.25','-i',str(d/'003-Lista-utan-text.mp4')]
 sp.run(['ffmpeg','-v','error','-y',*inputs,'-i',str(banner),'-filter_complex',
 '[0:v]scale=720:1280:flags=lanczos[l];[1:v]scale=720:1280:flags=lanczos[r];[l][r]hstack,pad=1440:1364:0:84[film];[film][2:v]overlay=0:0,format=yuv420p[o]',
 '-map','[o]','-map','1:a','-t','7','-c:v','libx264','-preset','veryfast','-threads','3','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','224k','-movflags','+faststart',str(out/'Kontroll/Ingrid-fore-efter.mp4')],check=True)
