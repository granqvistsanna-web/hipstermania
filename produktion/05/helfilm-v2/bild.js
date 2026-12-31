function body(p,e,open){
 S(p.x,p.y,p.roll,e?1.19:1.32,e?1.19:1.32)
 c.transform(1,(p.shoulder||0)*.006,-(p.shift||0)/215,1,0,0)
 const cloth=e?'#501d2a':'#364b67',shade=e?'#361322':'#223249'
 for(const d of [1,-1]){
  if(p.free?.includes(d))continue
  S(0,0,0,d,1)
  const shape='M44 14C78 8 88 71 96 138L99 229H52L46 90Z'
  path(shape,cloth)
  S();c.clip(P(shape));path('M42 15Q77 71 77 163L46 118Z',shade)
  if(d===1&&!e){
   c.globalAlpha=open
   rect(93-15*open,0,40,198,grad(93-15*open,65,101,65,'#efaa5800','#ffaf6277','#ffd088ee'))
  }
  R()
  line('M46 14Q80 8 93 118',d<0?'#ffc68b6e':e?'#952f3a55':'#a2bdd24d',1.25)
  R()
 }
 torso(c,e,p,mat)
 if(e){
  path('M-34 7Q0 68 35 6L23 2H-21Z','#391522')
  for(let i=-6;i<=6;i++){
   const h=Math.abs(i/6)
   line('M'+(3.2*i)+' '+(21-h*h*14)+'l'+(i*1.6)+' '+(12-4*h),'#652131',3.65)
  }
  line('M-47 15Q-22 5 -51 109L-66 207','#1c1722',8.4)
  path('M25 148L51 58L43 136Z','#37132273')
 }else{
  for(const d of [-1,1]){
   S(0,0,0,d,1)
   path('M24 -5L50 42L34 44L25 65L21 23Z','#21304a')
   path('M16 -5L30 5L49 39L23 48Z','#445778')
   line('M15 -6L31 5L49 39L24 48L29 55L24 60L29 183','#918587',2.45,'butt')
   line('M30 7L48 39L24 48','#ddbf944a',.9)
   path('M68 57L60 118L72 130Z','#21304799')
   R()
  }
 }
 const nx=p.hx/1.26+p.yaw*6
 const neck='M-14 17L'+(nx-17)+' -33L'+(nx+17)+' -28L15 17Q1 33 -14 17Z'
 path(neck,'#d47060')
 S();c.clip(P(neck));path('M-39 -33H35L32 -2Q-4 23 -39 -1Z','#8a33369c');R()
 R()
 S(p.x+p.hx,p.y-4+p.nod,p.angle,e?1.28:1.42,e?1.34:1.42)
 if(e){
  const [x,y,a]=heads.emma(c,p)
  p.lipXY=coord(x,y);articulate(p,x,y,.8,a)
 }else{
  heads.ingrid(c,p)
  p.lipXY=coord(p.yaw*21,-12.6+p.jaw*.21);articulate(p,p.yaw*21,-12.6+p.jaw*.21,.79,2*p.yaw)
 }
 R()
}
function phoneArm(f,p){
 if(f<117){arm(p,-1,415,554);return}
 S()
 const k=p.lift,arc=Math.sin(Math.PI*k)
 const x=422+12*k-5*arc+1.9*Math.sin((f-116)*2.8)*(1-k),y=508-177*k-4*arc+2.7*ease(139,143,f)
 mobile(p,x,y,-14+22*k+5*arc,.85);R()
}
function wide(f){
 const open=ease(2,16,f)-ease(63,77,f)
 const edge=612+146*open
 plate(street);plate(glass);rain(f+2472-(F>=edit.splice?edit.skip:0));sideRail()
 if(open>0)johan(f,edge)
 door(edge,open,f);fingers(f,edge)
 const em=direction(pose(f,true),true),ing=direction(pose(f,false),false);ing.free=[-1]
 body(em,true,open);body(ing,false,open)
 phoneArm(f,ing)
 plate(iron);wetRail(F);can()
}
function messages(reply){
 c.font='19.7px Arial';c.textAlign='left'
 function bubble(x,y,w,h,green,lines){
  const color=green?'#388042':'#d6c6ba'
  round(x,y,w,h,17,color)
  S(green?x+w:x,y+h,0,green?1:-1,1)
  path('M-17 -6Q-10 -1 5 -1Q0 -7 0 -21Z',color);R()
  c.fillStyle=green?'#fff9e9':'#201c25'
  lines.forEach((v,i)=>c.fillText(v,x+12,y+27+23*i))
 }
 bubble(43,96,148,65,true,['kommer du till','maja sen?'])
 if(!reply){c.font="15px Arial";c.fillStyle="#8e7c74";c.fillText("00.18",86,84);return}
 bubble(18,177,106,42,false,['är i köket'])
 bubble(18,227,170,67,false,['bad johan fråga','dig om en cigg'])
}
function phone(reply=true,thumb=0,off=0){
 S(308,34,-2)
 path('M-103 467L-87 305Q-80 250 -53 219L-9 174Q9 173 12 243L221 324Q225 410 108 460Z','#cf6b59')
 for(const y of [277,333]){O(207,y,20,25,'#d57662');O(212,y-2,14,18,'#e5846a')}
 round(-2,-2,214,419,36,grad(15,0,198,406,'#daa67b','#75635f','#443742'))
 round(0,0,210,415,34,'#1d1922')
 for(const j of [74,121,161])round(-4,j,4,22,1,'#716261')
 round(84,32,42,6,3,'#55464c');O(105,18,4,4,'#423640')
 rect(12,58,186,291,grad(30,57,160,343,'#fff2dc','#fff6e3','#fff1d9'))
 messages(reply);if(off)rect(12,58,186,291,"rgba(21,24,36,"+off+")")
 O(105,382,20,20,'#5e4d50');O(105,382,17,17,'#1b1820')
 if(reply)path('M-86 347Q-85 266 -59 236L-13 182Q-7 174 -3 187Q9 224 -26 254L-7 397L-91 391Z','#e78369')
 if(reply)line('M-57 235L-13 182','#ffb381',2.8)
 if(!reply){
   const x=-5+128*thumb,y=244-49*thumb+2.6*Math.sin(F*.16)
   const m=-35+86*thumb,n=254-34*thumb
   const d='M-81 387Q-96 289 '+(m-16)+' '+(n-14)+'L'+(x-12)+' '+(y-14)+'C'+(x+10)+' '+(y-33)+' '+(x+36)+' '+(y+2)+' '+(x+5)+' '+(y+18)+'L'+(m+22)+' '+(n+27)+'Q'+(4+27*thumb)+' 349 19 416Z'
   S(4,6);path(d,'#230f2147');R();path(d,'#e47e66')
   line('M'+(m-13)+' '+(n-12)+'L'+(x-10)+' '+(y-14),'#ffb283',3)
   O(x-2,y-2,14,10,'#f39c80',-23)
   line('M'+(m+26)+' '+(n+21)+'l-8 -12','#c36350',2.1)
 }
 path('M-133 479L-105 383Q-69 368 21 411L46 471Z','#394c69')
 line('M-108 387Q-69 373 18 415','#b5a092',6)
 R()
}
function close(f){
 wetDetail()
 const t=f-144,b=(a,z)=>ease(a,z,t)
 phone()
 // Läsrörelse i två steg, förskjuten från Ingrid till Emma.
 const drop=b(5,9)+b(24,28)+.7*b(36,39)
 const read=b(1,4)+b(17,21)+.7*b(32,35)
 S(-19+34*b(0,15)-4*b(72,92),3*b(0,11)+1.3*Math.sin(t*.058)-3*b(44,63),0)
 path('M-8 -21H227Q238 180 136 394L-25 446Z','#da7562')
 for(const [x,y] of [[149,247],[174,265],[152,280],[123,265]])O(x,y,4,4.4,'#a44238')
 S(194,126)
 O(0,0,75,95,'#f4af8060')
 let blink=b(49,51)-b(52,55),lid=-25+drop*8+23*blink
 O(32+4*Math.sin(drop*5),lid+20*(1-blink),7,18*(1-blink),'#281822')
 line('M-44 '+lid+'l116 18','#211521',10)
 for(let j=0;j<96;j++){
  const a=j*TAU/96
  c.beginPath();c.ellipse(0,0,73,95,0,a,a+.08);c.lineWidth=17;c.strokeStyle=['#7b3714','#633016','#813e18','#52200f','#743115'][Math.floor(2.5+2.42*Math.cos(j*.88))];c.stroke()
 }
 rect(77,4,10,26,'#663018');R()
 path('M-26 -35H219L98 393L-36 414Z',grad(0,0,222,30,'#311823','#441e26'))
 path('M-26 362Q159 351 195 417L221 483H-26Z','#541e2d')
 for(let j=0;j<10;j++)line('M'+(j*20)+' '+(366+.55*j*j)+'l-9 92','#34131e95',6)
 R()
 S(-8*b(0,5)+6*b(44,59),2*Math.sin(t*.063+1)-3*b(54,63))
 path('M650 -38L619 80L632 155L575 285L629 276L683 437L857 403V-45Z','#e6866f')
 line('M629 162L576 284','#ffbf86',3)
 for(const [x,y] of [[647,206],[668,197],[657,224],[678,218]])O(x,y,3.8,4.6,'#ad483b')
 blink=b(64,66)-b(66,69);lid=85+read*8+20*blink
 S(640,lid,-6,1,1-blink+.0001);path('M-21 0H19Q18 32 -1 33Q-20 33 -21 0','#ffdfb6');R()
 O(629+4*Math.sin(read*4),lid+10,7,17*(1-blink),'#211522')
 line('M611 '+lid+'l47 -7','#21151f',11,'butt')
 path('M632 -39Q685 34 713 156L797 356H865V-38Z',grad(640,0,823,270,'#d3914a','#a55f2c'))
 path('M629 -20Q539 76 571 239Q558 94 642 -18M633 -24Q683 105 694 362Q711 178 650 -21Z','#e6a650')
 O(758,199,59,76,'#dc7664')
 for(const j of [0,1]){
  c.beginPath();c.ellipse(745+26*j,281-12*j,13,24,-.26,-1.69,3.95);c.lineWidth=7;c.strokeStyle='#ffcb8c';c.stroke()
 }
 path('M542 474Q603 346 836 313V485Z','#354964')
 line('M553 457Q624 344 835 318M616 472Q690 407 844 387','#9c8b87',8)
 R()
}
function grade(f){

 S()
 rect(0,0,W,H,'#21152b0d')
 glow(406,199,519,'#170f2300','#12173003','#0c132851')
 c.globalCompositeOperation='overlay';c.globalAlpha=f<144?.225:.21;plate(paper)
 c.globalCompositeOperation="source-over";c.globalAlpha=.053;plate(paper)
 R()
}
