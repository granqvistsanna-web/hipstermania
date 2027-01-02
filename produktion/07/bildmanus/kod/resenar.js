// Exteriör B5. Marken, reflexerna och ljuset delar bildkoordinater med kuren.
;(async()=>{
 const street=await loadImage('../forlagor/Vasaplatsen-B3-ute.png')
 const ad=await loadImage('../referenser/Gina-Tricot.png')
 const extra=await loadImage('../B5/prov/Resenar.png')
 begin(extra.width,extra.height,1)
 c.drawImage(extra,0,0)
 line('M568 997 Q545 1244 686 1347','#271a24',10)
 line('M569 998 Q546 1244 687 1347','#a16353',3)
 const group=c.canvas
 // Mjuk nedskalning av pappersstrukturen. Låt ansikten och koppel ligga skarpt.
 function down(layer,w,h){
  let a=layer
  while(a.width>w*1.7){
   begin(Math.round(a.width/2),Math.round(a.height/2),1)
   c.drawImage(a,0,0,c.canvas.width,c.canvas.height)
   a=c.canvas
  }
  begin(w,h,1);c.drawImage(a,0,0,w,h)
  return c.canvas
 }
 const passenger=down(group,110,196)
 for(const arrival of [false,true]){
  const pair=await loadImage('prov/kur/'+(arrival?'par':'parstart')+'.png')
  const z=1920/street.height,offset=171
  const x=(585-offset)*z,y=1072*z,d=.46
  begin(1080,1920,1)
  c.drawImage(passenger,621,1197)
  const solo=c.canvas
  begin(1080,1920,1)
  c.drawImage(pair,x-540*d,y-1254*d,1080*d,1920*d)
  const girls=c.canvas
  if(!arrival){
   c.drawImage(solo,0,0)
   write('kur/gatapar')
  }
  begin(1080,1920,1)
  S(-offset*z,0,0,z);c.drawImage(street,0,0)
  eval(fs.readFileSync('hallplats.js','utf8'))
  R()
  function reflected(layer,left,right,feet,span,strength){
   const rnd=seed(9875)
   for(let j=0;j<span;){
    const t=j/span
    const h=1+Math.floor(rnd()*3),delta=(rnd()-.55)*(3+23*t)
    S(left+delta,feet+j+h,0,1,-1)
    c.globalAlpha=strength*(1-t)**1.5*(.46+.64*rnd())
    c.drawImage(layer,left,feet-(j+h)*1.32,right-left,h*1.32,0,0,right-left,h)
    R();j+=h
   }
  }
  function shade(x,y,rx,ry){
   S(x,y,0,rx,ry)
   const g=c.createRadialGradient(0,0,0,0,0,1)
   g.addColorStop(0,'#1f1326cd');g.addColorStop(.52,'#1f13266b');g.addColorStop(1,'#29172900')
   box(-1,-1,2,2,g);R()
  }
  nearT(535,1399,185,69,'#ffb959',.17)
  reflected(solo,615,746,1387,96,.44)
  reflected(girls,458,616,1421,137,.52)
  shade(675,1386,61,6);shade(660,1387,28,3);shade(700,1386,23,3)
  S();c.globalAlpha=.94;c.drawImage(solo,0,0);R()
  shade(537,1420,104,10)
  for(const u of [506,528,556,582])shade(u,1421,19,4)
  c.drawImage(girls,0,0)
  nearT(534,1176,219,152,'#ffae43',.12)
  let v=c.createRadialGradient(532,1062,450,532,1062,1260)
  v.addColorStop(0,'#1c112000');v.addColorStop(1,'#160d2050');box(0,0,1080,1920,v)
  write(arrival?'kur/infart':'kur/gata')
 }
})()
