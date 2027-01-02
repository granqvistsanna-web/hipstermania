from PIL import Image,ImageDraw,ImageFont
a=Image.new('RGB',(1260,842),'#22161e')
for i,name in enumerate(['A   Parken i dis','B   Taken i skymning','C   Ljus från sidan']):
 x=16+i*416
 a.paste(Image.open('bakgrunder/%d.jpg'%(i+1)).resize((396,704),Image.Resampling.LANCZOS),(x,24))
 d=ImageDraw.Draw(a);d.text((x+4,753),name,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf',30),fill='#ffdfb4')
a.save('Bakgrundsval.jpg',quality=94)
