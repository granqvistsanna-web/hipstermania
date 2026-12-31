"""Regi i originalets bildrutor j. Använd tempo-klockan vid oavbruten rörelse över ljudklipp."""
from typotempo import dest
import numpy as np
from math import sin,cos,pi
def ease(t,a,b):
 t=max(0.,min(1.,(t-a)/(b-a)))
 return t*t*(3-2*t)
def gate(t,a,b,c,d):
 return ease(t,a,b)*(1-ease(t,c,d))
def key(t,*pairs):
 for i in range(2,len(pairs),2):
  if t<=pairs[i]:
   return pairs[i-1]+(pairs[i+1]-pairs[i-1])*ease(t,pairs[i-2],pairs[i])
 return pairs[-1]
def breath(k,j):
 # Kroppsleden ligger vid fötterna. Små skiftningar följer ett andetag, sedan stillhet.
 if k in ('Emma-vila','Ingrid-vila','Emma-tal','Emma-lyssna','Ingrid-tal','Ingrid-lyssna','T34','T39','T08','T38','T20'):
  q=dest(j)
  if k=='T38':return (.31*sin(.047*q),.65*sin(.056*q))
  if k=='T39' and j<4845:return (0,0)
  em=k.startswith('Emma') or k in ('T34','T39','T20')
  off=0 if em else 2.26
  dx=.72*sin(.047*q+off)+.45*sin(.116*q+3*off);dy=.95*cos(q*.073+off)+.32*sin(q*.158+off)
  if k=='T39':dx*=.55;dy*=.55
  if em and 1539<=j<1627:dx+=2.9*gate(j,1540,1565,1590,1627)
  return dx,dy
 return 0.,0.
def emma_take(j):
 # Ett sammanhängande svar genom motbilderna. Tysta poser använder hela vilotagningen.
 for a,b,keyname,first in [(646,742,'tal',0),(1169,1296,'tal',0),(1539,1627,'tal',6),(1815,1874,'tal',34),(2067,2183,'tal',0),(2734,2828,'tal',0),(2895,3031,'tal',0),(3538,3635,'tal',0)]:
  if a<=j<b:return 'Emma-'+keyname,min(95,first+dest(j)-dest(a))
 return 'Emma-vila',0
def ingrid_take(j):
 for a,b,name,first in [(589,646,'lyssna',28),(737,805,'tal',0),(867,925,'lyssna',0),(928,1017,'tal',4),(1059,1110,'tal',24),(1127,1174,'tal',1),(1296,1325,'tal',0),(1874,1938,'tal',0),(1938,2027,'tal',5),(2027,2065,'lyssna',24),(2183,2260,'lyssna',16),(2260,2353,'tal',4),(3538,3635,'tal',0)]:
  if a<=j<b:return 'Ingrid-'+name,min(95,first+dest(j)-dest(a))
 return 'Ingrid-vila',0
