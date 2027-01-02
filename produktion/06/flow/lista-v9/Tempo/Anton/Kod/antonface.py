"""Antons ritade ansikte. Alla mått i det obeskurna huvudets papperskoordinater."""
from timing import *
from functools import lru_cache
import math
def ease(t):
 t=np.clip(t,0.,1.);return t*t*(3-2*t)
def span(n,l,r):return ease((n-l)/(r-l))
def beat(n,a,b,c,d):return span(n,a,b)*(1-span(n,c,d))
def part(n):
 return 0 if n<1460 else 1 if n<1900 else 2 if n<2400 else 3
# Små bilder med en tydlig stängning vid varje b/p/m. Munnen börjar forma
# vokalen en ruta före ton. Avsluta på konsonanten i varje tjejband.
syllables=(
 [(1345,'-'),(1349,'e'),(1351,'a'),(1353,'v'),(1355,'i'),(1361,'f'),(1362,'-'),(1365,'o'),(1367,'e'),(1369,'-'),(1370,'s'),(1375,'e'),(1377,'i'),(1380,'-'),(1383,'a'),(1386,'e'),(1388,'s'),(1390,'-')],
 [(1545,'-'),(1549,'e'),(1550,'a'),(1553,'b'),(1555,'-'),(1560,'e'),(1561,'-'),(1563,'b'),(1564,'a'),(1566,'e'),(1568,'-'),(1570,'e'),(1573,'s'),(1575,'e'),(1577,'a'),(1579,'r'),(1581,'i'),(1584,'-'),(1591,'e'),(1593,'f'),(1594,'s'),(1596,'e'),(1598,'i'),(1599,'-'),(1601,'a'),(1604,'b'),(1605,'s'),(1607,'-')],
 [(2054,'-'),(2057,'e'),(2058,'a'),(2062,'b'),(2064,'s'),(2067,'o'),(2069,'i'),(2071,'e'),(2072,'-'),(2074,'r'),(2076,'-'),(2077,'e'),(2079,'o'),(2081,'-'),(2083,'o'),(2086,'r'),(2089,'s'),(2091,'a'),(2093,'e'),(2094,'b'),(2096,'-'),(2097,'e'),(2099,'i'),(2100,'-'),(2103,'s'),(2105,'i'),(2109,'e'),(2112,'-'),(2114,'a'),(2116,'s'),(2118,'i'),(2120,'s'),(2126,'f'),(2129,'-')],
 [(2765,'-'),(2769,'e'),(2772,'a'),(2775,'e'),(2776,'a'),(2779,'v'),(2780,'i'),(2783,'s'),(2785,'-'),(2786,'e'),(2789,'a'),(2791,'e'),(2792,'v'),(2795,'r'),(2798,'a'),(2800,'b'),(2802,'o'),(2805,'r'),(2807,'e'),(2809,'f'),(2810,'-')]
)
def expression(n):
 j=part(n)
 m=next(v for k,v in reversed(syllables[j]) if n>=k)
 blink=(max(beat(n,t-2,t,t+1,t+3.4) for t in (1363,1558,2074,2101,2783)))
 # Följ Emma ett ögonblick, tappa blicken när resonemanget blir självklart.
 if j==0:
  look=-.66+.23*span(n,1362,1365)-.28*span(n,1382,1385)
  brow=beat(n,1348,1354,1360,1369)*.58
  smile=.16+.55*span(n,1385,1393)
 elif j==1:
  look=-.35-.41*span(n,1557,1561)+.26*span(n,1586,1589)-.20*span(n,1605,1608)
  brow=.6*beat(n,1546,1550,1554,1565)+.78*beat(n,1587,1593,1604,1615)
  smile=.17+.66*span(n,1601,1611)
 elif j==2:
  look=-.68+.54*span(n,2073,2076)-.53*span(n,2100,2104)
  brow=.3+.65*beat(n,2065,2075,2082,2098)-.25*span(n,2105,2117)
  smile=.19+.36*span(n,2095,2110)
 else:
  # På sista stavelsen går blicken tillbaka till Emma på två rutor.
  # Den landar på ruta 2812 och ligger helt kvar i fem rutor.
  look=-.57+.66*span(n,2782,2785)-.86*span(n,2809.6,2812)
  brow=.12+.58*beat(min(n,2811),2785,2794,2806,2816)
  smile=.16+.84*span(n,2794,2809)
 return m,float(look),float(blink),float(brow),float(smile)
