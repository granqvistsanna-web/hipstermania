"""Läs leveransfilen och spara alla skarvar samt kontaktkartan. Bildnummer från noll."""
from pathlib import Path
import cv2 as cv,numpy as np,subprocess as sp,os,json,sys,hashlib
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).parent)
root=Path('../../..')
d=Path(os.environ['D'])
old=root/'002-TikTok.mp4'
new=root/'002-TikTok-polerad.mp4'
# Första ruta, representativ ruta, rubrik
shots=[
(0,32,'Tändningen'),(72,134,'Om Johan frågar'),(204,258,'Två kvar'),(319,351,'Han skulle fatta'),
(396,438,'Skickat 00.18'),(468,502,'Inte trygg här'),(612,687,'Diskussionen'),(714,858,'Antirasist'),
(946,978,'Så här'),(1015,1031,'Jag fick hålla hans öl'),(1080,1154,'Basisten'),(1176,1219,'Elvan'),
(1368,1408,'Askan'),(1464,1511,'Frågetecknet'),(1548,1599,'Till Maja sen?'),(1667,1726,'Det vet ju inte han'),
(1772,1901,'Bra på att förklara'),(1955,1965,'Åh, fy fan'),(1990,2130,'Ledig tid'),(2185,2193,'Vad skickade du?'),
(2208,2251,'Rummet'),(2415,2465,'Gud vad du håller på'),(2516,2534,'Fimpningen'),(2547,2589,'Rutan'),
(2636,2669,'Hörrni'),(2676,2688,'Nej'),(2708,2728,'Leendet'),(2739,2756,'Nu'),
(2768,2829,'I köket'),(2864,2900,'Bakom glaset'),(2936,2947,'Johan!'),(2968,3022,'Kom ut själv'),
(3040,3104,'Pedalen'),(3126,3158,'For the road'),(3172,3184,'Blicken'),(3194,3215,'Basisten'),
(3228,3250,'Varsågod'),(3275,3333,'Hälsa')]
def read(file,w=180,h=320,select=''):
 select="select='"+select+"'," if select else '' 
 cmd=['ffmpeg','-nostdin','-v','error','-threads','3','-i',file,'-an','-filter_threads','2','-vf',select+f'scale={w}:{h}:flags=area','-fps_mode','passthrough','-pix_fmt','bgr24','-f','rawvideo','-']
 p=sp.Popen(cmd,stdout=sp.PIPE)
 while True:
  b=p.stdout.read(w*h*3)
  if not b:break
  yield np.frombuffer(b,dtype=np.uint8).reshape(h,w,3)
 assert p.wait()==0