def emma(j,look,down,blink,smile):
 # Bågar och huvud vilar på samma led. Blickmålet flyttar sig först.
 brow=0.;squint=0.;tilt=0.
 if 70<=j<146:
  look=key(j,70,-.92,83,-1,88,.93,94,.96,121,.53,127,.1,142,.76);down=key(j,70,-.4,87,-.4,94,1.3,121,1.6,134,2.1,143,-.24)
 if 193<=j<241:
  look=key(j,193,.87,200,.87,206,.08,222,.05,227,.84);down=key(j,193,-.35,200,-.35,205,1.9,221,1.9,228,-.55);brow=gate(j,193,201,211,228)
 if 292<=j<345:
  look=key(j,292,.04,300,.04,305,.96);down=key(j,292,2,300,1.9,305,-.5)
  brow=gate(j,308,316,331,343)
 if 480<=j<520:
  look=key(j,480,.96,493,.88,499,.62,505,.75,510,.97);down=key(j,480,-.32,491,-.32,497,1.62,503,1.45,509,-.5)
  blink=gate(j,502,504,506,509)
 if 520<=j<589:
  brow=gate(j,522,535,558,576);smile+=2*(1-ease(j,520,533))
 if 646<=j<805:
  look=key(j,646,.86,690,.86,696,.49,724,.52,730,.96)
  down=key(j,646,-.32,690,-.32,698,.34,722,.4,730,-.52)
  brow=gate(j,715,729,751,773);squint=.75*gate(j,752,767,791,805)
 if 825<=j<928:
  brow=gate(j,835,851,867,887);squint=gate(j,850,860,878,902)
 if 1017<=j<1059:brow=gate(j,1017,1023,1044,1059)
 if 1174<=j<1296:
  look=key(j,1174,.9,1183,.9,1188,.3,1204,.32,1210,.97,1254,.96,1260,.55,1270,.94)
  down=key(j,1174,-.23,1181,-.28,1188,1,1204,.9,1211,-.46,1254,-.46,1260,.12,1270,-.52)
  squint=.83*gate(j,1180,1189,1202,1215);brow=gate(j,1261,1271,1283,1297)
 if 1325<=j<1386:
  look=.96;down=key(j,1327,-.2,1351,-.3,1358,.26,1373,-.67);brow=.83*gate(j,1342,1355,1378,1388)
 if 1436<=j<1627:
  v=gate(j,1444,1450,1469,1474)+gate(j,1502,1514,1551,1557)+gate(j,1570,1575,1587,1594)+ease(j,1611,1616)
  look=.93-.35*v;down=-.46+2.38*v
  brow=gate(j,1555,1565,1575,1585);squint=.62*gate(j,1582,1591,1604,1622)
 if 1658<=j<1741:
  look=key(j,1658,.32,1664,.32,1670,.94);down=key(j,1658,1.7,1663,1.7,1670,-.42)
 if 1815<=j<1874:
  squint=gate(j,1823,1838,1851,1874);brow=gate(j,1816,1821,1842,1851)
 if 1987<=j<2027:brow=gate(j,1987,1998,2011,2027)
 if 2067<=j<2183:
  # Samma lyssnare hela vägen ut ur frågan. Ett kort ögonkast i luckan före motbilden.
  q=dest(j)-dest(2067)
  brow=.64*gate(q,10,19,45,52)+1.03*gate(q,56,66,79,91)
  look=key(q,0,.95,39,.91,47,.70,55,.94,81,.94,86,1.,92,.93)
  down=key(q,0,-.33,46,-.32,54,-.54,81,-.44,86,.88,92,.88,97,-.21)
  if q>=56:blink=gate(q,80,82,83,86)
  squint=.42*gate(q,67,72,78,83)
  smile=key(q,0,3.8,29,1.05,43,1.13,55,.8,72,2.4,81,3.45,88,2.2,97,1.4)
 if 2260<=j<2324:look=key(j,2260,.7,2307,.83,2313,1);down=key(j,2260,-.26,2305,-.4,2314,1.2)
 if 2373<=j<2417:
  look=key(j,2373,.95,2386,.95,2391,.57,2404,.57,2410,1);down=key(j,2373,1.25,2387,1.32,2392,-.55,2405,-.55,2410,1.12)
  brow=gate(j,2374,2385,2402,2419)
 if 2734<=j<3196:
  v=gate(j,2740,2747,2776,2782)+gate(j,2843,2851,2896,2903)+gate(j,2950,2956,2965,2973)+gate(j,3088,3094,3135,3145)
  look=.75+.25*v;down=-.38+1.23*v
  brow=gate(j,2899,2906,2952,3009)+.7*gate(j,3030,3040,3062,3081)
 if 3196<=j<3260:
  look=key(j,3196,.94,3216,.93,3221,-1,3259,-.85);down=key(j,3196,-.38,3217,0,3221,-.53);brow=gate(j,3222,3230,3255,3261)
 if 3407<=j<3538:
  look=key(j,3407,-.47,3430,-.55,3448,.37,3461,.98,3505,.89,3527,-.58);down=key(j,3407,1.9,3432,2,3452,1.2,3465,.55,3508,.46,3530,2)
  brow=gate(j,3458,3472,3501,3512)
 if 3538<=j<3635:
  look=key(j,3538,.83,3565,.8,3572,-.93,3614,-.9,3626,.63);down=key(j,3538,-.4,3565,-.4,3574,.85,3604,.82,3613,1.81,3633,1.3)
 if 3784<=j<4117:
  look=key(j,3784,1,3808,.98,3875,-.81,3893,-.82,3901,.89,3979,.98,4027,.96,4054,1,4099,.98,4106,.4)
  down=key(j,3784,1.1,3805,.77,3875,-.24,3896,-.21,3902,-.45,3981,.2,3999,.04,4027,-.32,4054,-.38,4098,-.24,4107,1.92)
  squint=.7*gate(j,3983,3990,4016,4026)
 if 4077<=j<4117:
  m=gate(j,4080,4087,4091,4099);brow=.96*m
  squint=.83*ease(j,4090,4097)
  look=key(j,4077,.98,4093,.95,4099,1.)
  blink=gate(j,4094,4096,4097,4099)
  down=key(j,4077,-.31,4095,-.35,4102,.9)
 if 4117<=j<4191:
  n=dest(j)-dest(4117)
  squint=.86*(1-ease(n,50,53))
  look=key(n,0,.98,15,.9,34,.68,51,.93,55,-1.)
  down=key(n,0,.84,7,1.8,31,1.79,42,.48,51,.04,56,-.56)
  brow=1.18*ease(n,51,54)
  blink=gate(n,51,52,53,55)
 if 4332<=j<4406:
  v=gate(j,4341,4345,4360,4366)
  look=-.84+1.6*v;down=-.43+.4*v;brow=gate(j,4333,4341,4354,4363)
 if 4607<=j<4648:
  look=key(j,4607,-.1,4619,-.1,4624,-.95);down=key(j,4607,2.1,4619,2,4624,-.46);brow=gate(j,4617,4627,4636,4648)
 if 4775<=j<4845:
  look=key(j,4775,-.92,4804,-.92,4809,.99,4818,.94,4825,.75,4841,.91)
  down=key(j,4775,-.36,4817,-.46,4823,1.62,4836,1.26,4842,-.48)
  brow=gate(j,4805,4809,4819,4828)
  blink=gate(j,4805,4807,4807.5,4810)
 if 4882<=j<5141:
  v=gate(j,4968,4972,4988,4994);look=-.84+1.78*v;down=-.52+.65*v
  brow=gate(j,4888,4894,4916,4928)+gate(j,4999,5007,5020,5038)+.8*gate(j,5073,5083,5115,5141)
  squint=.6*gate(j,5094,5103,5125,5137)
 if 5180<=j<5324:
  look=key(j,5180,.04,5228,.1,5233,.95,5278,.88,5285,-.62,5309,-.71,5315,.22)
  down=key(j,5180,.47,5228,.31,5233,-.51,5279,-.5,5288,.32)
  brow=.91*gate(j,5281,5287,5304,5319)
 if j>=5324:
  look=key(j,5324,.2,5366,.12,5375,.94,5435,.89,5466,.92);down=key(j,5324,1.34,5367,1.3,5374,-.15)
  smile=max(smile,3.8*ease(j,5365,5376))
 return float(look),float(down),float(blink),float(smile),brow,squint
