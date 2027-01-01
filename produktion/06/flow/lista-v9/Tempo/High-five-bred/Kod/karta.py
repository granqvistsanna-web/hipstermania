"""Fotogram hämtade från de levererade MP4-filerna med BT.709."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess as sp,io
from functools import lru_cache
out=Path(__file__).resolve().parents[1]
@lru_cache(None)
def grab(after,n,text=False):
 path=(out if after else out.parent)/('003-Lista.mp4' if text else '003-Lista-utan-text.mp4')
 data=sp.check_output(['ffmpeg','-loglevel','error','-ss',str(n/24),'-i',str(path),'-frames:v','1','-vf','scale=in_color_matrix=bt709,format=rgb24','-c:v','png','-f','image2pipe','-'])
 return Image.open(io.BytesIO(data)).convert('RGB')
ink='#211423';ivory='#fff4dc';honey='#ffbf76';umber='#bc8b73'
width=1920
canvas=Image.new('RGB',(width,5348),ink)
draw=ImageDraw.Draw(canvas)
def text(x,y,title,size,color=ivory,bold=1,anchor='lm'):
 font=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',size,index=bold)
 draw.text((x,y),title,font=font,fill=color,anchor=anchor)
def rule(y):draw.line((62,y,1858,y),fill='#674453',width=2)
def stamp(n):return f'{n//1440:02}:{n//24%60:02}:{n%24:02}'
def pic(img,x,y,w,h):
 canvas.paste(img.resize((w,h),Image.Resampling.LANCZOS),(x,y))
text(62,64,'HIPSTERMANIA     /     003',34,honey)
text(60,163,'Lista',119)
text(1858,85,'Café Publik',52,ivory,1,'rm')
text(1858,151,'24 bilder per sekund',34,honey,0,'rm')
rule(243)
for side,dx in enumerate([62,974]):
 text(dx,299,['FÖRE     /     TEMPO','EFTER     /     TVÅBILD'][side],32,[ivory,honey][side])
 for k,n in enumerate([110,220]):
  pic(grab(side,n,True),dx+450*k,346,432,768)
text(62,1171,'Samma texthöjd i tvåbild och närbild',43)
text(1858,1171,stamp(110)+'    /    '+stamp(220),32,honey,1,'rm')
rule(1234)
rows=[
 (108,(0,375,568,631),'Den ljusa kragen täcker affischen'),
 (314,(500,1153,1000,1378),'Emmas handled går in bakom mudden'),
 (324,(445,646,925,862),'Blicken ligger kvar när Emma blinkar'),
 (220,(146,656,826,962),'Tydligare ögonlock, pappersstruktur och två skilda silverringar'),
 (810,(0,1120,1080,1606),'Ingrid lyfter handen när hon invänder'),
 (1581,(0,1255,1080,1741),'Glasfötterna fångar ljuset från pendlarna'),
 (2889,(440,1070,1080,1358),'Ingrid lägger händerna intill varandra på bordet'),
 (3009,(0,750,1080,1236),'Bådas miner syns när händerna möts')]
for i,(n,rect,label) in enumerate(rows):
 top=1274+i*508
 for side,x in enumerate([62,974]):
  lift={220:178,810:218,2889:167,3009:-160}.get(n,0)*side
  l,t,r,b=rect
  pic(grab(side,n).crop((l,t+lift,r,b+lift)),x,top,882,397)
 text(62,top+445,label,39)
 text(1858,top+445,stamp(n),32,honey,1,'rm')
canvas.save(out/'003-Lista-Fore-efter.jpg',quality=97,subsampling=0)