def curve(*p):
 d=np.array(p,dtype='f')
 t=np.linspace(0,1,16)[:,None]
 while len(d)>1:
  d=np.asarray([a*(1-t)+b*t for a,b in zip(d,d[1:])])
 return d[0]
def color(s):return tuple(bytes.fromhex(s)[::-1])+(255,)
def paint(out,xy,ink,line=0,rounds=False,K=3):
 pts=np.rint(np.asarray(xy)*K).astype('i')
 if not line:cv.fillPoly(out,[pts],color(ink),lineType=cv.LINE_AA)
 else:
  cv.polylines(out,[pts],False,color(ink),max(1,round(line*K)),cv.LINE_AA)
  if rounds:
   for pt in pts[::len(pts)-1]:cv.circle(out,pt,round(line*K/2),color(ink),-1,cv.LINE_AA)
def iris(m,x,y,w,h,ang=0,scale=3):
 cv.ellipse(m,(round(x*scale),round(y*scale)),(round(w*scale),round(h*scale)),ang,0,360,255,-1,cv.LINE_AA)
def draw(n,variant="D"):
 m,look,blink,brow,smile=expression(n)
 K=3
 out=np.zeros((K*530,K*352,4),'uint8')
 def paintit(*a,**kw):paint(out,*a,**kw)
 ink='321A20'
 # Två distinkta, lite ojämna pappersbryn och halvt sänkta ögonlock.
 for j,(cx,y,w) in enumerate([(159.,322.,24.5),(242.,320.5,35.)]):
  if variant=='B':
   cx+=(-1 if not j else 8);w*=.90;y-=5
  if variant=='C':
   cx+=(-2 if not j else 3);w*=1.02;y-=4
  if variant=='D':
   cx+=(2 if not j else -3);w*=.94;y+=2
  delta=(-.5 if not j else 1.1)
  b=y-26-brow*(7 if not j else 12)
  t=w*.94
  outer=curve((cx-t,b+delta),(cx-t*.28,b-8),(cx+t*.54,b-9),(cx+t,b+3-delta))
  inner=curve((cx+t,b+3-delta),(cx+t*.5,b+1),(cx-t*.41,b),(cx-t,b+6+delta))
  if variant=='B':
   b+=9 if not j else 6
   outer=curve((cx-t,b-1),(cx+t*.25,b-5),(cx+t,b-5))
   inner=curve((cx+t,b-5),(cx-t*.1,b+3),(cx-t,b+3))
  if variant=='C':
   b+=1 if not j else -8
   outer=curve((cx-t,b+2),(cx-t*.18,b-10),(cx+t*.3,b-13),(cx+t,b+3))
   inner=curve((cx+t,b+3),(cx+t*.16,b-3),(cx-t*.2,b+1),(cx-t,b+7))
  if variant=='D':
   b+=4 if not j else 7
   outer=curve((cx-t,b-6),(cx-.3*t,b-8),(cx+t,b-2))
   inner=curve((cx+t,b-2),(cx+t*.5,b+8),(cx-t,b+4))
  paintit(np.vstack([outer,inner]),'582C22')
  lid=y+blink*6.4-(1.4 if j else .75)*brow
  d=13.1*(1-blink)*(1-.14*smile)+.06
  d*={'A':1,'B':.77,'C':1.06,'D':1.2}[variant]
  tilt={'A':(-.7 if j else .2),'B':(1.7 if j else -1),'C':(-3 if j else 1),'D':(2.2 if j else -2)}[variant]
  left=(cx-w,lid-tilt);right=(cx+w,lid+tilt)
  top=curve(left,(cx,lid-.42),right)
  bottom=curve(right,(cx+w*.47,lid+d*1.35),(cx-w*.55,lid+d*1.28),left)
  if d>1:
   mask=np.zeros(out.shape[:2],'uint8')
   cv.fillPoly(mask,[np.int32(np.vstack([top,bottom])*K)],255,cv.LINE_AA)
   out[mask>120]=color('FFF0D5')
   pupil=np.zeros_like(mask);iris(pupil,cx+look*(12 if j==0 else 17),lid+2.25,4.9,7.8)
   out[(pupil>100)&(mask>120)]=color('271622')
  paintit(top,ink,3.8,True)
 # Raka näsan från första provet. Kindens färg finns i ljussättningen.
 if variant=='A':paintit([(196,331),(176,388),(198,384)],'AA4835',5.0)
 if variant=='B':paintit([(195,323),(162,383),(190,383)],'AA4835',4.6)
 if variant=='C':paintit(np.vstack([curve((194,328),(187,341),(169,344),(166,373)),curve((166,373),(164,392),(167,395),(180,389)),curve((180,389),(186,386),(191,386),(195,388))]),'A64430',5.1,True)
 if variant=='D':paintit(np.vstack([curve((195,336),(190,352),(187,360)),curve((187,360),(168,359),(162,367),(169,374)),curve((169,374),(176,381),(189,379),(197,376))]),'AC4A38',5.1,True)
 # En mjuk, kort mustasch med två separata spetsar.
 l=curve((191,400),(172,397),(156,405),(148,421))
 l2=curve((148,421),(171,417),(186,420),(193,409))
 r=curve((192,400),(212,396),(239,399),(247,418))
 r2=curve((247,418),(220,412),(201,419),(190,409))
 if variant=='B':
  l=curve((192,400),(172,398),(157,405),(151,413))
  l2=curve((151,413),(169,409),(184,412),(193,405))
  r=curve((195,400),(209,396),(228,397),(238,408))
  r2=curve((238,408),(213,404),(209,411),(194,405))
 if variant=='C':
  l=curve((194,399),(168,396),(145,405),(145,428))
  l2=curve((145,428),(160,415),(181,422),(193,409))
  r=curve((191,399),(223,392),(246,405),(251,423))
  r2=curve((251,423),(232,413),(213,422),(190,409))
 if variant=='D':
  for dx,dy in [(166,396),(176,394),(186,395),(201,393),(212,394),(225,398),(241,403),(161,449),(167,460),(178,470),(195,476),(206,470),(222,465),(241,451),(152,416),(232,409)]:
   paintit([(dx,dy),(dx-1,dy+4)],'AD6050',1.85)
 else:
  paintit(np.vstack((l,l2)),'542A21')
  paintit(np.vstack((r,r2)),'4A261E')
 # Munnen får arbeta under mustaschen. En liten asymmetri går igen i alla ljud.
 w,h,teeth,tongue={'-':(24,0,0,0),'f':(20,4,0,0),'s':(22,6,3,0),'v':(17,5,3,0),'o':(11,17,0,1),'r':(9,10,0,0),'a':(24,22,4,1),'b':(20,15,2,1),'i':(27,8,4,0),'e':(24,12,4,1)}[m]
 x=195
 if variant=='B':w*=1.10;smile*=.48
 if variant=='C':smile=min(1.,smile*1.35)
 if variant=='D':w*=.93;smile*=.15
 y={'A':436,'B':433,'C':438,'D':417}[variant]
 w+=smile*3
 left=(x-w,y+1);right=(x+w,y-2-6*smile)
 if h==0:paintit(curve(left,(x+4,y+smile*4),right),'72232A',4.4,True)
 elif m in 'or':
  cv.ellipse(out,(x*K,(y+2)*K),(round(w*K),round(h*K*.67)),1,0,360,color('531826'),-1,cv.LINE_AA)
  if m=='o':paintit(curve((x-6,y+9),(x,y+6),(x+6,y+9)),'BD5145',3)
 else:
  upper=curve(left,(x-w*.68,y-4),(x+w*.43,y-2-2*smile),right)
  lower=curve(right,(x+w*.66,y+h*1.2),(x-w*.58,y+h*1.15),left)
  shape=np.vstack([upper,lower])
  paintit(shape,'491427')
  if teeth:
   top=upper[2:-2].copy();top[:,1]+=1.3
   low=top[::-1]+[0,teeth*.87]
   paintit(np.vstack((top,low)),'FDE0CA')
  if tongue:
   u=lower[4:-4]-[0,1.3]
   paintit(np.vstack([u,curve(u[-1],(x-1,y+h*.37),u[0])]),'C45851')
 return out
