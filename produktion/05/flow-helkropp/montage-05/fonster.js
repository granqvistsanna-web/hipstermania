// Spåret på utsidan. Handens läge är mätt var femte källruta i F06 T2.
const wipeTrack=[[418,160],[418,160],[420,153],[424,143],[429,139],[433,137],[432,141],[429,152],[426,165],[423,180],[421,191],[420,196],[421,191],[423,179],[426,165],[429,150],[432,140],[432,136],[426,141],[420,150]]
function paneShape(cx,top,bot,rx,ry,r=1){
 const p=new Path2D()
 // Oregelbunden kant efter fingertopparna. Spåren följer glaset.
 for(let i=0;i<240;i++){
  const t=i*Math.PI/120,s=Math.sin(t),a=Math.cos(t)
  const f=r*(1+.035*Math.sin(t*3+.4)+.021*Math.sin(t*7)+.012*Math.cos(12*t)+.006*Math.sin(29*t))
  const y=(bot+top)/2+((bot-top)*.5+ry)*Math.sign(s)*Math.pow(Math.abs(s),.88)*f
  const x=cx+rx*Math.sign(a)*Math.pow(Math.abs(a),.78)*f-(y-(bot+top)*.5)*.135
  if(i)p.lineTo(x,y);else p.moveTo(x,y)
 }
 p.closePath()
 return p
}
const originalOutside05=outside
outside=function(){
 if(![16,17,18,21,22,24].includes(N)||part002===160)return originalOutside05()
 originalOutside05()
 const [l,h,a,b,p,d]=camKeys
 const key=part002===16?95*(clock002-2547)/88:95
 const ix=Math.floor(key/5),pt=wipeTrack[ix],pt2=wipeTrack[Math.min(19,ix+1)]
 const cx=mix(pt[0],pt2[0],key/5-ix),cy=mix(pt[1],pt2[1],key/5-ix)
 const top=key>25?137:cy,bot=key<35?160:key>55?196:Math.max(cy,160)
 const w=24+4*ease(20,54,key)+2*ease(54,85,key)
 const x=mix(cx,426,ease(1,23,key))
 save();c.beginPath();c.rect(l,0,d-l-18,h);c.clip()
 c.globalAlpha=.83
 box(l,0,d-l,h,grad(l,0,d,h,'#76a3bf3b','#caaf9930','#8291a43b'))
 for(const [rad,alpha] of [[1.14,.24],[1.04,.49],[.99,.92]]){
  const edge=paneShape(x,top,bot,w,33,rad)
  save();c.clip(edge);c.globalAlpha=alpha
  c.drawImage(clean,0,0,W,H)
  box(370,73,109,165,'#ffc98029')
  restore()
 }
 const rng=seed(634)
 const edge=paneShape(x,top,bot,w,33,1.02)
 c.lineWidth=1.5;c.strokeStyle='#ffdfa426';c.stroke(edge)
 for(let i=0;i<125;i++){
  const t=rng()*Math.PI*2,s=Math.sin(t),a=Math.cos(t)
  const k=1+.035*Math.sin(t*3+.4)+.021*Math.sin(t*7)+.012*Math.cos(12*t)+.006*Math.sin(29*t)+.15*(rng()-.5)
  const yy=(top+bot)*.5+((bot-top)*.5+33)*Math.sign(s)*Math.pow(Math.abs(s),.88)*k
  const xx=x+w*Math.sign(a)*Math.pow(Math.abs(a),.78)*k-.135*(yy-(top+bot)*.5)
  const sz=.14+.9*rng()**3
  oval(xx,yy,sz,sz*1.6,'#ffe5bf9a')
 }
 restore()
}
let pane05,room05
function kitchenPlate05(){
 box(-1,-1,818,461,grad(0,0,0,459,'#57332c','#a26641','#8c5534','#3a2427'))
 // Fogar i kaklet och köksbänken
 for(let x=14;x<816;x+=53)box(x,0,1.3,338,'#3319223a')
 for(let y=21;y<=338;y+=53)box(0,y,816,1.2,'#32172436')
 box(0,324,816,135,'#462629')
 box(0,316,816,9,'#301d22')
 box(0,311,816,6,'#784332')
 for(let x=10;x<816;x+=92){box(x,330,2,130,'#321b20');box(x+27,343,37,4,'#291c22')}
 for(const x of [112,156,192,636,664,718]){
  const y=241+x%41
  box(x-5,y-20,10,26,'#30282b')
  fill('M'+(x-5)+' '+y+'q-9 4 -9 12V311h28V'+(y+12)+'q0 -9 -9 -12Z','#32272a')
  box(x-12,y+15,24,17,'#84573e')
 }
 glow(392,135,291,'#ffb04eda');glow(382,91,157,'#ffac339e')
 box(385,0,3,87,'#391e21')
 fill('M327 113C339 55 432 55 445 113Z',grad(330,71,333,114,'#da7838','#ffca72'))
 oval(386,113,59,6,'#fff0ae')
 glow(387,118,90,'#ffd7727e')
}
function wetBead05(x,y,w,h,lit){
 oval(x+.4,y+.7,w*1.07,h*1.05,'#0e122c5a',6)
 oval(x,y+h*.32,w*.9,h*.63,lit?'#ffc28084':'#aecfe486',7)
 oval(x-.27*w,y-h*.51,w*.39,h*.25,lit?'#fff5b9c9':'#e9fbffc9',27)
}
function mistPlate05(){
 // Låt rummets ljus tränga igenom den kalla, våta delen av glaset.
 box(0,0,W,H,grad(0,0,816,90,'#1b2c42','#4e4950','#a67653','#4e4951','#1c2a3c'))
 box(0,0,W,H,grad(0,0,0,H,'#16263a5c','#d2cfcb15','#0b1c34c5'))
 glow(376,96,257,'#f9b56598')
 const rnd=seed(937)
 for(let i=0;i<3300;i++){
  const x=rnd()*W,y=rnd()*H
  oval(x,y,1+rnd()*14,1+rnd()*22,i%2?'#c4d4ed07':'#1d1b3107',10)
 }
 save()
 c.globalCompositeOperation='destination-out'
 for(let i=0;i<=26;i++){
  c.globalAlpha=.06+.57*Math.pow(i/26,2)
  c.fillStyle='#000'
  c.fill(paneShape(407,169,276,216,135,1.24-i*.0155))
 }
 restore()
 // Släpränder och samlade droppar vid handens vändpunkter.
 for(let i=0;i<93;i++){
  const j=i%2?1:-1,x=407+j*(170+rnd()*60),y=66+310*rnd()
  const dx=-(y-220)*.13+j*(12-Math.pow((y-220)/32,2))
  const k=.3+1.6*rnd()
  line('M'+(x+dx)+' '+y+'q'+(j*5-6)+' 25 -9 52',i%3?'#fbdfa41b':'#1f213321',k)
 }
 for(let i=0;i<660;i++){
  const t=rnd()*Math.PI*2,s=Math.sin(t),a=Math.cos(t)
  const k=1+.035*Math.sin(t*3+.4)+.021*Math.sin(t*7)+.012*Math.cos(12*t)+.006*Math.sin(29*t)+.19*(rnd()-.55)
  const y=222.5+188.5*Math.sign(s)*Math.pow(Math.abs(s),.88)*k
  const x=407+216*Math.sign(a)*Math.pow(Math.abs(a),.78)*k-.135*(y-222.5)
  const w=.23+2.4*rnd()**5
  c.globalAlpha=.28+.64*rnd();wetBead05(x,y,w,w*(1+rnd()),true)
 }
 c.globalAlpha=1
 for(let i=0;i<660;i++){
  const x=rnd()*816,y=rnd()*459
  if(Math.abs(x-407)<225)continue
  const w=.2+2.4*rnd()**6
  wetBead05(x,y,w,w*1.24,x>130&&x<653)
 }
}
const oldInsert05=insertFrame
insertFrame=function(){
 if(N!==20)return oldInsert05()
 if(!room05)room05=bake(kitchenPlate05)
 if(!pane05)pane05=bake(mistPlate05)
 c.drawImage(room05,0,0,W,H)
 kitchen002()
 c.drawImage(pane05,0,0,W,H)
 save()
 const out=new Path2D();out.rect(0,0,W,H)
 out.addPath(paneShape(407,169,276,216,135,.992));c.clip(out,'evenodd')
 c.globalAlpha=.78
 const t=metrics.index;metrics.index=clock002
 glassRain(0,0,W,H,410,11,1.63,0);metrics.index=t
 restore()
 for(const [x,y,v,w] of [[82,23,1.27,3],[165,303,.57,2.4],[200,132,.35,2.3],[606,172,.6,2.3],[696,65,.93,3.8],[725,255,.55,2.1],[430,388,.42,2.4],[292,12,.31,1.7]]){
  const b=(y+v*(clock002-2864))%540
  const yy=b+4*Math.sin(b/14)
  const xx=x+2*Math.sin(yy/19)
  line('M'+x+' '+(yy-85)+'q-4 18 2 47T'+xx+' '+yy,'#0a1a362e',w*1.3)
  line('M'+x+' '+(yy-72)+'q-1 27 1 43T'+(xx-1)+' '+yy,'#fff6de57',.8)
  wetBead05(xx,yy,w,w*1.82,x>166&&x<650)
 }
}
