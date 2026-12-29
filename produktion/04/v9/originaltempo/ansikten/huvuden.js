 // One continuous set of pivots, with the original printed paper for each material.
 const heads=(()=>{
  let paints
  const pth=d=>new Path2D(d),limit=x=>Math.min(1,Math.max(-1,x))
  const ink='#24151c'
  function stock(c){
   if(paints)return paints
   const e=actors.originalE,i=actors.originalI
   function paper(img,x,y,w,h){
    const sw=surface(w*2,h*2),g=sw.getContext('2d')
    for(const a of [-1,1])for(const b of [-1,1]){
     g.setTransform(a,0,0,b,w,h)
     g.drawImage(img,x,y,w,h,0,0,w,h)
    }
    return c.createPattern(sw,'repeat')
   }
   paints={red:paper(e,525,471,106,65),dark:paper(e,253,325,129,160),
           apricot:paper(i,495,482,109,110),gold:paper(i,609,83,121,112)}
   return paints
  }
  function shade(c,d,col,x,y,w){
   c.fillStyle=col;c.fill(d)
   const light=c.createLinearGradient(x-w,y-90,x+w,y+90)
   for(const [t,h] of [[0,'#ffb07523'],[.47,'#ffa04b00'],[1,'#75212e31']])light.addColorStop(t,h)
   c.fillStyle=light;c.fill(d)
  }
  function oval(c,x,y,w,h,col){
   c.fillStyle=col;c.beginPath();c.ellipse(x,y,w,h,0,0,Math.PI*2);c.fill()
  }
  function pen(c,path,color,w){
   c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.strokeStyle=color;c.stroke(pth(path))
  }
  // Stroke, brow and eyes are in the same rotating plane as both lenses.
  function emma(c,p){
   const {red,dark}=stock(c)
   const u=limit(p.yaw),v=limit(u*1.27),a=Math.abs(v),tilt=-.081*v
   const mid=534+93*v
   c.save();c.scale(.215,.215);c.translate(-534,-567)
   c.save();c.translate(20*v+.9*(p.drag||0),0)
   const bob=pth('M214 559Q105 424 226 277L299 177C396 -1 670 -8 770 175L847 275Q968 417 865 560L834 563L842 501L800 567Q544 584 281 563L239 518L249 562Z')
   c.fillStyle=dark;c.fill(bob);c.clip(bob)
   c.globalAlpha=.6
   c.clip(pth('M112 20H924V570H862L812 420L860 264L759 113L400 175L359 566H112Z'))
   c.drawImage(actors.originalE,-22,0);c.restore()
   c.save();c.translate(mid,348);c.rotate(tilt)
   const left=-200-4*v,right=200-10*v
   const jaw=pth('M'+left+' -69L-175 -113H-132L-116 -163L-103 -113L-28 -113L-5 -74L10 -113H48L51 -169L85 -113H135L'+right+' -50Q'+(right-6)+' 145 '+(86-13*v)+' 204Q'+(25+21*v)+' 235 '+(-82+8*v)+' 209Q'+(left+12)+' 180 '+left+' -69Z')
   shade(c,jaw,red,-82*v,8,207)
   c.restore()
   c.save();c.translate(mid,348);c.rotate(tilt)
   const blink=p.blink||0
   for(const side of [-1,1]){
    c.save();c.translate(108*side,0);c.scale(1-.032*side*v,1)
    const X=side<0?530:742,Y=side<0?358:340
    const lens=side<0?83:78
    c.save();c.beginPath();c.arc(0,0,104,0,Math.PI*2);c.clip()
    c.save();c.rotate(.081);c.drawImage(actors.originalE,X-107,Y-107,214,214,-107,-107,214,214);c.restore()
    const circle=new Path2D();circle.arc(0,0,lens+1,0,Math.PI*2)
    shade(c,circle,red,-108*side-60*v,0,245)
    c.clip(circle)
    c.translate(0,-22+(p.down||0)*16+blink*29);c.rotate(side*(p.brow||0)*.014)
    const k=Math.max(0,(1-blink)*(1-(p.squint||0)*.8))
    if(k>.01)oval(c,59*limit(p.look),17*k,9.6,15*k,ink)
    pen(c,'M-79 0H82',ink,9)
    c.restore()
    c.drawImage(actors.originalE,405,337,16,24,side<0?-123:98,-14,25,28)
    c.restore()
   }
   c.drawImage(actors.originalE,630,323,15,20,-11,-14,22,28)
   pen(c,'M0 56L'+(21*v)+' 99L-1 109','#ab382d',10)
   if(p.dust){c.fillStyle='#62202b85';c.fill(pth('M-144 112L-86 104L-120 116L-91 115L-139 132Z'))}
   c.restore();c.restore()
   return [20*v+5.6*u,-11.2+.22*(p.jaw||0),-4*v]
  }
  function ingrid(c,p,contact){
   const {gold,apricot}=stock(c)
   const y=limit(p.yaw),u=limit(y*1.24),b=Math.abs(u),q=.237
   // The jaw and the mouth follow the same axis all the way through front.
   const mx=600+21*y/q,eye=mx-5*u,tip=mx+146*limit(y/.62)
   const fringe=600+21*u,knot=600-76*u
   c.save();c.translate(0,-14);c.scale(q,q);c.translate(-600,-619)
   const hair=pth('M418 530Q351 260 590 212C750 202 834 378 744 547L691 579H456Z')
   c.fillStyle=gold;c.fill(hair)
   c.save();c.translate(knot-672,1)
   c.clip(pth('M575 211C502 95 685 -18 767 101Q819 190 724 245L619 242Z'))
   c.drawImage(actors.originalI,0,0);c.restore()
   const gust=Math.max(-18,Math.min(18,(p.drag||0)*2))
   c.save();c.translate(knot,227)
   c.fillStyle=gold
   c.fill(pth('M-35 2Q-191 -50 -194 -86Q-195 -125 -179 -142Q-188 -31 -35 2M-52 -2Q-225 -51 -296 57Q-202 -26 -54 8M-10 5Q160 11 190 129Q140 19 -10 18M5 11Q168 14 150 189Q142 59 5 11'))
   c.fillStyle='#83462b';c.fill(pth('M-67 -6L31 7L24 12L37 19Z'))
   c.restore()
   for(const s of [-1,1]){
    const x=600+s*(148-21*s*u-59*Math.max(0,s*u)),h=516+10*s*u
    c.save();c.translate(x,h);c.scale(s,1)
    oval(c,0,0,52,55,apricot)
    c.strokeStyle='#ffdfac';c.lineWidth=7
    for(const [xx,yy]of [[3,54],[28,44]]){c.beginPath();c.ellipse(xx,yy,11,22,-.1,-1.7,3.8);c.stroke()}
    c.restore()
   }
   const lx=432+8*u,rx=768+8*u
   const jaw=pth('M'+fringe+' 248Q'+(lx+16)+' 385 '+lx+' 447L'+lx+' 526Q'+(mx-73)+' 700 '+mx+' 690Q'+(mx+73)+' 700 '+rx+' 526L'+rx+' 447Q'+(rx-16)+' 385 '+fringe+' 248Z')
   shade(c,jaw,apricot,600,490,173)
   if(contact)contact.ingridEyes=c.getTransform().transformPoint({x:eye,y:424}).y
   const blink=p.blink||0
   for(const s of [-1,1]){
    c.save();c.translate(eye+60*s,424-4*u*s+(p.down||0)*9+blink*14)
    c.rotate(-.057*u+s*(p.brow||0)*Math.PI/180)
    const k=Math.max(0,(1-blink)*(1-(p.squint||0)*.8)),w=42-4*s*u
    if(k>.01){
     c.save();c.scale(w/42,k)
     const eyePath=pth('M-42 0H42Q34 31 -4 28Q-36 28 -42 0')
     c.fillStyle='#ffe2bf';c.fill(eyePath);c.clip(eyePath)
     oval(c,28*limit(p.look),8,9.5,12,ink);c.restore()
    }
    pen(c,'M'+(-w)+' 0H'+w,ink,7.6);c.restore()
   }
   const ridge=mx+17*u
   const nose=pth('M'+ridge+' 426L'+tip+' 584L'+(mx-12*u-26*(1-b))+' 574Z')
   shade(c,nose,apricot,600,490,173)
   pen(c,'M'+(ridge+(tip-ridge)*.16)+' 451L'+(ridge+(tip-ridge)*.67)+' 532','#ffd6ab',3.3)
   c.fillStyle=gold
   const lock=fringe+26-65*u-24*b
   c.fill(pth('M'+(fringe-6)+' 228Q'+(fringe+15)+' 328 '+lock+' 520Q'+(lock+6)+' 629 '+(lock+gust-4)+' 766Q'+(lock+19+gust)+' 656 '+(lock+12)+' 518Q'+(fringe+35)+' 288 '+(fringe+5)+' 221Z'))
   c.fill(pth('M500 260Q311 388 353 560Q345 418 500 260M700 260Q880 349 840 508Q837 388 700 260'))
   c.restore()
  }
  return {emma,ingrid}
 })()
