// Rörelser och bildkomposition i v6:s klocka, före klippning.
window.regi=(()=>{
 const ramp=(f,a,b,c,d)=>ease(a,b,f)-ease(c,d,f)
 function play(p,f){
  const pulse=(...t)=>ramp(f,...t)
  const blend=(key,to,w)=>p[key]+=(to-p[key])*w
  if(p.role==='E'){
   blend('smile',-1.6,pulse(657,666,670,677))
   blend('smile',-4.1,pulse(1306,1313,1329,1344))
   p.squint=(p.squint||0)+.17*pulse(1310,1318,1329,1344)
   const hold=pulse(1480,1486,1544,1556)
   blend('look',.96,hold);blend('down',-.4,hold)
   p.blink*=1-hold
  }
  if(p.role!=='I')return
  p.smile=(p.smile||0)+3*pulse(657,662,671,677)
  const hold=pulse(1480,1487,1549,1556),away=ease(1532,1536,f)
  blend('look',-.94+.84*away,hold);blend('down',.53+1.23*away,hold)
  blend('blink',pulse(1530,1532,1533,1536),hold)
  p.angle+=3.8*pulse(1534,1544,1547,1556)
  const read=pulse(1726,1731,1774,1781)
  blend('down',2.03,read);blend('look',-.52,read)
  const seek=pulse(1816,1822,1847,1858)
  blend('look',-.96,seek);blend('down',.54,seek)
  const catchOn=pulse(2833,2842,2875,2905)
  p.blink*=1-catchOn
  blend("squint",-.39,catchOn)
  blend('brow',-3,catchOn)
  p.nod-=2.2*catchOn
 }
 // Grannbåset öppnas inåt. Behåll vänster gångjärn, kakel och de två låsens position.
 function stall(c,img,f){
  const open=.44+.56*ease(3209,3227,f)
  c.save()
  c.fillStyle='#1e1522';c.fillRect(410,21,103,303)
  const g=c.createLinearGradient(0,21,0,324)
  g.addColorStop(0,'#1c1521');g.addColorStop(1,'#563436')
  c.fillStyle=g;c.fillRect(411,22,101,300)
  for(let y=42;y<315;y+=23){
   c.fillStyle='#180f1c74';c.fillRect(411,y,101,1.1)
  }
  for(let x=416;x<513;x+=24)c.fillRect(x,21,1.1,302)
  c.fillStyle='#281e2a';c.fillRect(410,300,103,24)
  c.fillStyle='#121321';c.fillRect(507,21,6,303)
  // Perspektiv genom vertikala remsor av samma målade dörr.
  const k=1-.45*open
  for(let x=0;x<104;x++){
   const h=x/104*open
   c.drawImage(img,(410+x)*img.width/640,21*img.height/360,1.15*img.width/640,303*img.height/360,
     410+x*k,21+15*h,k+.42,303-34*h)
  }
  c.fillStyle='#10342e';c.fillRect(410+104*k,21+15*open,3,303-34*open)
  c.restore()
 }
 function evidence(r,t,f){
  const {layer,body,drink,pose}=r
  const p=pose(t,'E',[[0,0,0,-1,-1,.1,-.7,.3,0]],[],320,190)
  p.bag=false;p.dust=true
  layer('E');body(p)
  for(const d of [-1,1]){
   const h=1.55*Math.sin((f-4385)/9+d*.6)
   drink(p,d,[320+38*d,232+h+2*d,d*2,1,d===1?52:46],-d)
  }
 }
 return {play,stall,evidence}
})()
