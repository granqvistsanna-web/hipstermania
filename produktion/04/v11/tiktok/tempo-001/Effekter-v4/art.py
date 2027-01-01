"""Paper inserts and practical effects for the 24 fps Tempo timeline."""
from frames import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
from functools import lru_cache as cache
from math import sin,cos,pi,exp
import random
old=os.getcwd()
os.chdir('../Regi');sys.path.insert(0,os.getcwd())
import typotempo as typ
os.chdir(old)
cv.setNumThreads(1)
W,H=1080,1920
cream='#fff0cc';ink='#22162a';gold='#ffc869';red='#ca3c56'
def clip(x):return max(0,min(1,x))
def ease(x):
 x=clip(x);return x*x*(3-2*x)
def pop(x):
 x=clip(x)-1;return 1+2.55*x**3+1.55*x*x
def blank(w,h):return Image.new('RGBA',(w,h))
def draw(im):return ImageDraw.Draw(im)
@cache(64)
def font(size,f):return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+f+'.ttf',size)
def txt(d,x,y,s,size,col=cream,f='Arial Bold',align='mm'):
 d.text((x,y),s,font=font(size,f),fill=col,anchor=align)
def dot(d,x,y,r,c,ry=None):
 b=ry or r;d.ellipse((x-r,y-b,x+r,y+b),c)
