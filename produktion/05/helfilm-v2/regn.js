// Spår på glaset och fritt fall har olika klockor. En droppe accelererar när den
// tar upp vatten längs sin bana, fastnar igen och lämnar ett blankt spår.
function rivulets(f,x0,w,h,seed,count,scale=1,hole=0){
 S();c.beginPath();c.rect(x0,0,w,h)
 if(hole){c.moveTo(355+34*hole,183);c.arc(355,183,34*hole,0,TAU)}
 c.clip('evenodd')
 if(N===18&&seed===63&&F>=edit.splice)f-=edit.skip
 const rnd=random(seed)
 for(let j=0;j<count;j++){
  const x=x0+rnd()*w,size=scale*(.48+rnd()**2*1.38),speed=.48+rnd()*1.25,phase=rnd()*900
  const t=(f*speed+phase)%(h+132),q=t/51
  const y=51*(Math.floor(q)+ease(.2,.87,q%1)*.86+(q%1)*.14)-11
  const trail=17+44*rnd(),dx=1.2*Math.sin(y*.055+phase),v=Math.sin(Math.PI*(q%1))**2
  c.globalAlpha=.44+.5*rnd()
  if(y<-4||y>h+trail)continue
  const warm=seed!==31&&seed!==63&&Math.abs(x-385)<230
  const tint=warm?'#ffda9d':'#b0d5f3'
  const d='M'+(x+dx)+' '+y+'q'+(-dx*1.8)+' '+(-trail*.47)+' '+(-dx)+' '+(-trail)
  line(d,'#15182631',size*1.34);line(d,tint+'38',size*.61)
  S(x+dx,y,0,size,size*(1.26+v*.63))
  path('M0 -3Q2 1 0 1.3Q-2 1 0 -3','#10182695')
  O(-.21,.56,.67,.39,tint+'cc');O(.38,-.6,.24,.34,'#fffbea99')
  R()
 }
 R()
}
function rain(f,hole=F>=2425?1:0){
 const r=random(728)
 S();c.beginPath();c.rect(0,0,121,410);c.clip()
 for(let j=0;j<179;j++){
  const speed=9+r()*21,depth=(speed-8)/22
  const y=(r()*480+f*speed)%480-50
  const wind=.11+.038*Math.cos(f*.033)
  const x=(r()*167+190-y*wind+Math.cos(f*.049+j)*1.6)%167-22
  const h=3+depth*14
  line('M'+x+' '+y+'l'+(-h*wind)+' '+h,'#a5d5ff38',.31+.64*depth)
 }
 R();rivulets(f,144,443,277,902,58,1,hole)
}
function wetRail(f){
 if(N===18&&F>=edit.splice)f-=edit.skip
 const r=random(33)
 for(let j=0;j<64;j++){
  const x=r()*816,t=(f+r()*80)%(29+53*r()),h=1+3*r()
  if(t>5||Math.abs(x-368)<23)continue
  for(const d of [-1,1]){
   const y=414-h*t*(1-t/5)
   O(x+d*t*1.4,y,.67,.9,d>0?'#b8e4ff91':'#ffce988a')
  }
  O(x,415,t*1.5,.57,'#c7e7fa77')
 }
 for(let j=0;j<18;j++){
  const x=r()*816,t=(f+127*r())%(87+101*r())
  if(t>=25)continue
  const y=431+Math.min(t*.24,3.8)+Math.max(t-15,0)**2
  O(x,y,1.34,2+t*.055,'#10233ab7');O(x-.23,y+1.35,.86,.75,'#d7eaffbd')
 }
}
function wetDetail(){
 plate(detail)
 if(N===20){
  S();c.beginPath();c.rect(0,0,W,H);c.moveTo(600,225);c.arc(408,225,192,0,TAU);c.clip('evenodd')
 }
 rivulets(F,0,W,H,657,80,1.48)
 if(N===20)R()
}
