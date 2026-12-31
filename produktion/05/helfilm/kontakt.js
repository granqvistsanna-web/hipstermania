// Kropp i balkongmått, ansiktets och handens fästpunkter i samma koordinatsystem.
let view,F,N,T
const coord=(x,y)=>{const a=view.inverse().multiply(c.getTransform()).transformPoint({x,y});return [a.x,a.y]}
function cam(x=408,y=229.5,s=1){
 c.translate(408,229.5);c.scale(s,s);c.translate(-x,-y);view=c.getTransform()
}
const B=(a,b)=>ease(a,b,F),U=(a,b,h,k)=>B(a,b)-B(h,k),K=(...items)=>track(F,...items)
function actor(e,x,y,opt={}){
 const m=mouths[F],mouth=m&&m[0]===(e?'E':'I')?m.slice(1):[0,7,0,0]
 const q=e?1:-1,breath=.68*Math.sin(F*.072+q)+.35*Math.sin(F*.124+q)
 const p={e,x,y,roll:q*2.7,hx:q*7,yaw:q*.79,nod:0,angle:e?-7:1,look:q*.87,down:e?-.44:.65,
  blink:0,brow:0,offsetLid:.28*q,squint:.09,smile:-.6,purse:.4,lip:e?'#70232a':'#882f42',lipTilt:q*1.6,
  inflect:0,mouth,drag:0,tuft:0,ring:0,free:[],...opt}
 p.jaw=p.mouth[0]*.22
 p.nod+=p.jaw*.55+.38*breath;p.y+=breath
 p.inflect+=.1*p.smile
 for(const f of e?[55,143,199,314,610,727,788,897,964,1097,1231,1529,1643,1789,1854,1975,2038,2091,2180,2288,2343,2370,2827,2949,2995]:[38,105,159,257,286,395,500,541,634,750,849,918,1026,1174,1229,1267,1524,1570,1614,1778,1895,2004,2129,2242,2317,2368,2800,2861,2961,3068,3091]){
  const blink=U(f-2,f,f+.6,f+3.6);p.blink=Math.max(p.blink,blink)
 }
 return p
}
function strokeFinger(a,b,d,w=9,col='#e8826c'){
 const l='M'+a.join(' ')+'Q'+b.join(' ')+' '+d.join(' ')
 line(l,'#a04740',w+1.25);line(l,col,w)
}
function cuff(x,y,a,e,w){
 S(x,y,a)
 round(-w/2,-1,w,32,2,e?'#561d2e':'#425878')
 if(e)for(let k=-w/2+3;k<w/2;k+=5.5)rect(k,0,2.4,31,'#3414269c')
 else{line('M-29 1H29M-29 28H29','#a5948a',2.2);O(16,14,4,4,'#bc9d83')}
 R()
}
function arm(p,d,x,y,goal){
 const e=p.e,reach=Math.max(0,(p.y+28-y)/110)
 const s=[p.x+d*(e?60:69)-p.roll*.44,p.y+47-9*reach]
 const wr=[x,y],g=goal||[p.x+d*(e?94:104),p.y+160]
 const el=guidedElbow(s,wr,g)
 const a=Math.atan2(y-el[1],x-el[0])/rad+90
 const w=e?49:59,col=e?'#541e2d':'#3b506f',shadow=e?'#351526':'#1f304a'
 const l='M'+s.join(' ')+'L'+el.join(' ')+'L'+wr.join(' ')
 line(l,shadow,w+3);line(l,col,w)
 S(...el,a+180)
 const len=Math.hypot(el[0]-x,el[1]-y)
 path('M-25 1L-14 -19L11 -13L25 1V'+len+'H-25Z',e?'#571f2e':'#405675')
 line('M-19 4L-20 '+len,shadow+'80',1.8)
 path('M-21 -10L6 3L-23 0Z',shadow+'82')
 R();cuff(x,y,a,e,w+3)
}
function fingerHand(x,y,d,a=0,kind='flat',k=0){
 S(x,y,a,d,1)
 path('M-15 7L-19 -22Q-20 -36 -11 -39L16 -38L17 -16L12 8Z','#de7562')
 for(let j=0;j<4;j++){
  const h=[22,29,25,17][j],u=-13+8.5*j
  if(kind==='quote'){
   const curl=j<2?k:1
   strokeFinger([u,-26],[u+(j?2:-4)+curl*7,-37-h*.9+9*curl],[u+(j?2:-5)+curl*8,-37-h+curl*(h+6)],9)
  }else strokeFinger([u,-24],[u+1,-38],[u+(j-1)*k*6,-37-h],8.7)
 }
 strokeFinger([-14,-10],[-27,-23],[-17,-29+9*k],10)
 R()
}
function ember(x,y,hot=0,opacity=1){
 S(x,y);c.globalAlpha*=opacity
 O(0,0,3.8,4.2,'#fe6a2a');O(.3,-.4,1.9,2.5,'#ffec92')
 glow(0,0,12+22*hot,'#ffb32ecc','#ff500e42','#f3410400')
 R()
}
function smoke(x,y,strength=1,phase=0){
 S(x,y)
 for(let j=0;j<25;j++){
  const u=j/24,v=(j+1)/24
  function at(h){return [h*13+Math.sin(h*9-F*.076+phase)*h*13,-h*(79+5*Math.sin(F*.07+phase))]}
  c.globalAlpha=strength*.3*(1-u)**1.4
  line('M'+at(u).join(' ')+'L'+at(v).join(' '),'#f1dfd0',1.5+u*5,"butt")
 }
 R()
}
function cig(x,y,a,d=1,len=56,lit=1,hot=0,trail=true){
 S(x,y,a,d,1)
 rect(0,-3.15,len,6.3,grad(0,-3,0,3,'#ffecd3','#ead3b5','#b49484'))
 rect(0,-3.15,12,6.3,'#c48551');rect(11,-3,1,6,'#ffe7ba')
 if(lit){rect(len-4,-3.1,5,6.2,'#756059');ember(len,0,hot,lit)}
 const tip=coord(len,0);R()
 if(lit&&trail)smoke(...tip,lit*(.7+hot*.27),d*3)
 return tip
}
// Origo i nypan, med en separat tumme bakom cigaretten och pekfinger framför.
function pinch(x,y,d,release=0,a=0){
 S(x,y,a,d,1)
 path('M-57 18L-29 -6Q-22 -13 -10 -10L-6 10L-20 27L-47 41Z','#df7963')
 strokeFinger([-32,13],[-12,14],[-4,6+release*8],10,'#d4705c')
 for(let j=2;j>=0;j--){
  const v=6+j*8
  strokeFinger([-26-j*4,v-4],[-14-j*4,v-5],[-5-j*7+release*(7+j*3),v+6-5*release],9.1)
 }
 strokeFinger([-32,1],[-12,-17-9*release],[2+7*release,-2-10*release],10)
 R()
}
function hold(p,d,x,y,a,dir,len=51,hot=0,lit=1,el){
 arm(p,d,x-46*dir,y+27,el)
 cig(x-dir*10*Math.cos(a*rad),y-dir*10*Math.sin(a*rad),a,dir,len,lit,hot)
 pinch(x,y,dir)
}
function packet(p,x,y,open,hide=0,tilt=6){
 arm(p,-1,x-40,y+37+47*hide,[p.x-110,p.y+140])
 S(x,y,tilt)
 if(hide>0){c.beginPath();c.rect(-60,-200,150,230-92*hide);c.clip()}
 round(-21,-29,42,60,2,'#ddae80');rect(-19,-26,36,55,'#eed0a6')
 rect(-21,-29,42,7,'#a57555')
 if(open>.01){
  S(0,-26,0,1,open)
  path('M-20 0L-25 -22L-21 -34H21L25 -23L20 0Z','#7e2a2a')
  path('M-25 -22L-21 -34H21L25 -23Z','#be4841')
  line('M-21 -33H21','#f49470',1.6)
  for(const u of [3,13]){
   S(u,0,6);rect(-3.2,-19,6.4,22,'#fff2dc');O(0,-19,3.2,1.4,'#bc8360');R()
  }
  R()
 }
 rect(-21,-29,42,16*(1-open),'#a63836')
 line('M-21 -13L21 -13','#b1885e',1)
 O(0,4,8,7,'#bd935c')
 R()
 S(x,y+47*hide,tilt)
 path('M-49 23Q-42 -9 -27 -5L-9 4L-15 28L-37 47Z','#dc705d')
 for(let j=3;j>=0;j--)strokeFinger([-29,j*9+3],[-16,j*9-6],[9-j*j*1.8,j*9-4],10)
 R()
}
function mobile(p,x,y,a,brightness=1){
 arm(p,-1,x-21,y+47)
 S(x,y,a)
 round(-28,-1,50,59,16,'#c96653')
 round(-24,-47,48,93,7,'#9b8479');round(-24,-46,47,92,7,'#211d26')
 O(-16,-38,3,3,'#696069');O(-16,-38,2,2,'#0d1018');O(-9,-38,1.3,1.3,'#d6b788')
 path('M-31 34Q-37 -5 -21 -9L-17 30L-10 53L-31 53Z','#d97660')
 for(let j=3;j>=0;j--)strokeFinger([-26,5+j*9],[-14,j*9],[8-j*j*1.2,j*9],9)
 R();S();c.globalAlpha=brightness;glow(x,y-76,127,'#c4e7ff52','#bbe6ff15','#d4eaff00');R()
}
