"""Två synkrona utsnitt per klipp och en gemensam ljudkälla."""
from pathlib import Path
import subprocess as sp, os
from PIL import Image,ImageDraw,ImageFont
src=Path(__file__).parent.resolve()
os.chdir(src.parents[3]/'renders/kontroll7')
def run(*a):sp.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
font=lambda n,i=1:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',n,index=i)
files=[];audio=[]
# 1280 × 720, två lika stora rutor. Ingen text i motivet.
for j,(start,end,portrait,title) in enumerate([
 (905,1063,1,'Lästid vid bildbytet'),(1481,1591,1,'Blicken och klunken'),
 (2622,2762,1,'Samma texthöjd genom klippet'),(3865,3952,1,'Pekhanden'),
 (4184,4312,1,'Vaktens avbrott')]):
 f='Toalettkon-v6'+('-9x16' if portrait else '')+'.mp4'
 bg=Image.new('RGB',(1280,720),'#1c1420');g=ImageDraw.Draw(bg)
 w,h=(342,608) if portrait else (622,350)
 x=640-w-9;y=66 if portrait else 186
 for label,x0,col in [('FÖRE',x+w/2,'#d9b3a5'),('EFTER',649+w/2,'#ffcb78')]:
  g.text((x0,y-33),label,font=font(23),fill=col,anchor='mm')
 def tc(i):return f'{i//1440:02}:{i//24%60:02}:{i%24:02}'
 g.text((640,y+h+(23 if portrait else 47)),title+'   /   '+tc(start)+' – '+tc(end-1),font=font(20 if portrait else 24),fill='#fff0d6',anchor='mm')
 bg.save('canvas.png')
 cmd=['-i','canvas.png']
 for folder in ('fore','efter'):cmd+=['-threads','3','-ss',str(start/24),'-i',str(Path(folder)/f)]
 n=end-start
 vf=';'.join([f'[{k}:v]trim=end_frame={n},setpts=N/(24*TB),scale={w}:{h},setsar=1[{k}v]' for k in (1,2)])
 vf+=f';[0:v]loop=loop={n}:size=1:start=0,settb=1/24,setpts=N[bg];[bg][1v]overlay={x}:{y}:shortest=1[l];[l][2v]overlay=649:{y}:shortest=1[v]'
 name=f'ab{j}.mp4'
 run(*cmd,'-filter_complex_threads','2','-filter_complex',vf,'-map','[v]','-frames:v',str(n),'-r','24','-an','-c:v','libx264','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-preset','veryfast','-threads','4','-crf','15','-pix_fmt','yuv420p',name)
 actual=int(sp.check_output(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',name]))
 print(j,n,actual,flush=True)
 assert actual==n
 files.append("file '"+name+"'\n")
 audio.append(f'[1:a]atrim=start_sample={round(start*44100/24)}:end_sample={round(end*44100/24)},asetpts=PTS-STARTPTS,afade=in:d=0.012,afade=out:st={n/24-.016}:d=0.016[a{j}]')
Path('ab.txt').write_text(''.join(files))
af=';'.join(audio)+';'+''.join(f'[a{j}]' for j in range(len(audio)))+f'concat=n={len(audio)}:v=0:a=1[a]'
run('-f','concat','-i','ab.txt','-i','fore/Toalettkon-v6.mp4','-filter_complex',af,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',src/'Fore-efter.mp4')
