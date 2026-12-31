import math,cv2 as cv,numpy as np,json
poses={}
lips={i:(w,m) for i,w,m in json.load(open('full/lips.json'))}
def draw(img,role,i,x,y,z,ang,side):
 row=poses[i,role];look,down,blink,smile=row[9:13];w,m=lips[i];h,mw,te,to=m if w==role and m else [0,5,0,0]
 a=math.radians(ang);co=math.cos(a)*z;si=math.sin(a)*z
 def pt(u,v):return (round(x+co*u-si*v),round(y+si*u+co*v))
 def line(coords,c,t=2):cv.polylines(img,[np.int32([pt(*q) for q in coords])],False,c,max(1,round(z*t)),cv.LINE_AA)
 def oval(u,v,rx,ry,c,t=-1):cv.ellipse(img,pt(u,v),(max(1,round(rx*z)),max(1,round(ry*z))),ang,0,360,c,-1 if t<0 else max(1,round(z*t)),cv.LINE_AA)
 brown=(35,31,76);ink=(26,16,37);glass=(28,38,95);white=(193,235,255);e=role=='E'
 for j in [-1,1]:
  u=j*(26 if e else 15);v=0;ey=1-blink
  if e:
   oval(u,0,25.7,25.7,glass,4.6);line([(u+j*24,-2),(u+j*31,-2)],glass,5)
   line([(u-13,-15),(u-3,-18),(u+8,-17)],brown,2.4)
   if ey>.15:oval(u+look*7,4+down*2,2.6,4.5*ey,ink)
   line([(u-23,1),(u+23,1)],brown,2)
  else:
   if ey>.15:
    oval(u,2,10,3.8*ey,white);oval(u+look*6,1+down*1.6,2.7,3.3*ey,ink)
   line([(u-11,-1-j),(u+10,-1+j)],ink,2.6)
   line([(u-10,-12-j),(u+8,-13+j*3)],(60,162,232),3.7)
  for du,dv in [(4,14),(0,17),(-4,13),(-6,18)]:oval(u+du,dv,0.9,0.9,(74,104,197))
 if e:
  line([(-3,-1),(3,-1)],glass,4);line([(3*side,13),(8*side,23),(2*side,25)],brown,2.2);mx,my=side*3,40
 else:
  line([(-6*side,7),(-24*side,29),(-13*side,28)],(82,112,203),1.6);mx,my=-4*side,42
 lip=(58,19,165) if e else (101,55,156)
 if h<.75:
  line([(mx-6,my-smile*.3),(mx,my+1),(mx+6,my-smile*.3)],lip,2.7)
 else:
  oval(mx,my,mw+2,h+2,lip);oval(mx,my,mw,h,ink)
  if te>.08:oval(mx,my-h*.55,mw*.67,max(.45,te*h*.44),white)
  if to>.1:oval(mx,my+h*.58,mw*.51,to*h*.5,(104,76,225))