def paper(im,amt=7,seed=8):
 a=np.array(im);h,w=a.shape[:2];rng=np.random.default_rng(seed)
 g=rng.normal(0,amt,(h,w)).astype('f')+cv.resize(rng.normal(0,amt*.48,(max(2,h//6),max(2,w//6))).astype('f'),(w,h))
 a[:,:,:3]=np.clip(a[:,:,:3].astype('f')+g[:,:,None],0,255)
 return Image.fromarray(a)
def paste(im,obj,x,y,sc=1,angle=0,shadow=0,alpha=1):
 if sc<.015 or alpha<.01:return
 if sc!=1:obj=obj.resize((max(1,round(sc*obj.width)),max(1,round(sc*obj.height))),Image.Resampling.LANCZOS)
 if angle:obj=obj.rotate(angle,Image.Resampling.BICUBIC,expand=True)
 X=round(x-obj.width/2);Y=round(y-obj.height/2)
 mask=obj.getchannel('A')
 if alpha<1:mask=mask.point(lambda a:round(a*alpha))
 if shadow:
  sh=ImageOps.expand(mask,shadow*3).filter(ImageFilter.GaussianBlur(shadow)).point(lambda a:a*.56)
  im.paste('#140d1b',(X-3*shadow,Y-2*shadow,X-3*shadow+sh.width,Y-2*shadow+sh.height),sh)
 im.paste(obj,(X,Y),mask)
def finish(im,q):
 return typ.title(cv.cvtColor(np.array(im),cv.COLOR_RGB2BGR),q)
@cache(12)
def scene(c1,c2,x=540,y=880,r=880):
 yy,xx=np.mgrid[:H:4,:W:4]
 z=np.exp(-((xx-x)**2+(yy-y)**2)/r**2)
 a=cv.resize((np.array(c1)+(np.subtract(c2,c1))*z[:,:,None]).astype('uint8'),(W,H))
 return paper(Image.fromarray(a),5)
def light(im,x,y,r,col,amt):
 l=max(0,int(x-r));t=max(0,int(y-r));b=min(H,int(y+r));u=min(W,int(x+r))
 if b<=t or u<=l:return
 yy,xx=np.mgrid[t:b:3,l:u:3]
 al=np.exp(-5*((xx-x)**2+(yy-y)**2)/r**2)*amt
 a=im[t:b,l:u]
 a[:]=cv.add(a,cv.resize(np.clip(al[:,:,None]*col[::-1],0,255).astype('uint8'),(u-l,b-t)))
def star(im,x,y,r,level=1):
 if r<1:return
 light(im,x,y,r*3.1,(243,175,84),.55*level)
 p=np.array([(0,-1),(.12,-.17),(.69,0),(.12,.17),(0,1),(-.12,.17),(-.69,0),(-.12,-.17)])
 cv.fillPoly(im,[np.round(p*r+[x,y]).astype('i')],(200,248,255),cv.LINE_AA)
@cache(4)
def poster(k):
 # The sheet is one print asset. Reveal each of the four panels independently.
 sheet=Image.open('Pustervik.png').convert('RGBA')
 x,y=(k%2)*561,(k//2)*701
 return sheet.crop((x+1,y+1,x+560,y+700)).resize((431,539),Image.Resampling.LANCZOS)
def posters(q):
 im=scene((18,15,28),(94,60,54)).copy()
 d=draw(im)
 for i in range(1,9):d.line((0,i*235,1080,i*235-30),'#281a25',4)
 for i,(f,x,y,ang) in enumerate([(639,300,740,4),(647,766,754,-3),(655,303,1314,-3),(670,776,1327,4)]):
  t=(q-f)/5
  if t<0:continue
  paste(im,poster(i),x,y-12*(1-ease(t)),1+.07*(1-ease(t)),ang+2*(1-ease(t)),14)
 return finish(im,q)
@cache(1)
def tag():
 a=blank(440,203);d=draw(a)
 d.polygon([(4,100),(84,5),(436,5),(436,198),(84,198)],'#f6d692')
 d.line((90,17,421,17,421,185,90,185),red,4)
 dot(d,63,100,20,'#b7793e');dot(d,63,100,11,ink)
 txt(d,254,110,'900 kr',110,'#692437','Bradley Hand Bold')
 return paper(a,8)
@cache(1)
def like():
 a=blank(168,168);d=draw(a);dot(d,84,84,83,'#344e82');dot(d,84,81,76,'#527dc3')
 d.rounded_rectangle((28,76,51,127),5,cream)
 d.polygon([(58,77),(78,59),(86,32),(95,31),(104,40),(100,68),(131,68),(139,78),(125,125),(58,125)],cream)
 for i in range(4):dot(d,130-3*i,79+12*i,8,cream)
 return paper(a,4)
@cache(1)
def comment():
 a=blank(840,258);d=draw(a)
 d.rounded_rectangle((0,0,839,255),22,'#fff2dc')
 d.rectangle((25,28,158,161),'#bcc5d0')
 dot(d,91,78,35,'#f8ebdc');d.pieslice((36,115,146,208),180,360,'#f8ebdc')
 txt(d,182,54,'Johan Westerbo',44,'#34568b',align='lm')
 txt(d,182,119,'Tråkigt att du känner så',53,ink,'Arial',align='lm')
 txt(d,182,201,'Gilla    ·    Svara',38,'#365788',align='lm')
 return paper(a,4)
def social(im,q):
 if 297<=q<314:
  t=q-297;u=pop(t/5);a=-10+16*sin(t*.55)*exp(-t*.14)
  x=550+146*u;y=1390+130*u
  d=draw(im);d.line([(573,1253),(545,1321),(553,1390),(x-154*u,y+155*u*sin(a*pi/180))],'#e8c994',5)
  paste(im,tag(),x,y,u,a,9)
 if 769<=q<803:
  t=q-769
  y=548+10*(1-ease(t/5))
  paste(im,comment(),491,y,.94,-2,12)
  if q>=783:
   z=pop((q-782)/5)
   paste(im,like(),727,626,.425*z,0,6)
   if q>=786:txt(draw(im),814,629,'1',54,'#365788')
 if 858<=q<889:
  t=q-858
  a=-39*ease((t-5)/6)+45*ease((t-15)/4)-6*ease((t-19)/5)
  paste(im,like(),161,747,1.22*pop((t+1)/6)*(1-ease((t-26)/5)),a,9)
 if 1094<=q<1152:
  n=round(86*(1-(1-clip((q-1094)/23))**1.5)) if q<1131 else 1
  if q<1131 or q>=1138:
   t=q-(1094 if q<1131 else 1138)
   sc=pop((t+2)/6)
   a=blank(301,138);d=draw(a);d.rounded_rectangle((0,0,300,137),66,'#fff2da')
   paste(a,like(),72,69,.67)
   txt(d,209,71,str(n),91,'#2e4779')
   paste(im,a,825,515,sc,0,10)

@cache(1)
def lovers():
 # A backlit paper shadow theatre, with two profiles cut from the same stock.
 a=blank(1080,1920);d=draw(a)
 c='#261124'
 d.polygon([(0,1410),(72,1315),(212,1250),(220,1020),(373,1033),(374,1223),(444,1283),(566,1539),(510,1700),(0,1730)],c)
 dot(d,264,852,176,c,240)
 d.polygon([(374,728),(433,795),(444,869),(493,926),(452,939),(461,965),(441,984),(462,996),(448,1083),(421,1135),(283,1110),(202,990)],c)
 for x,y,r in [(102,824,54),(126,746,71),(156,687,76),(227,649,79),(301,649,70),(359,670,73),(401,722,61),(442,695,33)]:dot(d,x,y,r,c)
 d.polygon([(200,777),(257,726),(327,725),(413,768),(481,741),(447,731),(488,698),(407,707),(483,634),(353,678),(405,599),(275,651)],c)
 d.polygon([(222,836),(282,949),(373,1012),(446,1003),(474,1038),(456,1037),(464,1096),(446,1085),(416,1146),(344,1170),(268,1125),(263,1145),(193,1065),(176,1076)],c)
 d.arc((387,847,432,880),5,170,'#f3a375',6)
 d.polygon([(1080,1328),(877,1236),(861,1057),(735,1042),(728,1225),(620,1321),(488,1633),(1080,1700)],c)
 dot(d,774,823,185,c,231)
 d.polygon([(649,764),(601,793),(590,857),(544,914),(582,924),(571,948),(588,958),(567,968),(584,1029),(623,1076),(753,1056),(816,987)],c)
 dot(d,888,604,136,c,127)
 d.arc((763,463,1058,717),230,353,c,17)
 d.arc((571,593,973,1031),172,289,c,23)
 d.polygon([(900,780),(975,1014),(1037,1159),(925,1084),(967,1162),(811,1135)],c)
 d.arc((614,842,672,878),5,178,'#ffa67e',6);d.line((622,870,605,852),'#ffa67e',4)
 d.ellipse((818,934,849,1000),outline=gold,width=5)
 for x,y in [(98,1554),(926,1480),(801,1610)]:
  d.rounded_rectangle((x-42,y,x+42,1810),10,'#b34c43')
  dot(d,x,y,42,'#ffb664',9)
  d.line((x,y,x,y-46),ink,7)
  d.polygon([(x-15,y-35),(x+9,y-126),(x+21,y-38)],gold)
  dot(d,x+2,y-46,19,cream,33)
 return paper(a,5)
@cache(1)
def heart():
 a=blank(235,225);d=draw(a)
 p=[(117+6.6*16*sin(t)**3,100-6.65*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))) for t in np.arange(0,6.3,.04)]
 d.polygon(p,'#ff706c');d.polygon(p[:80]+[(117,66)],'#dc4654')
 d.arc((26,34,105,110),186,258,'#ffce98',7)
 return paper(a,9)
@cache(1)
def pepper():
 a=blank(310,434);d=draw(a)
 d.rounded_rectangle((32,68,278,417),66,'#f6d2a0')
 d.rounded_rectangle((48,114,264,400),48,'#553132')
 rng=random.Random(310)
 for i in range(140):
  x=rng.randint(66,246);y=rng.randint(147,362)
  dot(d,x,y,rng.randint(8,15),rng.choice([ink,'#824b36','#341f2d']))
 d.rounded_rectangle((22,20,288,128),46,'#9f6060');d.rectangle((22,86,288,137),'#d99571')
 for x in range(35,282,19):d.line((x,91,x,132),'#784050',5)
 for i in range(5):dot(d,73+41*i,52,10,ink,7)
 d.rounded_rectangle((22,201,288,317),10,cream)
 label=blank(250,106);txt(draw(label),125,58,'PEPPAR',68,ink,'DIN Condensed Bold');paste(a,label,155,259,1,180)
 return paper(a,8)
def fantasy(q):
 im=scene((33,11,33),(255,139,92),527,914,650).copy()
 t=q-1845
 d=draw(im)
 for i in range(56):
  x=(i*371)%1080;y=(i*307-q*1.5)%1920
  dot(d,x,y,2+i%4,'#ffb47c')
 paste(im,lovers(),540,960,1+.035*ease(t/34))
 if q<1900:
  for i,(x,y,s) in enumerate([(179,520,.49),(846,441,.36),(527,578,.81)]):
   u=ease((t-14-i*2)/10)
   a=heart().resize((235,max(20,int(225-195*u))))
   paste(im,a,x,y-2*t+u*115,s*(1-.52*u),sin(t*.19+i)*10+u*25,6,1-ease((u-.8)*5))
 else:
  j=q-2080
  paste(im,pepper(),527+33*sin(j*.91),674+48*cos(j*.91),1.04,-148-17*sin(j*.91),10)
  for i in range(55):
   z=(j-i*.32)/12
   if z<0 or z>1:continue
   dot(d,530-104+sin(i*65)*(43+z*168),870+550*z*z,5+i%5,ink)
 a=finish(im,q)
 for x,y in [(98,1508),(926,1434),(801,1564)]:light(a,x,y,315,(255,129,45),.57+.05*sin(q*.55+x))
 return a
@cache(1)
def bag():
 im=scene((12,10,23),(81,39,47),529,900,809).copy()
 d=draw(im)
 for i in range(3):
  d.ellipse((-156+i*33,264+i*55,1236-i*33,1744-i*55),outline=['#120f18','#977258','#201720'][i],width=[111,24,53][i])
 for t in np.arange(.03,6.27,.039):
  x=540+663*cos(t);y=1002+683*sin(t)
  d.line((x,y,x+30*cos(t),y+30*sin(t)),'#d0a170',13)
 a=blank(505,709);p=draw(a)
 p.polygon([(30,36),(109,54),(199,17),(225,42),(357,26),(471,7),(458,306),(498,661),(5,681),(33,368)],'#b86144')
 p.polygon([(30,36),(109,54),(199,17),(225,42),(357,26),(471,7),(451,118),(51,113)],'#68342b')
 p.polygon([(34,94),(465,82),(444,163),(54,154)],'#d7905c')
 p.polygon([(48,176),(454,157),(439,566),(63,583)],'#efc688')
 txt(p,250,275,'MANDLAR',98,'#703538','DIN Condensed Bold')
 p.ellipse((95,355,407,550),fill='#6e3228')
 for i in range(9):paste(a,almond(),151+98*(i%3),401+(i//3)*43,.83,33*i)
 for i in range(3):p.line((22,620+i*16,474,610+i*16),'#e6935b',5)
 paste(im,paper(a,11),363,925,.98,13,16)
 b=Image.open('../Regi/balm.png').convert('RGBA')
 mask=Image.new('L',b.size);p=draw(mask);p.rounded_rectangle((23,38,249,497),27,255);p.rounded_rectangle((2,6,271,76),17,255)
 b.putalpha(mask);paste(im,paper(b,8),776,1085,.99,-16,15)
 for i in range(3):paste(im,almond(),423+117*i,1374+38*sin(i*7),1,i*62,10)
 for i in range(50):dot(d,310+461*(sin(i*13)*.5+.5),1343+118*cos(i*83),i%5+1,'#d7a065')
 return im
@cache(1)
def almond():
 a=blank(93,143);d=draw(a);dot(d,46,87,41,'#cd7742',51)
 d.polygon([(7,73),(42,3),(83,68)],'#cd7742')
 for i in range(6):d.arc((16+i*7,13,67+i*3,128),104,265,'#904120',3)
 return a

@cache(1)
def bassist():
 im=blank(1080,1920);d=draw(im)
 # Olive jacket, black curls and long nose from the tram photograph.
 d.polygon([(100,1680),(152,1118),(293,927),(548,890),(678,1005),(864,1655)],'#202033')
 d.polygon([(222,1645),(140,1560),(155,1100),(274,951),(350,931),(407,1680)],'#53503c')
 d.polygon([(496,921),(603,885),(706,1014),(825,1512),(635,1645)],'#696044')
 d.polygon([(185,1208),(75,1386),(85,1510),(201,1575),(390,1382),(329,1279),(258,1300),(279,997),(152,1080)],'#62583c')
 d.polygon([(302,972),(369,915),(370,996),(415,1166),(267,1027),(321,1029)],'#86724e')
 d.polygon([(509,942),(599,880),(651,1008),(589,1012),(640,1039),(558,1178)],'#96865e')
 dot(d,599,992,10,cream);dot(d,296,1019,10,cream)
 d.polygon([(307,974),(486,1372),(436,1398),(267,1000)],'#221a28')
 skin='#da825e';hair='#23192a'
 d.polygon([(376,807),(528,763),(513,944),(419,1023),(382,985)],skin)
 d.polygon([(371,853),(529,742),(512,862),(381,973)],'#a24c44')
 dot(d,429,690,177,skin,218)
 dot(d,263,767,37,skin,52)
 dot(d,420,561,139,hair,111)
 for i in range(12):
  t=2.96+i*.282
  dot(d,410+155*cos(t),671+154*sin(t),54+i%3*9,hair)
 for x,y in [(319,659),(374,619),(440,619),(505,605),(554,627)]:dot(d,x,y,49,hair)
 d.line((338,712,408,724),'#682e30',11);d.line((494,731,548,741),'#682e30',11)
 for x,y in [(376,750),(517,764)]:
  d.arc((x-29,y-13,x+31,y+12),0,175,ink,8)
 d.line((455,742,472,799,442,801),'#993d37',9)
 d.arc((394,797,485,849),20,134,'#722739',7)
 # Bass and grip share a single local transform.
 a=blank(1210,487);p=draw(a)
 dot(p,185,276,175,'#a23833',183)
 dot(p,358,308,148,'#a23833',119)
 dot(p,356,153,151,'#a23833',60)
 p.polygon([(140,103),(335,99),(434,178),(464,355),(233,409)],'#a23833')
 dot(p,308,247,118,'#f3c796',90)
 p.rounded_rectangle((310,181,1065,254),10,'#392332')
 p.polygon([(1014,177),(1129,144),(1190,166),(1203,238),(1012,254)],'#bf8342')
 for x in range(1030,1177,40):dot(p,x,155,14,'#dbc38d')
 for x in range(400,1001,45):p.line((x,181,x,254),'#956851',4)
 p.rectangle((94,160,147,270),ink)
 for y in range(192,253,17):p.line((111,y,1149,y-12),cream,2)
 for x,y in [(255,376),(328,349),(389,321)]:dot(p,x,y,15,gold)
 p.rounded_rectangle((741,199,862,322),31,skin)
 for x in range(742,862,31):p.rounded_rectangle((x,164,x+28,252),13,'#ec9771',outline='#9d4638',width=2)
 d.polygon([(671,1286),(740,1150),(838,1114),(888,1344),(847,1417),(754,1421)],"#59523d")
 paste(im,a,640,1262,.92,25)
 d.rounded_rectangle((149,1379,310,1490),48,skin)
 for i in range(4):d.rounded_rectangle((228,1370+i*25,337+i*6,1396+i*25),12,skin,outline='#9d4638',width=2)
 return paper(im,7)
def gig(q):
 t=q-2452
 im=scene((18,10,32),(173,52,61),315,857,750).copy()
 layer=blank(W,H);d=draw(layer)
 for x,y,c in [(153,157,(255,183,64,43)),(954,90,(89,197,228,65))]:
  u=(540-x)*.98+115*sin(t*.06+x)
  d.polygon([(x-30,y),(x+50,y),(x+u+421,1688),(x+u-405,1688)],c)
  dot(d,x,y,67,cream,34)
 im=Image.alpha_composite(im.convert('RGBA'),layer.filter(ImageFilter.GaussianBlur(17))).convert('RGB')
 paste(im,bassist(),540,960,1.02+.035*t/32,0,9)
 d=draw(im)
 for i in range(11):
  x=139*i-115;y=1780+sin(i*54)*96+18*cos(t*.21+i)
  dot(d,x,y,137,'#160f20',196)
 a=finish(im,q)
 light(a,1037,731,642,(71,143,214),.63);light(a,39,579,547,(245,111,40),.61)
 return a
@cache(1)
def cloud():
 a=blank(420,215);d=draw(a)
 for x,y,r in [(82,118,61),(153,80,66),(238,83,75),(298,108,52),(346,128,44)]:
  dot(d,x,y,r,'#755163')
 for x,y,r in [(82,125,61),(153,87,66),(238,90,75),(298,115,52),(346,135,44),(213,144,63)]:dot(d,x,y,r,'#302236')
 return paper(a,9)

def zoom(im,f,x,y,top=430):
 if f==1:return im
 # Protect captions by easing the reframing into the wall above the actors.
 yy,xx=np.mgrid[0:H:4,0:W:4].astype('f')
 a=np.clip((yy-top)/255,0,1) if top else np.ones_like(yy)
 a=a*a*(3-2*a)*(1/f-1)
 xx=(xx+1.5-x)*a;yy=(yy+1.5-y)*a
 maps=cv.resize(cv.merge((xx,yy)),(W,H))
 maps[:,:,0]+=np.arange(W,dtype='f');maps[:,:,1]+=np.arange(H,dtype='f')[:,None]
 out=cv.remap(im,maps,None,cv.INTER_CUBIC)
 out[:top]=im[:top]
 return out
def buckle(im,q):
 # Pressure at the seam. The fingers and the left edge stay in the same grip.
 t=q-3675
 u=.27*ease((t-2)/6)+.76*ease((t-8)/5)-.08*ease((t-13)/3)+.04*ease((t-16)/5)
 if u<=0:return
 u*=1-ease((t-17)/5)
 y,x=np.mgrid[900:1470,275:530].astype('f')
 fold=422-.17*(y-1160)
 w=np.maximum(0,1-np.abs((x-fold)/np.where(x<fold,fold-313,530-fold)))
 w*=np.clip((x-316+.36*(y-1170))/72,0,1)
 w*=np.clip((y-914)/72,0,1)*np.clip((1464-y)/60,0,1)
 # Avoid distorting the tips of the fingers.
 w*=1-np.clip((365-x)/20,0,1)*np.clip((y-1190)/22,0,1)
 m=cv.remap(im,x+u*w*8,y+u*w*59,cv.INTER_CUBIC)
 g=(x-fold)
 shade=1+u*np.clip((m[:,:,2].astype("f")-74)/45,0,1)*(.12*np.exp(-((g+12)/35)**2)-.31*np.exp(-((g-29)/34)**2)+.32*np.exp(-(g/3)**2))
 m=np.clip(m.astype('f')*shade[:,:,None],0,255).astype('uint8')
 im[900:1470,275:530]=m
def fx(im,q):
 if 639<=q<707:return posters(q)
 if 1845<=q<1881 or 2080<=q<2114:return fantasy(q)
 if 2452<=q<2484:return gig(q)
 if 3099<=q<3135:
  a=cv.cvtColor(np.array(bag()),cv.COLOR_RGB2BGR)
  sc=1+.09*ease((q-3099)/35)
  return typ.title(cv.warpAffine(a,cv.getRotationMatrix2D((520,1040),0,sc),(W,H)),q)
 if 297<=q<314 or 769<=q<803 or 858<=q<889 or 1094<=q<1152:
  a=Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB));social(a,q);return cv.cvtColor(np.asarray(a),cv.COLOR_RGB2BGR)
 if 414<=q<430:
  for i in range(10):
   u=(q-414-i%4)/(8+i%6)
   if 0<u<1:
    x=int(548+sin(i*41)*u*112);y=int(1151-(99+11*i)*u+u*u*32)
    cv.circle(im,(x,y),int(3+7*sin(pi*u)),(122,216,253),2,cv.LINE_AA)
 if 1383<=q<1468:
  u=1-ease((q-1387)/29)+ease((q-1435)/19)
  light(im,584,1220,353,(98,162,243),.135*u)
 if 1651<=q<1696:im=zoom(im,1+.093*ease((q-1651)/7),478,909)
 if 2143<=q<2157:
  t=(q-2143)/14
  im=zoom(im,1+.071*ease(t),675,1100)
  yy,xx=np.mgrid[781:1070,0:760].astype('f')
  m=np.clip((im[781:1070,:760,2].astype('f')-35)/49,0,1)
  mask=np.exp(-((xx+yy*.31-162-1000*t)/73)**2)*m
  im[781:1070,:760]=cv.add(im[781:1070,:760],(mask[:,:,None]*[47,59,64]).astype('uint8'))
 if 2208<=q<2216 or 2378<=q<2407:
  t=q-(2208 if q<2220 else (2378 if q<2386 else 2386))
  dx=round((2 if q<2220 else 6)*sin(t*2.15)*exp(-t*.35))
  if dx:im[418:]=cv.warpAffine(im[418:],np.float32([[1,0,dx],[0,1,0]]),(W,H-418),borderMode=cv.BORDER_REFLECT)
  if q>=2378:
   for i in range(15):
    u=(t-i%5)/16
    if 0<u<1:
     x=int(938+sin(i*39)*93*u);y=int(1241+sin(i*17)*48+409*u*u)
     cv.circle(im,(x,y),int(1+3*(1-u)),(135,184,199),-1,cv.LINE_AA)
 if 2650<=q<2807:
  u=ease((q-2651)/42)*(1-ease((q-2744)/60))
  roi=im[425:];roi[:]=cv.transform(roi,np.float32([[1+.079*u,0,0],[0,1,0],[0,0,1-.115*u]]))
 if 2833<=q<2886:
  t=q-2833;alpha=pop(t/9)*(1-ease((t-41)/10))
  a=Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB))
  paste(a,cloud(),429+26*sin(t*.09),555+12*sin(.19*t),.94*alpha,3*sin(t*.1),8)
  if 9<t<43:
   d=draw(a)
   for i in range(6):
    v=((t+13*i)%15)/15;x=305+44*i-v*22;y=615+124*v
    d.line((x,y,x-5,y+14),'#92b5c8',4)
  im=cv.cvtColor(np.asarray(a),cv.COLOR_RGB2BGR)
 if 3297<=q<3316:
  t=q-3297
  light(im,160,872,393,(255,175,48),.43*sin(pi*t/19))
  star(im,159,860,78*max(0,sin(pi*t/13)))
  star(im,641,663,36*max(0,sin(pi*(t-5)/12)))
 if 3417<=q<3440:im=zoom(im,1.22+.17*ease((q-3417)/22),570,1190,0)
 if 3592<=q<3627:im=zoom(im,1.12+.09*ease((q-3592)/34),577,680)
 if 3675<=q<3698:
  buckle(im,q);im=zoom(im,1.33+.06*ease((q-3675)/22),465,1206,0)
 if 3792<=q<3813:
  t=q-3792
  for x,y in [(350,955),(432,958)]:
   u=sin(t*.66)*exp(-t*.105)
   cv.ellipse(im,(x,y-2), (17,round(3+abs(u)*4)),u*16,180,360,(140,202,233),3,cv.LINE_AA)
  im=zoom(im,1+.048*ease(t/20),555,933)
 if 4146<=q<4162:
  t=q-4146
  star(im,271,347,60*max(0,sin(pi*t/11)))
  star(im,891,350,48*max(0,sin(pi*(t-4)/11)))
 if 4415<=q<4485:
  u=ease((q-4444)/20)*(1-ease((q-4478)/7))
  light(im,528,1305,796,(246,133,47),.071*u)
 if 4918<=q<4948:
  for x,y,f in [(366,1204,4918),(769,1204,4921)]:
   light(im,x,y,183,(255,162,40),.15*max(0,sin(pi*(q-f)/23)))
 return im