def scan(file,tag):
 cuts=[x[0] for x in shots[1:]]
 if tag=='fore': cuts=[727 if i==714 else 3130 if i==3126 else i for i in cuts if i not in (1080,1548,2739)]
 chosen={i for t in cuts for i in range(t-12,t+12)}
 stills={x[1] for x in shots}
 keep={};diff=[];last=None
 for i,f in enumerate(read(file)):
  if i in chosen or i in stills:keep[i]=f
  # Dölj undertexten i mätningen, men behåll den i kontrollbilderna.
  crop=cv.resize(f[70:285],(72,86))
  if last is not None:diff.append((round(cv.absdiff(crop,last).mean(),2),i))
  last=crop
 assert i==3347
 assert len(chosen-stills)<=len(keep)
 for group in range(0,len(cuts),7):
  labels=cuts[group:group+7]
  out=np.zeros((len(labels)*210,12*101+65,3),np.uint8)
  for row,t in enumerate(labels):
   cv.putText(out,str(t),(2,row*210+106),0,.64,(200,221,255),1,cv.LINE_AA)
   for j in range(24):
    y=row*210+105*(j//12);x=63+(j%12)*101
    out[y:y+102,x:x+99]=cv.resize(keep[t+j-12][80:264],(99,102),interpolation=cv.INTER_AREA)
  cv.imwrite(str(d/f'{tag}-{group//7}.jpg'),out,[1,94])
 # Reala 24 fps och 12 fps för uppspelning av varje skarv, 12 + 12 rutor.
 pipe=sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-s','180x320','-pix_fmt','bgr24','-framerate','24','-i','-','-c:v','libx264','-threads','2','-crf','14','-pix_fmt','yuv420p',d/f'{tag}-skarvar.mp4'],stdin=sp.PIPE)
 for t in cuts:
  for i in range(t-12,t+12):pipe.stdin.write(keep[i])
 pipe.stdin.close();assert pipe.wait()==0
 print(tag,'Största skillnader inom klipp',[(v,i) for v,i in sorted(diff,reverse=True) if i not in cuts][:20],flush=True)
 if tag=='efter':
  results=dict(cuts=cuts,top_changes=sorted(diff,reverse=True)[:85],sha256=hashlib.sha256(file.read_bytes()).hexdigest())
  (d/'qa.json').write_text(json.dumps(results,indent=1))
def font(size):return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',size)
def contact():
 w,h=270,480
 still={s[1] for s in shots}
 selected='+'.join(f'eq(n,{i})' for i in sorted(still))
 values=[Image.fromarray(a[:,:,::-1]) for a in read(new,w,h,selected)]
 assert len(values)==len(still)
 frames=dict(zip(sorted(still),values))
 assert len(frames)==len(shots)
 canvas=Image.new('RGB',(6*292+36,7*548+148),'#101824')
 draw=ImageDraw.Draw(canvas)
 draw.text((30,22),'HIPSTERMANIA    /    002     Balkongen',font=font(46),fill='#ffe9cb')
 draw.text((32,83),'TIKTOK     •     2 min 19,5 s     /     24 b/s     /     1080 × 1920',font=font(20),fill='#dfab74')
 for j,(a,b,title) in enumerate(shots):
  x=29+j%6*292;y=136+j//6*548
  canvas.paste(frames[b],(x,y))
  draw.text((x,y+h+7),f'{j+1:02}    {a//1440:02}:{a//24%60:02}:{a%24:02}',font=font(16),fill='#dfab74')
  draw.text((x,y+h+29),title,font=font(20),fill='#fff5dc')
 canvas.save(root/'002-TikTok-kontaktkarta.jpg',quality=95,subsampling=0)
def comparison():
 segments=[(12,60),(923,1040),(1492,1590),(2559,2595),(2638,2678),(3126,3172),(3228,3274),(3311,3341)]
 frames={i for a,b in segments for i in range(a,b)}
 def wanted(file):
  yield from read(file,540,960,'+'.join(f'between(n,{a},{b-1})' for a,b in segments))
 label=Image.new('RGB',(1104,72),'#101824')
 pen=ImageDraw.Draw(label)
 for x,title in [(12,'FÖRE'),(562,'EFTER')]:
  pen.text((x,19),title,font=font(29),fill='#ffebcc')
 head=np.array(label)[:,:,::-1]
 dest=d/'jamforelse.mp4'
 p=sp.Popen(['ffmpeg','-nostdin','-y','-v','error','-f','rawvideo','-s','1104x1044','-pix_fmt','bgr24','-framerate','24','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','4','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-movflags','+faststart',dest],stdin=sp.PIPE)
 buf=np.empty((1044,1104,3),np.uint8);buf[:]=(36,24,16);buf[:72]=head
 for i,(before,after) in enumerate(__import__('itertools').zip_longest(wanted(old),wanted(new))):
  buf[72:1032,8:548]=before;buf[72:1032,556:1096]=after
  p.stdin.write(buf)
 p.stdin.close();assert p.wait()==0 and i+1==len(frames)
 dest.replace(root/'002-TikTok-fore-efter.mp4')
 print('Jämförelse',len(frames),'rutor utan ljud')
if __name__=='__main__':
 if 'fore' in sys.argv:scan(old,'fore')
 elif 'scan' in sys.argv:scan(new,'efter')
 elif 'bilder' in sys.argv:contact();comparison()
 else:
  scan(new,'efter');contact();comparison()
