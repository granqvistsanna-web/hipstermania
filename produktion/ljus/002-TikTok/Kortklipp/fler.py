"""Bygg enbart kortklipp 09 till 13 från den färdigljussatta filmen."""
from klipp import export, here

dest = here / '09-13'
# Källrutor vid 24 bilder/s. Slutrutan ingår inte.
cuts = [
    ('002-09-Om-Johan-fragar', [(18,80),(2621,2688)], 'vi har övat på det här'),
    ('002-10-Han-repar', [(370,420),(1256,1454)], 'han hinner lägga upp en bild men inte svara på ett sms'),
    ('002-11-En-till-dig', [(199,370),(3318,3412)], 'klart jag räknade med dig'),
    ('002-12-Pa-min-lediga-tid', [(2058,2316)], 'jag tänker inte lägga en sekund till på det här'),
    ('002-13-Tatueringen', [(1456,1657)], 'det räckte med tre pixlar'),
]
def covers():
    from PIL import Image, ImageDraw, ImageFont
    import io, subprocess
    # Bildruta i respektive klipp, skylt och beskärningens vänsterkant.
    specs = [(121,'om johan frågar',112),(154,'han repar',178),
             (246,'en till dig',80),(161,'på min lediga tid?',16),(62,'vänta lite',114)]
    strip = Image.new('RGB',(1362,480),'white')
    for j,((name,_,_),(frame,label,left)) in enumerate(zip(cuts,specs)):
        shot = subprocess.check_output(['ffmpeg','-loglevel','error','-ss',str(frame/24),
            '-i',dest/(name+'.mp4'),'-frames:v','1','-vf',
            f'crop=846:1504:{left}:416,scale=1080:1920:flags=lanczos',
            '-f','image2pipe','-c:v','png','-'])
        im=Image.open(io.BytesIO(shot)).convert('RGB')
        pen=ImageDraw.Draw(im)
        for size in range(95,65,-1):
            font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Black.ttf',size)
            a,b,c,d=pen.textbbox((0,0),label,font=font)
            if c-a<=880:break
        w=(c-a)//2+36
        pen.rounded_rectangle((540-w,1265,540+w,1415),radius=23,fill=(5,5,5))
        pen.text((540-(c+a)//2,1340-(b+d)//2),label,font=font,fill='white')
        im.save(dest/'Omslag'/(name[:6]+'.jpg'),quality=96,subsampling=0)
        strip.paste(im.resize((270,480),Image.Resampling.LANCZOS),(273*j,0))
    strip.save(dest/'Omslag.jpg',quality=94)

if __name__ == '__main__':
    for folder in ('Text', 'Omslag'):
        (dest / folder).mkdir(exist_ok=True,parents=True)
    for i,(name,spans,_) in enumerate(cuts):
        # I 09 börjar Ingrids närbild fyra rutor före ”Absolut”.
        # Johan syns igen tre rutor innan ”Nej!” klingat ut.
        # Behåll tvåbilden under de rutorna. Samma ljud och texttid.
        export(name,spans,dest=dest,hold_tails=[4,3] if i==0 else None)
    (dest/'Inlagg.txt').write_text('\n\n'.join(c[2] for c in cuts)+'\n')
    covers()
