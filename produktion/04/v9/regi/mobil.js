// Reverse insert. The thumb and screen share one moving coordinate system.
function avmarkera(u,opt,t){
 ensemble.direct(out,{...t,noQueue:true,cam:[1,320,180]},opt,r=>{
  const {layer,S,R,O,line,path}=r
  opt.motbild=true; layer('bg');motbild(r.ctx(),window.filmFrame)
  const c=r.ctx()
  c.fillStyle='#20112466';c.fillRect(0,0,640,360)
  layer('I')
  S(-15,58,-6,1.12);roller.back(r.ctx(),1);R()
  layer('prop')
  const g=r.ctx(),move=(a,b)=>ease(a,b,u)
  const tap=move(9,15)-move(16,23),press=move(13,15)-move(16,19)
  S(297+3*Math.sin(u/7),181+3*press+2*Math.cos(u/6),-7+1.6*Math.sin(u/8)-1.4*press,1.04)
  function box(x,y,w,h,rad,fill){
   g.beginPath();g.roundRect(x,y,w,h,rad);g.fillStyle=fill;g.fill()
  }
  path('M-65 220L-70 123Q-99 100 -101 65L-97 37Q-94 19 -62 12L75 5Q100 6 101 69L92 241Z','#b85c50')
  path('M-109 139L87 152L117 250L-116 250Z','#253454')
  line('M-100 148L82 160','#76738e',2)
  box(-86,-151,178,320,20,'#9b7071');box(-88,-154,177,319,20,'#1c1626')
  box(-21,-145,41,4,2,'#483747');O(-35,-143,2,2,'#59516e')
  box(-80,-133,160,266,3,'#b4b1b8')
  box(-80,-133,160,28,2,'#425783')
  const text=(x,y,s,size,col,w=500)=>{
   g.fillStyle=col;g.font=w+' '+size+'px Helvetica, Arial, sans-serif';g.fillText(s,x,y)
  }
  text(-72,-114,'Kommentarer',13,'#fff4e8',700)
  box(-77,-100,154,229,1,'#e6d9cd')
  function person(y,fill){
   O(-58,y,11,11,fill);O(-58,y-2,3.8,4,'#eed0ac');O(-58,y+5,6,3,'#eed0ac')
  }
  person(-79,'#883545');text(-40,-73,'Emma',13,'#33486e',700)
  text(-70,-50,'Fyra indieband och',14,'#312633')
  text(-70,-32,'inte en enda tjej?',14,'#312633')
  text(-70,-12,'Gilla    Svara     86',12,'#405780',600)
  line('M-70 -3H70','#b9acaa',1)
  person(17,'#553e37')
  box(-39,12,70,6,3,'#68758d')
  text(-70,44,'Tråkigt att du',14,'#312633')
  text(-70,62,'känner så.',14,'#312633')
  const on=u<16
  if(on)box(-71,74,63,26,6,'#405f96')
  text(-63,92,on?'Gillar  1':'Gilla',13,on?'#fff5ee':'#425683',700)
  text(4,92,'Svara',13,'#465b7b')
  line('M-67 109H65','#baaeab',1)
  O(0,149,10,10,'#362939')
  for(let i=0;i<3;i++){
   S(92,4+26*i,5);box(-16,-11,32,22,10,'#d57c68');R()
  }
  // Hand enters from screen left in the reverse angle.
  const x=-89+46*tap,y=48+39*tap
  path('M-87 140Q-113 116 -109 75L-110 54Q-104 34 '+x+' '+(y-14)+'Q'+(x+17)+' '+(y-13)+' '+(x+15)+' '+(y+3)+'Q'+(x+13)+' '+(y+13)+' '+(x+2)+' '+(y+15)+'L-79 129Z','#ed9476')
  O(x+2,y,9+press,10,'#f9b297',-.4)
  line('M-101 101Q-95 103 -90 101','#aa5648',1.7)
  R()
 })
}
