// Kropp i balkongmått, ansiktets och handens fästpunkter i samma koordinatsystem.
let view,F,N,T
const coord=(x,y)=>{const a=view.inverse().multiply(c.getTransform()).transformPoint({x,y});return [a.x,a.y]}
function cam(x=408,y=229.5,s=1){
 c.translate(408,229.5);c.scale(s,s);c.translate(-x,-y);view=c.getTransform()
}
const B=(a,b)=>ease(a,b,F),U=(a,b,h,k)=>B(a,b)-B(h,k),K=(...items)=>track(F,...items)
function actor(e,x,y,opt={}){
 const m=mouths[F],mouth=m&&m[0]===(e?'E':'I')?m.slice(1):[0,7,0,0]
 const q=e?1:-1,breath=.51*Math.sin(F*.06+q)+.22*Math.sin(F*.091+q)
 const p={e,x,y,roll:q*2.7,hx:q*7,yaw:q*.79,nod:0,angle:e?-7:1,look:q*.87,down:e?-.44:.65,
  blink:0,brow:0,offsetLid:.28*q,squint:.09,smile:-.6,purse:.4,lip:e?'#70232a':'#882f42',lipTilt:q*1.6,
  inflect:0,mouth,drag:0,tuft:0,ring:0,free:[],...opt}
 p.jaw=p.mouth[0]*.22
 p.nod+=p.jaw*.55+.38*breath;p.y+=breath
 p.inflect+=.1*p.smile
 for(const f of e?[55,143,199,314,610,727,788,897,964,1097,1231,1529,1643,1789,1854,1975,2038,2091,2180,2288,2343,2370,2827,2949,2995]:[38,105,159,257,286,395,500,541,634,750,849,918,1026,1174,1229,1267,1524,1570,1614,1778,1895,2004,2129,2242,2317,2368,2800,2861,2961,3068,3091]){
  const blink=U(f-2,f,f+.6,f+3.6);p.blink=Math.max(p.blink,blink)
 }
 return direction(p,e)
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
// Ärmen byggs i tvärsnitt från axel till armbåge och från armbåge till handled.
function arm(p,d,x,y,goal){
 const e=p.e,reach=Math.max(0,Math.min(1,(p.y+48-y)/121))
 const s=[p.x+d*(e?60:69)-p.roll*.56+Math.min(12,Math.max(-12,(x-p.x-65*d)*.115)),p.y+47-12*reach+d*(p.shoulder||0)*.32]
 const wr=[x,y],g=goal||[p.x+d*(e?95:108),p.y+164]
 const el=guidedElbow(s,wr,g)
 const a=Math.atan2(y-el[1],x-el[0])/rad+90
 const w=e?48:57,col=e?'#531d2c':'#394e6b',shadow=e?'#351526':'#1f304a'
 function panel(from,to,r1,r2,bow,base,front){
  const l=Math.max(1,Math.hypot(to[0]-from[0],to[1]-from[1]))
  S(...from,Math.atan2(from[0]-to[0],to[1]-from[1])/rad)
  const stations=[[0,0,r1],[.18,bow*.7,r1+1],[.56,bow,(r1+r2)*.5+1.6],[.86,bow*.4,r2+1],[1,0,r2]]
  const edge=sign=>stations.map(([t,u,r])=>[u+sign*r,t*l].join(' '))
  const left=edge(-1),right=edge(1)
  const outline='M'+left.join('L')+'Q0 '+(l+10)+' '+right.slice().reverse().join('L')+'C'+r1+' '+(-r1*1.25)+' '+(-r1)+' '+(-r1*1.25)+' '+left[0]+'Z'
  line(outline,shadow+'bf',2.4);path(outline,base)
  line('M'+left.slice(0,4).join('L'),e?'#b3554947':'#9eacbc6b',1.45)
  if(front){
   line('M'+(r1-5)+' 3L'+(r2-3)+' '+(l*.9),shadow+'92',1.55)
   path('M'+(r1-1)+' 2L-2 12L'+(r1-3)+' 8Z',shadow+'90')
   if(!e)line('M'+(-r1+4)+' 2L'+(-r2+4)+' '+(l*.82),'#ad988b80',1.6)
  }
  R()
 }
 panel(s,el,w*.52,w*.48,-3*d,col,false)
 panel(el,wr,w*.49,w*.435,3*d,e?'#592130':'#405675',true)

 cuff(x,y,a,e,w+2)
}
// En sammanhållen handflata med separat tumme. Bara citatet behöver två fingrar.
function fingerHand(x,y,d,a=0,kind='flat',k=0){
 S(x,y,a,d,1)
 path('M-13 6L-18 -16C-22 -35 2 -44 14 -33Q23 -23 12 6Z','#e68068')
 if(kind==='quote'){
  for(const [u,h,tilt] of [[-9,24,-.17],[4,28,.15]]){
   const b=u+h*tilt,v=-26-h+10*k
   const shape='M'+u+' -23Q'+(u+2*tilt)+' -34 '+b+' '+v+'q'+(1+7*k)+' '+(-7+3*k)+' '+(2+7*k)+' '+(-13+19*k)
   line(shape,'#a94e4266',11.8);line(shape,'#ed8a70',10)
  }
  path('M2 -17Q21 -34 17 -16L13 -11Z','#ce6659')
 }else{
  path('M-18 -18Q-21 -48 -10 -54Q0 -61 11 -52Q19 -44 17 -24L13 -15Z','#e68068')
 }
 path('M-13 -6Q-25 -16 -22 -28Q-20 -34 -14 -31L-5 -21Q-13 -19 -13 -6Z','#f09274')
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
// Kontaktpunkten ligger i skarven mellan den runda handen och tummen.
function pinch(x,y,d,release=0,a=0){
 S(x,y,a,d,1)
 path('M-56 17L-38 2C-29 -11 -7 -8 -5 5Q2 20 -19 29L-46 40L-56 30Z','#d6715e')
 path('M-54 16L-33 -2C-20 -11 -5 -5 -5 8Q-4 23 -21 26L-45 36L-54 31Z','#e68169')
 S(-20,11,-release*19)
 path('M-8 -3Q7 -10 17 -6Q24 -2 17 4Q11 7 3 6Z','#e78269')
 line('M3 6Q14 7 18 3','#ac4e4275',1.4);R()
 S(-24,0,-release*27)
 path('M-13 5Q-4 -9 8 -11Q18 -13 26 -6C32 -1 26 5 21 3Q9 -1 1 9Z','#f09376')
 line('M4 5Q10 -1 19 2','#a6473c88',1.45);R()
 R()
}
function hold(p,d,x,y,a,dir,len=51,hot=0,lit=1,el){
 arm(p,d,x-46*dir,y+27,el)
 cig(x-dir*10*Math.cos(a*rad),y-dir*10*Math.sin(a*rad),a,dir,len,lit,hot)
 pinch(x,y,dir)
}
function packet(p,x,y,open,hide=0,tilt=6){
 arm(p,-1,x-40,y+31+22*hide,[p.x-110,p.y+140])
 S(x,y,tilt)
 if(hide>0){c.beginPath();c.rect(-60,-200,150,231-69*hide);c.clip()}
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
 S(x,y+22*hide,tilt)
 path('M-49 23Q-42 -9 -27 -5L-9 4L-15 28L-37 47Z','#dc705d')
 path('M-47 23Q-42 -9 -20 -6Q-5 -9 2 0Q11 17 -4 25L-34 40Z','#e47c65')
 path('M-30 3Q-14 -14 5 -10C16 -8 12 3 6 3Q-11 0 -21 10Z','#f09173')
 line('M-20 9Q-14 3 1 3','#b85b4b',1.4)
 R()
}
function mobile(p,x,y,a,brightness=1){
 arm(p,-1,x-18*Math.cos(a*rad)-43*Math.sin(a*rad),y+43*Math.cos(a*rad)-18*Math.sin(a*rad))
 S(x,y,a)
 round(-28,-1,50,59,16,'#c96653')
 round(-24,-47,48,93,7,'#9b8479');round(-24,-46,47,92,7,'#211d26')
 O(-16,-38,3,3,'#696069');O(-16,-38,2,2,'#0d1018');O(-9,-38,1.3,1.3,'#d6b788')
 path('M-31 34Q-37 -5 -21 -9L-17 30L-10 53L-31 53Z','#d97660')
 path('M-29 37Q-40 1 -18 -3Q3 -9 8 7Q13 30 -9 35L-16 46Z','#e58068')
 path('M-29 11Q-29 -9 -21 -13Q-13 -14 -15 -3L-16 8Z','#f09273')
 line('M-17 8Q-12 0 1 1','#af504460',1.6)
 R();S();c.globalAlpha=brightness;glow(x,y-76,127,'#c4e7ff52','#bbe6ff15','#d4eaff00');R()
}
