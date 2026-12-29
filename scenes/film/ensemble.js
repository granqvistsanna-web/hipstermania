// All joints are in camera units. Positive yaw faces screen right. Local origins
// are the collarbone for the body, the nape for the head and the carpus for a hand.
const ensemble=(()=>{
 const pi=Math.PI, clamp=(x,a,b)=>Math.max(a,Math.min(x,b)),mix=(x,y,k)=>x+(y-x)*k
 let c,mat={}
 // Independently rendered RGBA passes. A prop can pass from one actor to
 // another between two hand passes without becoming part of either costume.
 let output,options,pass
 const buffers={}
 // Light comes through the open concert entrance on camera left. Work
 // from the exposed silhouette so moving joints keep the same light.
 function scratch(name,w,h){
  let canvas=buffers[name]
  if(!canvas||canvas.width!==w||canvas.height!==h)canvas=buffers[name]=surface(w,h)
  const g=canvas.getContext('2d')
  g.globalCompositeOperation='source-over';g.globalAlpha=1
  g.clearRect(0,0,w,h)
  return g
 }
 function finish(src,id){
  const w=src.width,h=src.height,U=w/640
  if(id==='bg'){
   if(options.depth!==false){
    // Take the edge off the tile grid, keeping the grain in the paint.
    const focus=options.heart?.86:.52
    const b=scratch('distance',Math.round(w*focus),Math.round(h*focus))
    b.drawImage(src,0,0,b.canvas.width,b.canvas.height)
    output.drawImage(b.canvas,0,0,w,h)
    const wash=output.createLinearGradient(0,0,w,0)
    wash.addColorStop(0,'#2e172431');wash.addColorStop(.31,'#4d383544')
    wash.addColorStop(.64,'#3d413442');wash.addColorStop(1,'#192e3439')
    output.fillStyle=wash;output.fillRect(0,0,w,h)
   }else output.drawImage(src,0,0)
   return
  }
  if(id==='queue'){output.drawImage(src,0,0);return}
  const isEmma=id==='E',ink=isEmma?'#421524':id==='I'?'#192a42':'#522625'
  const scale=U*(id==='prop'?.65:1)*(options.establishing?.77:1)
  const mat=scratch('inkPass',w,h)
  mat.drawImage(src,0,0);mat.globalCompositeOperation='source-in';mat.fillStyle=ink;mat.fillRect(0,0,w,h)
  const silhouette=mat.canvas
  if(options.contour!==false){
   output.globalAlpha=.095;output.drawImage(silhouette,2.6*scale,2.1*scale)
   output.globalAlpha=.21
   for(const [x,y] of [[.85,.35],[.12,.8],[-.64,.3],[-.24,-.58],[.56,-.44]])output.drawImage(silhouette,x*scale,y*scale)
   output.globalAlpha=1
  }
  output.drawImage(src,0,0)
  if(options.rim===false)return
  // Subtract a shifted copy to reveal the lit side. The narrow, inward
  // band leaves the background transparent on an exported cel.
  const rim=scratch('rimPass',w,h)
  rim.drawImage(src,0,0);rim.globalCompositeOperation='destination-out'
  const edge=options.lighting?.edge||0
  rim.drawImage(src,(1.4+1.6*edge)*scale,1.15*scale)
  rim.globalCompositeOperation='source-in'
  const light=rim.createLinearGradient(0,0,w*.45,h)
  light.addColorStop(0,isEmma?'#ffb473d9':'#ffe6a1e8')
  light.addColorStop(.5,isEmma?'#ff8368ad':'#ffce87bd')
  light.addColorStop(1,isEmma?'#ff72585e':'#ffb66c73')
  rim.fillStyle=light;rim.fillRect(0,0,w,h)
  rim.clearRect(0,0,w,2*scale);rim.clearRect(0,0,Math.max(2.5,2+1.6*edge)*scale,h)
  output.globalAlpha=Math.min(1,.72+.26*edge)
  output.drawImage(rim.canvas,0,0)
 }
 function layer(id){
  if(pass){
   c.restore()
   if(options[pass]!==false){
    options.lighting?.layer(c,pass,output.getTransform())
    output.save();output.resetTransform()
    if(options.finish)finish(c.canvas,pass)
    else output.drawImage(c.canvas,0,0)
    output.restore()
   }
  }
  pass=id
  if(!id){c=output;return}
  options.active?.add(id)
  const {width:w,height:h}=output.canvas
  const buffer=buffers[id]??=surface(w,h)
  if(buffer.width!==w||buffer.height!==h){buffer.width=w;buffer.height=h}
  c=buffer.getContext('2d')
  c.save();c.resetTransform();c.clearRect(0,0,w,h);c.setTransform(output.getTransform())
  if(options.offset?.[id])c.translate(...options.offset[id])
 }
 const P=s=>new Path2D(s)
 function path(s,col){c.fillStyle=mat[col]||col;c.fill(typeof s==='string'?P(s):s)}
 function line(s,col,w=2,cap='round'){c.lineCap=cap;c.lineJoin='round';c.lineWidth=w;c.strokeStyle=mat[col]||col;c.stroke(typeof s==='string'?P(s):s)}
 function O(x,y,w,h,col,a=0){oval(c,x,y,w,h,mat[col]||col,a*rad)}
 function S(x=0,y=0,a=0,s=1,v=s){c.save();c.translate(x,y);c.rotate(rad*a);c.scale(s,v)}
 const R=()=>c.restore()
 const handPoses=window.handRig?.studio({S,R,path,line})
 let hands=handPoses
 function useHands(on){hands=on?handPoses:null}
 // Mirror the small fabric swatches at their boundaries. Grain stays in local
 // space as the arm rotates, including the cuff and the folded return.
 function materials(g){
  const proof=!!options?.polish
  if(mat.skin&&mat.proof===proof)return
  mat={proof}
  let seed=1234567
  function noise(){seed=(seed*16807)%2147483647;return seed/2147483647}
  function texture(k,color,src,rect,contrast=1,wear=0){
   const el=surface(256,256),b=el.getContext('2d',{willReadFrequently:true})
   b.fillStyle=color;b.fillRect(0,0,256,256)
   if(src){
    b.globalAlpha=.91
    for(let i=0;i<4;i++){b.save();b.translate(i%2?256:0,i>1?256:0);b.scale(i%2?-1:1,i>1?-1:1);b.drawImage(src,...rect,0,0,128,128);b.restore()}
   }
   const pix=b.getImageData(0,0,256,256),p=pix.data
   for(let j=0;j<p.length;j+=4){
    const val=contrast*((noise()+noise()+noise()-1.5)*20)
    for(let u=0;u<3;u++)p[j+u]+=val
   }
   // Tint the sampled paper, preserving the fibres in local cel space.
   const tint=proof&&({skin:[252,132,114,.24],gold:[192,130,54,.22],
    bob:[56,22,32,.19],knit:[137,29,44,.27],jean:[83,110,138,.42],
    seam:[177,164,143,.28],navy:[26,34,72,.25],tort:[137,59,16,.22]})[k]
   if(tint)for(let j=0;j<p.length;j+=4)for(let u=0;u<3;u++)p[j+u]=mix(p[j+u],tint[u],tint[3])
   b.putImageData(pix,0,0)
   if(proof)b.globalAlpha=k==='knit'?.36:.61
   if(wear)for(let i=0;i<wear;i++){
    let x=noise()*256,y=noise()*256,w=1+noise()*3
    if(k==='jean'){
     // Distressed patches follow the grain in the arm's own frame.
     x=(Math.floor(x/64)*64+18+noise()*17+.1*y)%256
     b.fillStyle='#f8c78530';b.fillRect(x,y,1+noise(),2+noise()*4)
    }
    for(let j=0;j<w*3;j++){
     b.fillStyle=j%3?'#ffeac248':'#ffce8b66'
     b.fillRect(x+noise()*w,y+noise()*w*1.6,noise()*2,noise()*3)
    }
   }
   if(k==='gold'){
    // Soften the grain in the hair swatch around its own mean colour.
    // Keep the wear positions and the noise sequence of the other layers.
    const swatch=b.getImageData(0,0,256,256),rgb=swatch.data,mean=[0,0,0]
    for(let i=0;i<rgb.length;i+=4)for(let j=0;j<3;j++)mean[j]+=rgb[i+j]/65536
    for(let i=0;i<rgb.length;i+=4)for(let j=0;j<3;j++)rgb[i+j]=mix(mean[j],rgb[i+j],.73)
    b.putImageData(swatch,0,0)
   }
   mat[k]=g.createPattern(el,'repeat');mat[k].setTransform(new DOMMatrix().scale(.47))
  }
  texture('knit','#841e2c',actors.emmaImg,[582,827,130,126],.78,44)
  texture('jean','#435775',null,null,1.5,340)
  texture('bob','#2b1220',actors.emmaImg,[296,313,90,116],.52,10)
  texture('skin','#fa8976',actors.emmaImg,[518,467,105,34],.67)
  texture('gold','#cf9042',actors.ingridImg,[585,85,110,93],.65,27)
  texture('navy','#1c2748',null,null,.75,35)
  texture('ink','#281721',null,null,.4)
  texture('bone','#f7ddb3',null,null,1.15,128)
  texture('scarlet','#c33128',null,null,.93,90)
  texture('metal','#af9581',null,null,1.35,40)
  texture('seam','#978f87',null,null,1.32,220)
  texture('shade','#4a101d',null,null,.7)
  texture('olive','#43422c',null,null,.8,45)
  texture('tort','#682c14',null,null,1.35)
  texture('canvasBlack','#26232a',null,null,1.3,96)
  texture('screenWhite','#f8f2e6',null,null,1.3,36)
 }
 // Non-uniform Hermite interpolation with monotone tangents. Held poses have
 // zero velocity. Passing poses carry velocity through an arc.
 function K(f,keys){
  if(f<=keys[0])return keys[1]
  function slope(i){return (keys[i+3]-keys[i+1])/(keys[i+2]-keys[i])}
  function tangent(i){
   if(i===0||i===keys.length-2)return 0
   let a=slope(i-2),b=slope(i)
   return a*b>0?2*a*b/(a+b):0
  }
  for(let j=0;j<keys.length-2;j+=2){
   if(f>keys[j+2])continue
   let d=keys[j+2]-keys[j],u=(f-keys[j])/d,v=1-u
   return mix(keys[j+1],keys[j+3],u*u*(3-2*u))+d*u*v*(v*tangent(j)-u*tangent(j+2))
  }
  return keys.at(-1)
 }
 function track(f,rows){
  return rows[0].slice(1).map((_,i)=>K(f,rows.flatMap(r=>[r[0],r[i+1]])))
 }
 function beat(f,a,b,d,e){return ease(a,b,f)-ease(d,e,f)}
 function blink(f,...ticks){
  return Math.max(0,...ticks.map(a=>beat(f,a,a+2,a+3,a+5)))
 }
 function expression(t,name){
  let p=performanceAt(t,name)
  if(!t.revised&&t.f>=1341&&t.f<1509){
   const m=take.pose(t.f-1341)[name==='E'?'emma':'ingrid'].mouth
   p.form=m;p.amt=m==='-'?0:.88
  }else if(t.v?.who===name){
   const a=t.f-t.v.f
   const prev=performanceAt({...t,f:t.f-1},name),next=performanceAt({...t,f:t.f+1},name)
   const char=t.v.chars.findLast(([k,s])=>k<=a+1)?.[1]||''
   if(!/[bmp]/.test(char))p.amt=clamp(.65*p.amt+.24*prev.amt+.18*next.amt,0,1)
  }
  return p
 }
 function lips(p,x,y,s,a=0){
  S(x,y,a+(p.lipTilt||0),s)
  const h=p.mouth?.[0]??p.amt*(p.form==='o'?8:p.form==='e'?4:7)
  const width=6-(p.purse||0)
  if(h<1.25)line('M-'+width+' 0 Q0 '+(p.smile||0)+' '+width+' 0','ink',3.3)
  else{
   const w=p.mouth?.[1]??(p.form==='o'?5.4:p.form==='e'?10:8.6)
   // For a quoted line, draw a shallower lower lip with level corners.
   const lower=h+1.6*(1-(p.dry||0))
   // Raised corners on the laugh. The silent gag compresses the
   // corners down instead, with the tongue right at the lower lip.
   const corner=(p.retch||0)*h*.64-(p.laugh||0)*h*.7
   const shape=corner?P('M-'+w+' '+corner+' Q-'+w+' -'+h+' 0 -'+h+
    ' Q'+w+' -'+h+' '+w+' '+corner+' Q'+(w*.8)+' '+lower+' 0 '+lower+
    ' Q-'+(w*.92)+' '+lower+' -'+w+' '+corner):P('M-'+w+' 0 Q-'+w+' -'+h+' -1 -'+h+' Q'+w+' -'+h+' '+w+' 0 Q'+w+' '+lower+' 0 '+lower+' Q-'+w+' '+h+' -'+w+' 0')
   path(shape,'ink');c.clip(shape)
   if(p.mouth){
    const [,,teeth,tongue]=p.mouth
    if(teeth)O(0,-h,11,2.4*teeth,'#ffe9c2')
    if(tongue)O(1,h+1-(p.retch||0)*1.8,7,3*tongue,'#cb4c47')
   }else if(p.form==='e')O(0,-h,11,2.4,'#ffe9c2')
   else if(p.form==='a')O(1,h+1,7,3,'#cb4c47')
  }
  R()
 }
 function lid(p,d,w,white=false){
  const k=(1-p.blink)*(1-(p.squint||0)*(d<0?1:.6))
  S(0,(p.down||0)*3+p.blink*4,d*(p.brow||0),w/40,1)
  if(white&&k>.02)path('M-19 0Q-16 '+(17*k)+' 10 '+(10*k)+'L19 0','bone')
  if(k>.01)O(15*p.look,(white?2.9:4.2)*k,white?3.5:2.55,k*4.25,'ink')
  line('M-19 0L19 0','ink',white?3.35:2.9)
  R()
 }
 function specs(p,d,sx){
  S(0,0,-4,sx,1)
  O(0,0,25.8,25.8,'skin')
  lid(p,d,42)
  const ring=new Path2D()
  ring.arc(0,0,26,0,2*pi)
  line(ring,'tort',6.3)
  for(let j=0;j<14;j++){
   let a=(j+rnd(j+d)*.35)*2*pi/14
   O(Math.cos(a)*26,Math.sin(a)*26,2.7,1.6+j%3,'#39140dbb',a/rad)
  }
  R()
 }
 // Project one bent frame around a single nose bridge. The temples run
 // back to the same point on the skull on both sides. No sign flip.
 function glassesTurn(p){
  const y=p.yaw,theta=.87*y
  const sn=Math.sin(theta),cs=Math.cos(theta)
  const slip=p.slip||0
  S(47*sn,-61-slip*6,-3*y+slip*13)
  if(options.contact)options.contact.emmaEyes=c.getTransform().f
  const gap=4.4*cs
  const sides=[-1,1].map(d=>{
   const sx=cs-.21*d*sn,sy=1-.036*d*sn
   const center=d*(gap+26*sx)
   const hinge=d*(gap+51.5*sx)
   const temple=hinge+d*(6*cs-37*d*sn)
   return {d,sx,sy,center,hinge,temple}
  })
  for(const {d,hinge,temple} of sides){
   const u=clamp(.65-d*sn*3,0,1)
   if(u<=0)continue
   S();c.globalAlpha=u
   const yi=-2.2+sn*d*5-11*slip
   line('M'+hinge+' -1 L'+temple+' '+yi,'tort',5.3,'butt')
   line('M'+hinge+' -2 L'+temple+' '+(yi-1.6),'#b465324e',1,'butt');R()
  }
  line('M'+(-gap-1)+' 0Q0 -2 '+(gap+1)+' 0','tort',5.6)
  for(const {d,sx,sy,center} of sides){
   S(center,0,0,sx,sy)
   const ring=new Path2D()
   ring.arc(0,0,26,0,2*pi)
   S();c.clip(ring)
   O(0,0,26.5,26.5,'skin')
   const k=(1-p.blink)*(1-(p.squint||0)*(d<0?.55:1))
   S(-sn*2.2,(p.down||0)*2.65+p.blink*3,d*(p.brow||0)*.62)
   line('M-18 0H18','ink',3.1)
   if(k>.01)O(clamp(13.7*p.look-sn*1.6,-14,14),3.7*k,2.7/Math.sqrt(sx),4.15*k,'ink')
   R()
   if(!options.polish)O(-11,-15,6,1.9,'#ffecbe37',-32);R()
   line(ring,'tort',6)
   for(let j=0;j<16;j++){
    const a=(j+rnd(j+d)*.35)*2*pi/16
    O(Math.cos(a)*26,Math.sin(a)*26,2.72,1.6+j%3,'#39140dbb',a/rad)
   }
   const shine=new Path2D();shine.arc(0,0,28.2,pi*1.12,pi*1.56)
   line(shine,options.polish?'#db90433b':'#e397565d',1.25)
   if(options.polish){
    for(let i=0;i<6;i++){
     const a=i*1.04+.39*d,patch=new Path2D()
     patch.arc(0,0,26,a,a+.23+.07*rnd(i))
     line(patch,i%2?'#401a135c':'#bf692952',5.5,'butt')
    }
   }
   R()
  }
  // The nose stays on the facial plane under the bridge. Only the
  // tip crosses the centre line as she turns through the frontal pose.
  const tip=11*sn,base=4.8*cs
  S(-2*sn,28,2*y,options.polish?.82:1)
  path('M-1 -11L'+(tip-5)+' 1Q'+(tip-4)+' 3 '+(tip+1)+' 3L'+base+' 1Z','#c84d414e')
  path('M-1 -11L'+(tip-4)+' 0L'+(tip+3)+' 1L2 -6Z','#ff9d81')
  line('M'+(tip-3.8)+' .5L'+(tip+2.6)+' 1.5','#b8493d',1.45,'butt')
  R()
  R()
 }
 function complexion(s,dir=1){
  const skin=P(s)
  path(skin,'skin')
  options.lighting?.face(c,skin,dir)
 }
 function emmaHead(p){
  const y=p.yaw,b=Math.abs(y),cx=y*25
  const side=Math.sign(y)||1
  // Back hair, temple, face, points of the fringe and lenses have independent depth.
  S(-y*6,p.drag*.36,-p.drag*.46)
  path('M-79 -6 Q-103 -31 -79 -67 L-50 -106 Q-19 -146 22 -132 Q50 -125 69 -91 L90 -55 Q103 -21 81 -6 L77 -6 78 -22 68 -5 Q-12 0 -71 -6 L-75 -18 -74 -6Z','bob')
  R()
  if(options.polish){
   path('M-80 -14Q-93 -37 -69 -64Q-90 -35 -80 -14M68 -6L74 -30 72 -6Z','#86333341')
   path('M-60 -90Q-31 -140 7 -131Q-32 -137 -60 -90','#df826432')
  }
  S(cx,-1,0,1-(options.polish?.085:.12)*b,1)
  // Only the chin and lower lip travel with the jaw. Keep the nose,
  // bridge and lenses on the skull through a sustained vowel.
  const jaw=p.jaw||0
  complexion('M-48 -61 Q-49 -112 -14 -116 Q35 -123 49 -82 Q58 -41 34 -15 Q16 '+(7+jaw)+' -6 '+jaw+' Q-38 -4 -48 -61Z')
  S(-y*10,-1,options.rigid?-p.drag*.31:0,options.rigid?1:side,1)
  path('M-64 -72 Q-54 -128 -4 -128 Q40 -129 53 -88 L38 -91 32 -88 18 -105 20 -86 9 -84 4 -74 -3 -83 -21 -80 -24 -94 -28 -78 -40 -75 -45 -61 -52 -35Z','bob')
  R()
  if(p.dust)for(let j=0;j<22;j++)O(-23+(j%8)-4,-22-(j%8)*.6+rnd(j)*4,3,.8,'#5d34436e',-35)
  lips(p,7*y,-14+.36*jaw,1.04,-6*y)
  R()
  if(options.rigid){glassesTurn(p);return}
  S(cx-y*1,-61-(p.slip||0)*6,-4*y+(p.slip||0)*13)
  line('M-4 0H5','tort',6)
  const d1=y>0?-1:1
  for(const d of [-d1,d1]){
   const dist=29-Math.max(0,d*y)*9
   S(d*dist,0)
   if(d*y<0)line('M'+(d*23)+' -1l'+(d*(8+10*b))+' '+(-1-(p.slip||0)*11),'tort',5,'butt')
   specs(p,d,1-Math.max(0,d*y)*.47)
   R()
  }
  R()
 }
 function noseTip(b){
  return -8*b-46*Math.sin(Math.min(b*1.17,1)*pi/2)
 }
 function ingridHead(p){
  const y=p.yaw,dir=y>0?-1:1,b=Math.abs(y),sway=p.drag
  S(0,0,0,dir,1)
  S(5*b,-106,sway*.7*dir)
  O(9,-29,31.5,31,'gold',-8)
  // Follow the twist of the knot in its own moving frame. Taper both
  // ends of the marks so they read as tufts even in the wider shots.
  if(options.ingridProfile){
   path('M-16 -23Q-18 -48 9 -55Q-14 -45 -16 -23M-8 -29Q-3 -46 15 -47Q-1 -43 -8 -29','#ffe1a77d')
   path('M-6 -9C17 -12 32 -33 25 -49C37 -34 22 -11 -6 -9M13 -9Q34 -19 36 -36Q37 -18 13 -9','#89401e66')
   path('M-15 -39Q-2 -59 17 -54Q-4 -57 -15 -39','#ffe2a785')
   line('M-20 -44Q-15 -58 2 -61','#dba557',.87)
   line('M22 -8Q42 -19 42 -35','#ad682d',.76)
  }
  path('M5 -4 Q-37 -1 -45 39 Q-46 6 -10 -4 Q-40 -5 -57 14 Q-48 -9 -12 -9 Q-32 -19 -32 -37 Q-26 -21 5 -10 Q69 -11 70 27 Q61 4 25 -2 Q64 8 61 43 Q54 10 5 -4Z','gold')
  line('M-3 -7Q9 -8 25 -4','#81502c',1.45)
  R()
  O(4,-63,50,53,'gold')
  if(options.ingridProfile){
   path('M15 -109Q48 -99 51 -68Q44 -97 15 -109M23 -100Q43 -91 46 -76Q39 -92 23 -100','#ffe1a780')
   path('M50 -73Q55 -50 39 -33Q51 -51 50 -73','#85402069')
  }
  if(b<.32&&!options.rigid){
   path('M-42 -61 Q-37 -115 2 -100 Q47 -97 39 -44 L24 -11 Q1 13 -25 -9Z','skin')
   for(const d of [-1,1]){
    O(d*37,-43,10,14,'skin')
    const hoop=new Path2D()
    hoop.ellipse(d*39,-29,3.8,7.3,0,-1.1,3.86)
    line(hoop,'#ffe9bd',2.45)
    S(d*19-b*22,-61)
    lid({...p,look:dir*p.look},d,28,true);R()
   }
   line('M-3 -57l'+(-b*49-2)+' 25 6 -1','#f5b397',1.25)
   S(-b*23,-14,0,dir,1);lips(p,0,0,.92,3*y);R()
   S(0,-95);path('M0 -3Q24 35 33 86Q30 40 9 -7Z','gold');R();R()
   return
  }
  S(-b*13,0)
  // The far lid and nose share one projection. Clip the far eye at
  // the bridge instead of painting a second line over the sclera.
  if(options.contact)options.contact.ingridEyes=c.getTransform().transformPoint({x:-7*b,y:-60}).y
  const farWidth=28-11*b, farX=-7*b-(19-2*b)
  const bridge=farX+19*farWidth/40
  const turn=Math.sin(Math.min(b*1.17,1)*pi/2)
  const tip=noseTip(b)
  if(options.ingridProfile){
   const cheek=-33+9*turn
   complexion('M-39 -83L-17 -98 36 -69 35 -27 13 -4 Q-4 9 -20 -6 L'+
    cheek+' -24Q-38 -36 -37 -65Z',dir)
   path('M'+bridge+' -59L'+tip+' -20L'+cheek+' -24L-7 -31Z','skin')
   const edge=u=>mix(bridge,tip,u)+' '+mix(-59,-20,u)
   const rim=c.createLinearGradient(bridge,-59,tip,-20)
   rim.addColorStop(0,'#ffe2b7')
   rim.addColorStop(.51,'#ffe2b7')
   rim.addColorStop(.87,'#ffe2b700')
   line('M'+edge(.09)+'L'+edge(.87),rim,.74,'butt')
  }else{
   path('M-39 -83L-17 -98 36 -69 35 -27 13 -4 Q-4 9 -20 -6 L-35 -31Z','skin')
   path('M-16 -94L-8 -82 -34 -34 -36 -48Z','skin')
   path('M-34 -73L-7 -74 -3 -31 -39 -29 -40 -59Z','skin')
   const nx=-15-63*b
   path('M-14 -81L'+nx+' -22L-16 -25 8 -58Z','skin')
   if(b>.38)line('M-28 -61L'+(nx+12)+' -34','#ffe2b7',.76)
  }
  O(33+6*b,-42,13.4,16,'skin',26)
  if(options.polish)path('M'+(33+6*b)+' -49q11 -4 6 10q2 -10 -6 -10','#c24e443b')
  for(let j=0;j<(options.polish||dir===1?2:1);j++){
   const h=new Path2D()
   const lag=options.polish?clamp(sway*(1+.36*j)-p.angle*.23,-6,6):0
   h.ellipse(32+6*b+j*8-lag*.24,-25-j*3,options.polish?3.22:3.8,7.3,(-8+2*sway+lag)*rad,-1.1,3.86)
   line(h,'#ffe9bd',options.polish?2:2.45)
  }
  for(const d of [-1,1]){
   const w=d===-1?farWidth:30
   const far=options.ingridProfile&&d===-1
   if(far){
    S()
    c.clip(P('M-80 -95H4V-61L'+bridge+' -59L'+tip+' -20H-80Z'))
   }
   S(-7*b+d*(19-2*b),-60-d*1.2,-2)
   lid({...p,look:dir*p.look},d,w,true);R()
   if(far)R()
  }
  if(options.contact)options.contact.nose=c.getTransform().transformPoint({x:tip,y:-20})
  if(p.drip){
   const {age,bead}=p.drip
   S(tip+3,-21)
   for(const [delay,vx,vy,size] of [[0,-3.6,-1.7,2.1],[1,-2.5,-.4,1.35],[4,-1.9,-1.2,1.7]]){
    const t=age-delay
    if(t<0||t>=9)continue
    S(vx*t,vy*t+.58*t*t,32,1-t*t/85,1-t*t/85)
    O(0,0,size,1.47*size,'#f5c46e')
    O(-.5,-1,.48*size,.58*size,'#fff0c1')
    R()
   }
   if(bead>0){
    S(0,1,16,bead,bead)
    path('M-2 -1Q2 -4 5 -1L3 5C2 10 -4 7 -3 3Z','#e7a54c')
    O(-1,4,1.4,1.9,'#fff0bd')
    R()
   }
   R()
  }
  S(-b*8,-14,0,dir,1)
  if(options.contact)options.contact.mouth=c.getTransform()
  lips(p,0,0,.92,3*y)
  if(p.tongue){
   S(-2,3*p.tongue,12,p.tongue)
   path('M7 0Q-1 -4 -8 2L-15 9C-19 18 -5 21 1 11Z','#812936')
   path('M6 1Q-1 -3 -7 2L-14 9C-17 17 -6 18 0 11Z','#d45255')
   line('M-3 3Q-6 5 -8 9','#a5383e',1.25)
   R()
  }
  R()
  R()
  S(2-b*23,-99,sway*dir)
  path('M-5 -6 Q-74 26 -68 83 Q-53 24 0 2 L38 39 53 34 Q40 -3 -5 -6Z','gold')
  path('M-2 -4 Q17 38 26 106Q28 52 5 -5Z','gold')
  if(options.ingridProfile){
   path('M-13 2Q-53 24 -63 56Q-48 24 -13 2M0 1Q14 31 18 58Q12 30 0 1','#ffe0a37a')
   path('M6 4Q26 23 43 32Q28 21 6 4M-22 12Q-44 27 -53 47Q-41 27 -22 12','#8f421f61')
   path('M6 4Q28 56 26 93Q25 55 6 4','#963e1966')
   path('M-13 -2Q-52 15 -69 51Q-55 16 -13 -2','#dba34c')
  }
  R();R()
 }
 // Painted shoulders are attached to the rib cage. The sleeve follows the
 // angle of each bone and maintains its thickness when it foreshortens.
 // The welt faces camera left. Trace the same opening, including
 // the small snag in the fabric, for the case and the topstitching.
 function pocketEdge({pull=0,part=0}={}){
  return 'Q-44 '+(69.5+10*part-17*pull)+' -67 67'
 }
 function jacketSide(p,d){
  const pocket=d===-1?p.pocket:undefined
  const lift=pocket?.pull||0
  // Local x increases towards the outside shoulder.
  S(0,0,0,d,1)
  path('M7 1L20 -6 47 37 26 38 35 48 10 119Z','#1b2b42')
  path('M12 0L20 -6 45 34 22 35 32 47 12 99Z','jean')
  line('M19 -4L44 34 21 35 32 47 10 106','seam',3.65,'butt')
  line('M20 56L67 51M22 72L18 237','seam',3.15,'butt')
  path('M24 72L59 68 55 102 26 109Z','#334d693b')
  line('M24 71L27 108 54 102 58 69M41 105L38 211','seam',3.05,'butt')
  O(31,63-2*lift,3.55,3.55,'bone');O(53,61-2*lift,3.55,3.55,'bone')
  if(options.polish){
   path('M22 37L43 34 31 39 29 43Z','#1b304683')
   line('M22 6L37 29M25 54l31 -3M30 79l1 20M42 110l-2 23','#eace964f',1,'butt')
   line('M30 76l22 -3','#23324a73',1.6)
  }
  if(lift)path('M25 95L42 '+(95-lift*19)+' 29 103Z','#19344c62')
  S(0,0,0,-1,1)
  const welt='M-22 72'+pocketEdge(pocket)
  if(pocket?.part)line(welt,'#18273c',3.2+pocket.part*4)
  line(welt,'seam',3.4,'butt')
  R();R()
 }
 function body(p){
  const e=p.role==='E'
  options.polish?.perform(p)
  S(p.x,p.y,p.roll)
  if(options.bagInsert&&!e)path('M-74 225H76V262H-74Z','jean')
  path('M-74 238L-76 74 Q-74 20 -53 12L-14 -1 17 -1 53 12 Q76 19 75 84L78 234Z',e?'knit':'jean')
  if(e){
   path('M-41 12 Q-20 66 40 11 L30 4 0 -3Z','shade')
   for(let j=-6;j<=6;j++){
    const a=j*.216
    line('M'+(40*Math.sin(a))+' '+(8+28*Math.cos(a))+'l'+(6*Math.sin(a))+' '+(11*Math.cos(a)),'shade',2.2,'butt')
   }
   for(const d of [-1,1])path('M'+(59*d)+' 63l'+(d*8)+' 54L'+(55*d)+' 156Z','shade')
   if(options.polish){
    line('M-38 15Q-7 61 39 15','#52132573',1.35)
    path('M-58 70Q-48 103 -52 143L-49 90ZM45 89L56 61 51 84Z','#50132865')
   }
   if(p.bag&&options.polish){
    const strap='M-53 14C-24 2 -45 156 '+(-68+p.drag*2)+' 249'
    line(strap,'#735863',11);line(strap,'canvasBlack',9)
   }else if(p.bag)line('M-51 12C-22 8 -45 154 -68 249','bone',10)
  }else{
   path('M-15 -3Q-3 6 18 2L10 195 -9 238Z','ink')
   for(const d of [-1,1])jacketSide(p,d)
   O(27,48,5.75,5.75,'#25314b');O(26,46,5.8,5.8,'#ec4d42')
  }
  const neck=P('M-13 22L'+(-16+p.yaw*13)+' -28L'+(15+p.yaw*13)+' -27L12 21Q0 33 -13 22Z')
  path(neck,'skin')
  if(options.ingridProfile){
   // Cast the jaw into neck space, independent of the jacket roll.
   // Preserve the paper grain through the warm, translucent penumbra.
   S();c.clip(neck)
   const throat=p.swallow||0
   S(p.headX+p.yaw*(e?6:11)+3,p.nod-3-4*throat+(p.jaw||0),p.angle)
   const w=e?40:32
   const bottom=e?16:14
   const shadow='M-'+w+' -32H'+w+'V-9Q6 '+(bottom+11)+' -'+w+' -7Z'
   S(1,2.1);path(shadow,'#7c29301f');R()
   path(shadow,'#862a2d82')
   S(-2,-4);path(shadow,'#6e22264a');R()
   R();R()
  }else path('M-12 -16L14 -9 12 9Q-4 '+(12-5*(p.swallow||0))+' -12 -2Z','#ad493c')
  S(1*p.yaw+p.headX,-3+p.nod,p.angle)
  if(e)emmaHead(p);else ingridHead(p)
  R();R()
  p.free?.forearm?.()
 }
 function bone(a,b,w1,w2,color,fn){
  const dx=b[0]-a[0],dy=b[1]-a[1],h=Math.hypot(dx,dy)
  S(...a,Math.atan2(-dx,dy)/rad)
  path('M-'+w1+' 0Q0 -'+(w1*1.8)+' '+w1+' 0L'+w2+' '+h+' Q0 '+(h+w2*1.6)+' -'+w2+' '+h+'Z',color)
  fn?.(h);R()
 }
 // Burkarna: two spheres intersect in a circle. Project an outward,
 // downward elbow pole onto that circle. Depth absorbs foreshortening
 // even when the wrist passes directly in front of the shoulder.
 function armPose(p,d,wr,back){
  const e=p.role==='E'
  const t=p.roll*rad,lead=p.shoulders?.[d]||[0,0]
  const s=[p.x+56*d*Math.cos(t)-31*Math.sin(t)+lead[0],p.y+31*Math.cos(t)+56*d*Math.sin(t)+lead[1]]
  const upper=96,lower=91
  const dx=wr[0]-s[0],dy=wr[1]-s[1],r=Math.hypot(dx,dy)
  const free=back&&p.free
  const z=(back?free?.depth??37+23*(free?.lift||0):80)*Math.sqrt(Math.max(0,1-(r/(upper+lower))**2))
  const length=Math.hypot(r,z),u=[dx/length,dy/length,z/length]
  const along=(length*length+upper*upper-lower*lower)/(2*length)
  const outside=e?(d===1?.64-.58*(p.underhand||0):.62+.68*(p.atBag||0)):.57+1.01*(p.sip||0)
  const pole=[d*(back?free?.elbowOut??.31-.11*(free?.lift||0):outside),1,-.38]
  const dot=pole.reduce((n,x,i)=>n+x*u[i],0)
  const v=pole.map((x,i)=>x-dot*u[i])
  const h=Math.sqrt(Math.max(0,upper*upper-along*along))/Math.hypot(...v)
  const elbow=s.map((x,i)=>x+u[i]*along+v[i]*h)
  return {s,elbow,z,free,ez:u[2]*along+v[2]*h}
 }
 function fittedSleeve(p,d,wr,back){
  const e=p.role==='E',cloth=e?'knit':'jean',fold=e?'shade':'#283a55'
  const {s,elbow,z,free,ez}=armPose(p,d,wr,back)
  options.joints?.push({role:p.role,d,s,elbow,wr,z,gesture:!!free,ez})
  const yaw=Math.atan2(wr[1]-elbow[1],wr[0]-elbow[0])
  if(hands&&!back)p.handAxis=yaw/rad
  const L=Math.hypot(wr[0]-elbow[0],wr[1]-elbow[1])
  // A cut edge on the inside of the upper arm separates it from the chest.
  S(1.7,1.1);bone(s,elbow,23.5,23,e?'#3c091995':'#14283996');R()
  bone(s,elbow,24,22.7,cloth,len=>{
   S(0,0,0,d,1)
   path('M-21 17L-13 '+(len*.68)+' -21 '+len+'Z',fold)
   if(e)for(let j=-2;j<=2;j++)line('M'+j*7.5+' 21l0 12','shade',1.8,'butt')
   else line('M15 0L17 '+(len-9)+'M-21 29L21 27','seam',2.95,'butt')
   line('M20 -2Q25 6 22 21',e?'#c462454d':'#edc69855',1.35)
   R()
  })
  // A reaching sleeve crosses the jacket while the upper arm remains
  // behind it. Defer just the forearm until the torso has been drawn.
  const forearm=()=>{
   // Cuff ends before the carpus. On a head-on view shorten the weave,
   // leaving the full silhouette at the elbow.
   S(...elbow,yaw/rad-90)
   // The cloth slides independently of the carpus. Extend the knit,
   // keeping the hand, elbow and two bone lengths in their original space.
   const cover=free?.wool?.cover||0
   const end=back&&!free?L:Math.max(4,L-6)+cover,rib=Math.min(19,end*.6)
   const press=free?.press||0, width=1-.18*press
   const edge=P('M-22 0Q-21 -19 -3 -21Q18 -23 22 0L'+17*width+' '+end+'H'+(-17*width)+'Z')
   S(-d*1.6,1);line(edge,e?'#360d1ca6':'#15294188',3.3);R()
   path(edge,cloth)
   S();c.clip(edge)
   path('M-22 -8L-11 0 -18 '+(end*.54)+' -13 '+(end*.29)+' -22 '+end+'Z',fold)
   if(!e)line('M12 -19L11 '+end,'seam',2.7)
   R()
   if(!back||free){
    S(0,end)
    if(options.contact&&(free?.wipe||free?.wet))options.contact.cuff=c.getTransform()
    // A palm turning inward can draw the ribbing up over its heel.
    // Paint it behind the raised edge, with the thumb in front.
    const wool=free?.wool
    if(wool){
     S(0,-cover)
     // Do not reveal the heel of the hand behind the proximal seam.
     if(cover)c.clip(P('M-42 '+(cover-10)+'h84v64h-84Z'))
     wool.palm()
     wool.under?.()
     R()
    }
    S(0,0,0,width,1-.09*press)
    const pull=wool?.pull||0,slide=wool?.slide||0
    // The ribs follow the same quadratic edge as the cuff.
    const peak=x=>pull*(1-(x/18)**2)
    const cuff=P('M-18 1L-19 -'+rib+'Q0 '+(3-rib)+' 19 -'+rib+'L18 1Q'+
     (-slide)+' '+(5+pull*2)+' -18 1Z')
    path(cuff,e?'knit':'seam')
    line('M-18 -'+rib+'Q0 '+(3-rib)+' 18 -'+rib,fold,1.5)
    if(e)for(let i=-2;i<=2;i++){
     const x=i*6.4
     if(pull)line('M'+(x-slide*.5*(1-(x/18)**2))+' '+peak(x)+'Q'+x+' -6 '+(x+i*.34)+' '+(2-rib),fold,1.8,'butt')
     else line('M'+x+' 0l'+i*.34+' '+(2-rib),fold,1.8,'butt')
    }
    else O(11,2-rib/2,2.4,2.4,'bone')
    if(pull)line('M-17 1Q'+(-slide)+' '+(5+pull*2)+' 17 1',fold,3)
    else O(0,1,17.8,3.8,fold)
    if(free?.wet){
     S();c.clip(cuff)
     const turn=wool?.turn||0
     S(-15+9*turn-slide*.52,-8+pull*.94,turn*8,free.wet,free.wet*(1+pull*.023))
     if(options.contact)options.contact.stain=c.getTransform()
     path('M-7 -10L1 -10 3 -8Q10 -10 9 -3L13 -1 11 3 8 3Q6 10 1 8L-4 10Z','#340c24aa')
     path('M-6 -4Q0 -10 4 -5L6 0 2 6 -6 4Z','#310c1f88')
     // A broken, absorbed edge leaves the underlying knit visible.
     path('M-5 5L-7 10 -1 9 0 7 3 8 4 5Z','#350e215e')
     line('M-2 -3l1 3M2 3l.4 1.2','#bd6554',.83)
     line('M4 -7l1 8','#240d1f87',1.2)
     R();R()
    }
    R()
    if(free){S(0,-cover);free.draw(L,yaw/rad-90);R()}
    else if(p.insert)p.cuff=yaw
    else if(p.seat){
     p.cuff=yaw
     // Retract the round cap behind the cuff as the wrist turns in.
     const inset=10*p.seat
     if(!p.exchange)line('M0 '+inset+'V10','skin',17)
    }else line('M0 0V10','skin',17)
    R()
   }
   R()
  }
  if(free?.overJacket)free.forearm=forearm
  else forearm()
 }
 function sleeve(p,d,wr,bend,back=false){
  if(options.rigid&&p.role!=='V')return fittedSleeve(p,d,wr,back)
  const e=p.role==='E',v=p.role==='V',fab=e?'knit':v?'navy':'jean',under=e?'shade':v?'#111932':'#2b3d59'
  const w=v?35:24
  const angle=p.roll*rad
  const s=[p.x+(v?86:57)*d*Math.cos(angle)-31*Math.sin(angle),p.y+31+(v?86:57)*d*Math.sin(angle)]
  const vx=wr[0]-s[0],vy=wr[1]-s[1],r=Math.max(.001,Math.hypot(vx,vy)),u=vx/r,z=vy/r

  const bendUp=clamp((-vy+15)/118,0,1)
  let el=[s[0]+d*(18+22*bendUp)+vx*(.22+.26*ease(58,157,r)),s[1]+(v?103:86)+vy*.11-bendUp*55]
  if(p.reach&&d<0){
   el[0]+=p.reach*19
   el[1]-=p.reach*11
  }
  if(v)el=[p.x-83+vx*.34,p.y+138+vy*.07]
  if(vx*d>102)el[1]-=ease(102,202,vx*d)*45
  if(back)el=[s[0]+d*31,s[1]+Math.min(96,vy*.56)]
  bone(s,el,w,w*.96,fab,len=>{
   if(e)for(let j=-2;j<3;j++)line('M'+j*8+' 24l0 13','shade',2,'butt')
   if(!e&&!v)line('M'+(d*14)+' 1L'+(d*17)+' '+(len-5)+'M-21 26H21','seam',2.8,'butt')
   path('M-19 '+(len*.44)+' L-12 '+(len-8)+'L13 '+(len+2)+'L-18 '+(len+4)+'Z',under)
  })
  O(...el,w*.96,w*.96,fab)
  if(back){bone(el,wr,w*.98,w*.88,fab);return}
  const a=Math.atan2(wr[1]-el[1],wr[0]-el[0])
  const end=[wr[0]-Math.cos(a)*6,wr[1]-Math.sin(a)*6]
  if(options.finish&&e&&d<0){
   S(.6,2.1);bone(el,end,w,w*.81,'#43121f87');R()
  }
  bone(el,end,w*.99,w*.8,fab,len=>{
   if(!e&&!v)line('M-14 3L-10 '+len,'seam',2.9)
   path('M-19 1L-12 16L-20 28Z',under)
   c.fillStyle=mat[e?'knit':v?'navy':'seam'];c.fillRect(-w*.86,len-13,w*1.72,24)
   if(e)for(let j=-2;j<=2;j++)line('M'+j*6.6+' '+(len-10)+'v18','shade',2,'butt')
   if(e&&p.wet&&d===1)O(-3,len-4,14,9,'#330e1f99',-14)
   if(v)line('M-30 '+(len-14)+'h60','#0d1730',4,'butt')
  })
 }

 // Printed in cylinder space. Keep the seal and type above the grip,
 // and the brass medals below it, even in the opening insert.
 function slots(){
  path('M-21 -2H21V81H-21Z','#104734')
  path('M-14 -1L-16 13V75L-13 80H11L14 74V12L12 0Z','#1d644c')
  path('M-6 2L-10 13V78H-3L-2 2Z','#a8ca921c')
  path('M-19 0H19V3Q0 8 -19 3Z','#abb6b3')
  for(const y of [6,69]){
   line('M-19 '+y+'q19 5 38 0','#d3ac69',.93)
   line('M-19 '+(y+1.6)+'q19 5 38 0','#aa3833',.78)
  }
  const arch='M-15 29Q-15 12 0 12Q15 12 15 29V49Q15 66 0 67Q-15 66 -15 49Z'
  line(arch,'#f8eaca',1.14)
  path(arch,'#d7b87e')
  path('M-11.6 29Q-11 17 0 17Q12 17 11.6 29V49Q11 61 0 61Q-11 61 -11.6 49Z','#186448')
  O(0,15,7,7,'#c93631');O(0,15,5.1,5.2,'#792629')
  path('M-4 18V15L-1 14V12L0 10 1.3 12V14L4 15V18Z','#e35837')
  line('M0 13V18M-4 16H4','#56242a',.6)
  S(0,32,0,.79,1.22)
  c.textAlign='center';c.font='900 11px Georgia, serif'
  c.fillStyle='#203528';c.fillText('SLOTS',.45,.65,37)
  c.fillStyle='#fff0ce';c.fillText('SLOTS',0,0,37);R()
  c.textAlign='center';c.font='bold 5px Georgia, serif';c.fillStyle='#f9e8c1';c.fillText('PILSNER',0,38,22)
  for(const j of [-1,1])O(j*5,54,2.7,2.8,'#edd9a9')
  O(0,54,4.2,4.2,'#dbbb82');O(0,54,3.5,3.5,'#352623')
  line('M-1.6 54H1.5','#e9c384',1)
  path('M-20 1V75L-14 80V2ZM14 2V80L20 74V1Z','#20132732')
  path('M-20 72Q0 77 20 72V81H-20Z','#a4a8a6')
  line('M-18 74Q0 80 18 74','#e5dac6',1.24)
 }
 function can(x,y,a=0,open=true,facing=1,lidScale=1){
  // Origin at the centre of the top rim so a sip can rotate about the lips.
  S(x,y,a)
  const shape=P(options.rigid?'M-16 0L-19 13V72 Q-19 80 0 80 Q19 80 19 72V13L16 0Z':'M-16 0L-19 9V72 Q-19 80 0 80 Q19 80 19 72V9L16 0Z')
  path(shape,'bone')
  S();c.clip(shape)
  if(options.label==='SLOTS')slots()
  else{
   path('M-22 35L23 10V36L-22 61Z','scarlet')
   if(options.clock!==undefined){
    S(-.5,35,-29)
    c.textAlign='center';c.font=options.label?'bold 9px Georgia':'bold 6px Georgia';c.fillStyle='#ffebba';c.fillText(options.label||'Mariestads',0,-2,34);R()
   }
   path('M-21 6 Q-9 10 20 6V-2H-20Z','metal')
   path('M-20 1V75L-14 80V2Z','#77422e23')
   line('M-18 74Q0 81 18 74','#b6a08b',2.2)
  }
  R()
  if(options.contact&&facing===1)options.contact.redCan=c.getTransform()
  if(options.contact&&facing===-1)options.contact.can=c.getTransform()
  c.scale(1,lidScale)
  if(options.contact&&facing===-1)options.contact.rim=c.getTransform()
  O(0,0,16.9,4.7,'#ebdbbe');O(0,0,15,3.54,'metal')
  if(!facing){R();return}
  c.scale(facing,1)
  if(open)O(-6,.4,6,2.1,'ink')
  line(open?'M-3 -1L4 -5Q12 -5 9 -2L5 0Z':'M-4 0Q-1 -3 8 -1L10 1H-4Z','#e7d8c6',1.8)
  R()
 }
 // Fingers fan from their own knuckle origins. A fist shortens the final
 // phalanges. The index leads on a point and the little finger trails release.
 function hand(x,y,d,a=0,span=1,pose='open',scale=1){
  S(x,y,a,scale*d,scale)
  if(hands){
   hands.free(span,pose,pose==='open'?'palm':'back')
   R();return
  }
  path('M-7 -10L13 -15Q27 -17 29 -6L27 10Q19 17 -8 11Z','skin')
  for(let j=3;j>=0;j--){
   const pointing=pose==='index'&&j===0||pose==='two'&&j<2
   const spread=pointing?.97:pose==='index'||pose==='two'||pose==='thumb'?0:clamp(span*(1+j*.085)-.06*j,0,1)
   const len=[23,26,23,17][j]*spread+5
   const baseY=-10.4+j*7.02
   S(21,baseY,spread*(pose==='two'?(j?3:-4):pose==='flat'?0:[-20,-4,10,26][j]))
   const yTip=(1-spread)*3
   line('M-2 0L'+len*.53+' 0L'+len+' '+yTip,'skin',7.9)
   if(j&&spread<.72)line('M4 3.2L'+(len-2)+' 3.2','#ac493d',.94)
   R()
  }
  S(7,-8,pose==='thumb'?-108:-22-43*span)
  line('M-2 0Q10 -3 18 0','skin',9.4);R();R()
 }
 function wrist(o,d){
  const [x,y,a,grip]=o
  S(x,y,a)

  R()
  let offset=24+(1-grip)*32
  return [x-d*offset*Math.cos(a*rad)-45*Math.sin(a*rad),y+45*Math.cos(a*rad)-d*offset*Math.sin(a*rad)]
 }
 // The grip is authored in lid space. Neither wrist rotation nor
 // staggered finger closure can move the beer. o[4] is the grip height.
 function grip(p,d,o,dir,order){
  const [x,y,a,k,level=45,aperture=0]=o
  const off=27+aperture,t=a*rad
  const wr=[x-dir*off*Math.cos(t)-level*Math.sin(t),y+level*Math.cos(t)-dir*off*Math.sin(t)]
  if(order!=='front'){
   sleeve(p,d,wr,-d)
   S(...wr,a,dir,1)
   if(hands)hands.grip(p,dir,dir*((p.cuff??t)-t)/rad,options.clock,true)
   else{
    if(!p.insert&&!p.seat)path('M-6 -7Q4 -16 17 -12L26 -4 16 11 -6 9Z','skin')
    const thumb=p.spread||0
    line('M2 -5Q6 -16 13 -17L'+(21+k*5+4*thumb)+' '+(-23+6*k-4*thumb),'skin',8.6)
   }
   R()
  }
  if(order==='back')return
  S(...wr,a,dir,1)
  if(options.contact&&p.role==='E')options.contact.redGrip=c.getTransform()
  if(options.contact&&p.role==='I')options.contact.hand=c.getTransform()
  if(hands){
   hands.grip(p,dir,dir*((p.cuff??t)-t)/rad,options.clock,false)
   R();return
  }
  // Close-up replacement. One continuous silhouette like the painted
  // knuckles in 04-vakten. Compression starts at the index.
  if(p.insert){
   const pressure=p.squeeze,theta=p.cuff-t
   const u=dir*Math.cos(theta),v=Math.sin(theta)
   const root=w=>[-6*u-w*v,-6*v+w*u].join(' ')
   const fingers=[34,36,33,29].map((x,i)=>x-pressure*[1.4,1.8,1.1,.4][i]+(dir<0?.45*i:0))
   const [q,m,g,l]=fingers
   // The wrist terminates on the actual cuff seam, including its roll.
   const outline='M'+root(-9)+'L6 -14 14 -16 '+(q-3)+' -16Q'+(q+2)+' -16 '+q+' -8'+
    'Q'+(m+2)+' -7 '+m+' -.5Q'+(g+3)+' 4 '+g+' 7L'+(l+1)+' 7.5Q'+(l+2)+' 14 '+(l-2)+' 14L10 15 '+root(9)+'Z'
   path(outline,'skin')
   for(const [j,end] of fingers.slice(0,3).entries()){
    const y=-8+7.5*j
    line('M'+(14+1.3*j)+' '+(y+1-pressure*.7)+'Q24 '+(y-.7*pressure)+' '+(end-5)+' '+y+'l5 '+(.55-pressure*.94),'#913333',1.14,'butt')
   }
   R();return
  }
  if(p.seat){
   // Connect the heel to the actual edge of the turned sleeve. The root
   // of the palm is in cuff space, the pads remain in lid space.
   const theta=p.cuff-t,u=dir*Math.cos(theta),v=Math.sin(theta)
   const root=w=>[mix(-6,-6*u-w*v,p.seat),mix(w,-6*v+w*u,p.seat)]+' '
   const load=p.pressure*p.seat
   const [q,m,g,l]=[33,35,32,27].map((x,i)=>x-load*[.75,1,1.55,.5][i])
   const last=l-2.2*p.littleFinger
   // An undefined tip silently truncates the canvas path at the ring finger.
   if(options.contact&&!Number.isFinite(last))throw Error('Ogiltigt lillfinger '+p.role+' på ruta '+options.clock)
   const hinge=w=>[mix(-6,-8*u-w*v,p.seat),mix(w,-8*v+w*u,p.seat)]+' '
   if(p.exchange){
    // When the palm turns back on the cuff the usual heel winds inside
    // out. Join the wrist to the metacarpals before drawing the pads.
    const ball=(x,y,r)=>O(x,y,r,r,'skin')
    const cx=-7*u,cy=-7*v
    line('M'+cx+' '+cy+'Q-1 0 11 -1','skin',17)
    ball(3,0,9)
    path('M-3 -5Q0 -13 12 -16L18 -12 18 12 10 15Q0 14 -3 5Z','skin')
    for(let j=3;j>=0;j--){
     const release=p.spread,fan=release*[-13,-3,6,14][j]
     const tip=[q,m,g,last][j]-10+release*(2-j)
     S(10,-11.6+7.7*j,fan)
     line('M-1 0Q8 -.6 '+(tip-5)+' 0l5 '+(.5+release),'skin',8.4)
     if(j<3)line('M4 3.5Q11 3.1 '+tip+' '+(3.9+release),'#a3423a',1)
     R()
    }
    R();return
   }
   if(p.spread>0){
    // Keep four separate, jointed fingers through the catch. Their
    // pads arrive index first, with a delayed flex at the last joint.
    path('M'+root(-8.5)+'Q2 -12 12 -15L19 -13 19 13 12 15Q6 12 '+root(8.5)+'Q'+hinge(0)+root(-8.5)+'Z','skin')
    for(let j=3;j>=0;j--){
     const close=1-p.spread
     const open=1-ease(.09*j,.68+.095*j,close)
     const hook=ease(.13+.09*j,.72+.09*j,close)
     const w=[q,m,g,last][j]-10+open*[2,3,3,2][j]
     const bend=open*(2.2-j*.55)-1.75*(1-hook)*close
     S(10,-11.8+7.8*j,open*[-16,-6,5,14][j])
     line('M-1 0L'+(w-7)+' 0q4 0 7 '+bend,'skin',8.2)
     if(j<3)line('M5 3.8L'+(w-7)+' 3.65l7 '+bend,'#a3423a',1.01)
     R()
    }
    R();return
   }
   const y=-15.6-load*.7
   path('M'+root(-8.5)+'Q2 -11 10 '+y+'L'+(q-.3)+' '+(y-.7)+
    'Q'+(q+7)+' -14 '+(q+1.6)+' -8Q'+(m+7)+' -4 '+(m+1.2)+' .1'+
    'Q'+(g+7)+' 4 '+(g+.6)+' 7.6L'+(last+2.6)+' 8Q'+(last+6)+' 15 '+(last-1)+' 15.2'+
    'L12 15.5Q6 12 '+root(8.5)+'Q'+hinge(0)+root(-8.5)+'Z','skin')
   for(const [j,end] of [q,m,g].entries()){
    const y=-7.6+j*7.7
    line('M'+(15+j*.65)+' '+(y+.5-load*.7)+'Q22 '+(y-load*.85)+' '+(end-4)+' '+(y-.3)+'l5 '+(.48-load*.96),'#a3423a',1.01,'round')
   }
   R();return
  }
  path('M-6 -7Q1 -14 11 -15L21 -12 18 11Q9 16 -6 8Z','skin')
  for(let j=3;j>=0;j--){
   const curl=ease(.07*j,.76+.07*j,k),fan=(1-curl)*(-15+j*9)
   S(10,-11.3+j*7.5,fan)
   const tip=[26,28,25,20][j]-curl*3,drop=1-curl*2+j*.28
   const finger='M-1 0Q7 -1 13 0L'+tip+' '+drop
   line(finger,'skin',8.65)
   if(j<3)line('M6 3.45Q13 3.5 '+(tip+.5)+' '+(drop+3.45),'#a3423a',1.05)

   R()
  }
  if(k>.82)line('M2 -8L7 -13 11 -14','#c461505c',.85)
  R()
 }
 function hold(p,d,o,dir,order='both'){
  if(options.polish?.late&&!p.insert){
   p.seat=1;p.littleFinger??=.28;p.pressure??=.23
   p.spread=1-o[3]
  }
  if(options.rigid)return grip(p,d,o,dir,order)
  const [x,y,a,k]=o,wr=wrist(o,dir)
  if(order!=='front'){
   sleeve(p,d,wr,-d)
   S(...wr,a,dir,1);line('M-7 0L19 -3','skin',18);line('M4 -2Q7 -16 21 -20','skin',8);R()
  }
  if(order==='back')return
  S(...wr,a,dir,1)
  path('M-6 -9L9 -16 19 -13 19 10 -6 11Z','skin')
  for(let j=3;j>=0;j--){
   const curl=clamp(k*1.35-j*.11,0,1)
   S(9,-12+j*7.6,(-22+12*j)*(1-curl))
   line('M0 0L'+(25-j*1.2)+' '+(j*.13-1),'skin',8.6)
   if(j<3)line('M8 3.8L'+(25-j*1.2)+' 3.5','#a13a36',1.24)
   R()
  }
  R()
 }
 function drink(p,d,o,dir,open=true){
  hold(p,d,o,dir,'back');can(...o.slice(0,3),open);hold(p,d,o,dir,'front')
 }
 function gesture(p,d,m,pose='open',dir=d){
  let [x,y,a,spread]=m
  sleeve(p,d,[x,y],-d);hand(x,y,dir,a,spread,pose)
 }
 // Body keys: time, root x/y, spine inclination, skull pitch, yaw,
 // fixation, vertical gaze and lid tension. The delayed sample drives loose hair.
 function pose(t,role,keys,blinks,baseX,baseY,breathing){
  const f=t.f,p=expression(t,role)
  // Set Emma's standing height before solving the arms. Props stay in set coordinates.
  if(role==='E')baseY+=options.polish?.emmaDrop||0
  let [x,y,roll,angle,yaw,look,down,brow]=track(f,keys)
  const prev=track(f-3,keys)
  const breath=breathing??Math.sin((f+(role==='E'?47:1))*.076)
  const stress=t.v?.who===role?.64:.23
  const mx=clamp((x-prev[0])*.13,-2,2)
  return {...p,x:baseX+x,y:baseY+y+breath*1.09,role,roll:roll+breath*.29,angle:angle+p.angle*stress,
   yaw,look,down,brow,headX:yaw*3+mx,nod:p.nod*.86+Math.abs(yaw-prev[4])*4,
   drag:clamp((prev[3]-angle)*.42+(prev[0]-x)*.21,-7,7),
   bag:role==='E'&&f<3331,blink:blink(f,...blinks)}
 }
 function back(p,d){sleeve(p,d,p.free?.wrist||[p.x+d*93,p.y+201],-d,true)}
 function passive(p,d){
  const w=[p.x+d*72,p.y+204];sleeve(p,d,w,-d,true)
 }
 function wall(f){
  f=options.clock??f
  c.drawImage(actors.bg,0,0,640,options.bagInsert?430:360)
  if(options.concert!==false)corridor.stageLight(c,f)
 }
 function transfer(t,reverse){
  const f=t.f,u=reverse?f-3630:f-248
  let a=pose(t,'E',[[f-u,0,0,-2,-4,.71,.83,0,1],[f-u+14,-3,-5,-3,-7,.81,.62,-.3,1],[f-u+25,3,1,1,4,.65,.76,0,1],[f-u+40,0,0,0,0,.62,.45,.9,2],[f-u+53,6,3,3,5,.65,.46,.91,1],[f-u+61,9,2,4,0,.74,.87,0,2],[f-u+74,13,0,6,-3,.82,.86,0,1],[f-u+88,1,3,1,0,.64,.59,.9,0]],[272,316,3650],196,194)
  let b=pose(t,'I',[[f-u,0,0,2,-1,-.72,-.63,0,0],[f-u+30,0,0,1,1,-.75,-.79,0,0],[f-u+48,1,-3,3,-4,-.54,-.48,.8,0],[f-u+57,1,1,2,-2,-.55,-.56,.94,0],[f-u+70,-9,4,-4,-2,-.71,-.51,1,-3],[f-u+87,-3,1,-1,2,-.71,-.72,.52,-1]],[297,331,3640],461,172)
  const k=reverse?K(u,[-6,88,11,82,21,73,28,69,37,53,48,29,59,19]):u
  const [x,y,r]=track(k,[[0,282,260,3],[16,282,245,0],[31,279,267,3],[47,276,258,1],[54,271,270,-6],[65,313,221,4],[71,334,220,4],[75,338,224,1],[83,388,235,-4],[88,406,249,-2]])
  let ge=1-ease(73,80,k),gi=ease(62,71,k)
  let eo=[x-Math.max(0,k-76)*9,y+ease(76,88,k)*30,r,ge]
  let io=[x+Math.max(0,63-k)*1.18,y+47*(1-ease(52,68,k)),r,gi]
  if(k<64){const j=ease(51,64,k);io=[mix(337,io[0],j),mix((options.v4&&!reverse?253:300)+3*Math.sin(f/18),io[1],j),mix(-11,r,j),gi]}
  eo[1]+=14*ease(52,65,k)
  io[1]-=15*(1-ease(77,88,k))
  layer("I");back(b,1);body(b);layer("E");body(a)
  drink(a,-1,[175+2*Math.sin(u/14),267-10*beat(u,25,33,45,59),-4,1],1,reverse)
  hold(a,1,eo,1,'back')
  layer("I");hold(b,-1,io,-1,'back')
  layer("prop");can(x,y,r,reverse)
  layer("E");hold(a,1,eo,1,'front');layer("I");hold(b,-1,io,-1,'front')
 }
 // Acting maps are aligned to the recorded syllables, in absolute frames.
// x, y, spine, head, yaw, eye direction, down, eyelid slope
const politicsE=[
 [381,-6,3,-2,3,.6,.7,.5,1],[392,0,-4,1,-3,.72,.69,0,-3],[405,4,0,2,2,.75,.9,0,-2],[417,0,-1,1,1,.6,-.5,.4,0],
 [430,-7,4,-3,6,.12,-.66,.98,1],[449,0,1,-1,0,.29,.15,.8,4],[457,2,1,0,0,.4,.82,0,4],[465,9,-2,4,-6,.72,.94,0,2],
 [480,1,0,0,1,.59,.9,0,1],[498,5,4,2,4,.9,.9,.2,-4],[515,0,0,-1,-3,.56,.14,-1,1],[532,-4,-4,-3,-5,.28,-.45,-1,-4],
 [546,3,1,1,3,.46,.54,-.6,0],[562,7,-4,2,0,.81,.94,-.4,4],[576,-2,-1,-2,-6,.66,.54,-.8,5],[591,-1,2,-1,3,.73,.77,-.2,2],
 [604,7,-5,4,-4,.71,.86,0,1],[618,4,1,2,2,.7,.7,.1,-3],[644,3,3,2,3,.7,.7,.1,0],[663,-5,0,-2,-3,.62,.9,.25,-2],
 [684,-8,0,-4,-4,.54,.73,.74,2],[694,-12,2,-5,-3,.52,.73,.6,3],[707,7,-4,5,0,.68,.77,-.2,-4],[716,2,1,2,5,.64,.56,.15,1],
 [729,-4,-2,-3,-4,.5,.5,.1,0],[744,4,1,2,2,.77,.89,0,2],[753,-1,0,-1,-2,.54,.65,0,2],[769,10,0,4,4,.83,.94,0,-6],
 [781,5,2,1,3,.7,.9,0,2],[790,0,-2,0,-5,.56,.39,-.4,3],[806,9,1,5,2,.87,.94,.33,-4],[826,4,3,0,1,.64,.82,.16,0],
 [846,-5,7,-2,4,.43,-.4,1,3],[862,-7,9,-3,7,.21,-.3,1,3],[871,-6,8,-2,6,.28,.7,.4,3],[885,0,6,2,-2,.65,.91,0,3],[907,2,4,1,0,.6,.88,0,2],
 [941,-3,0,-3,-1,.49,.59,.42,0],[961,-4,2,-3,3,.33,-.55,.91,-1],[981,-4,2,-3,3,.23,-.52,.98,0],[1002,-6,1,-2,2,.41,.69,.22,1],[1024,-4,3,-1,2,.51,.73,.31,0],
 [1041,1,-4,1,-5,.65,.81,-.4,0],[1064,9,0,3,3,.87,.95,.1,-4],[1087,4,-2,2,0,.56,.72,-.3,0],[1101,0,1,0,3,.43,.16,.3,1],
 [1127,14,2,6,1,.87,.97,0,-6],[1141,8,1,2,-1,.81,.94,0,-2],[1154,2,3,1,2,.57,-.27,.64,0],
 [1166,9,-1,3,-2,.82,.92,0,1],[1183,11,-4,4,-3,.77,.92,-.4,1],[1205,5,1,1,3,.58,.82,.08,0],[1222,3,3,0,1,.52,.7,.3,1],[1238,-3,3,-1,3,.42,.45,.6,1],
 [1252,6,-3,3,-4,.69,.85,.05,4],[1267,4,1,2,0,.64,.87,.05,2],[1275,1,3,0,1,.38,-.2,.3,0],[1292,-1,6,-1,4,.2,-.37,.8,3],
 [1309,-4,4,-1,1,.28,.52,.42,4],[1328,3,1,2,-3,.58,.88,.14,4],[1344,0,2,1,0,.64,.8,.2,0],
 [1509,2,0,1,-1,.67,.85,0,0],[1522,12,-2,5,-4,.91,.94,0,-4],[1538,4,4,3,4,.78,.9,0,-5],[1556,11,0,4,-4,.87,.88,0,-5],[1575,1,4,0,2,.59,.67,.34,1],
 [1586,-5,4,-3,3,.5,-.3,.73,1],[1598,-6,0,-2,-3,.68,.57,.13,2],[1620,-10,-4,-5,-10,.75,.72,-.2,1],[1636,-6,0,-2,-4,.66,.68,0,0]]
const politicsI=[
 [381,0,1,1,0,-.7,-.82,.3,0],[401,3,1,2,1,-.58,-.52,.93,0],[414,4,-2,2,5,-.73,-.42,1,-2],[441,7,-3,4,7,-.75,-.72,.35,1],[465,4,-1,1,0,-.76,-.8,.55,2],
 [510,-1,1,-1,-2,-.84,-.81,.47,0],[543,1,2,1,-2,-.65,-.84,.5,0],[562,1,2,1,1,-.59,-.76,.72,0],[573,2,1,2,1,-.6,.24,-.56,-4],
 [589,4,-1,3,3,-.48,.31,-.34,-3],[607,0,1,0,0,-.68,-.8,.5,0],[626,-5,0,-2,-2,-.78,-.89,.44,0],[639,-1,4,-1,-4,-.54,-.69,.75,0],
 [657,-7,-1,-4,1,-.82,-.79,.21,-2],[672,-3,3,-1,-5,-.79,-.67,.67,-4],[678,-1,2,1,-1,-.74,-.62,.92,-4],[687,-13,17,-6,-10,-.62,-.54,1,-9],
 [694,-9,13,-5,-8,-.52,-.65,1,-4],[705,3,-1,3,4,-.58,-.68,.54,0],[724,0,1,0,1,-.75,-.8,.52,1],
 [762,2,1,1,1,-.72,-.83,.56,1],[783,6,-2,3,5,-.58,-.79,.47,0],[843,1,3,-1,-2,-.78,-.9,.8,1],[887,-6,4,-3,-1,-.86,-.89,.46,0],
 [906,-1,2,0,2,-.71,-.78,.53,1],[926,-4,-2,-2,2,-.76,-.82,.68,2],[943,0,1,1,-2,-.52,-.3,.28,0],[969,-3,-1,-2,2,-.64,-.8,.27,1],
 [989,-10,1,-4,-2,-.82,-.8,.33,-3],[1004,-6,0,-3,3,-.79,-.73,.32,-1],[1024,-3,4,-1,-4,-.65,-.84,.54,2],[1044,1,1,0,0,-.62,-.69,.45,1],
 [1064,7,0,4,2,-.44,-.92,.4,1],[1091,4,1,1,1,-.7,-.81,.73,0],[1129,6,-1,3,5,-.67,-.9,.6,1],[1158,-2,3,0,-1,-.76,-.9,.8,0],
 [1192,0,2,0,0,-.7,-.81,.5,0],[1261,-4,2,-2,-2,-.81,-.95,.49,0],[1304,-4,2,-2,-2,-.82,-.8,.63,0],[1339,0,0,0,0,-.72,-.7,.5,0],
 [1509,0,0,0,0,-.6,-.7,.6,0],[1528,6,-1,3,3,-.5,-.8,.41,0],[1564,2,2,1,-1,-.77,-.83,.61,1],[1583,-1,3,-1,-4,-.82,-.86,.39,0],
 [1592,4,-2,2,2,-.56,-.39,-.25,2],[1610,2,2,0,-2,-.74,-.73,.45,2],[1628,-1,1,0,-1,-.79,-.82,.46,0]]
 function sip(p,o,u){
  const ang=(p.angle+p.roll)*rad
  const dx=p.role==='E'?p.yaw*38:p.yaw*24,dy=-19+p.nod
  const x=p.x+dx*Math.cos(ang)-dy*Math.sin(ang),y=p.y+dx*Math.sin(ang)+dy*Math.cos(ang)
  const r=Math.sin(pi*u)
  return [mix(o[0],x,u)+27*r,mix(o[1],y,u)-10*r,mix(o[2],p.role==='E'?30:33,u*u),1]
 }
 function talk(t){
  const f=t.f
  const a=pose(t,'E',politicsE,[419,508,578,697,771,839,905,963,1026,1100,1154,1210,1270,1320,1532,1582,1614],211,202)
  const b=pose(t,'I',politicsI,[391,443,526,602,681,696,769,863,918,973,1053,1141,1207,1300,1541,1590,1627],454,178)
  b.smile=4*beat(f,1587,1601,1628,1636)
  const z=track(f,[[381,166,265,-5],[412,180,251,2],[434,175,269,0],[466,176,253,-3],[529,185,263,3],[575,174,225,-9],[593,179,241,-1],[612,168,237,0],[627,172,267,0],[694,161,256,-4],[714,185,275,2],[749,168,260,-5],[789,173,255,1],[818,192,244,3],[848,188,270,2],[889,188,276,2],[963,180,258,-2],[1028,175,268,-4],[1063,150,225,-11],[1099,173,246,-5],[1125,177,225,-4],[1148,176,270,-1],[1178,172,246,-7],[1222,174,266,3],[1248,189,238,-4],[1270,182,251,3],[1329,188,269,-4],[1508,174,265,-2],[1522,161,234,-12],[1575,173,258,-3],[1586,174,270,-3]])
  const left=sip(a,z,beat(f,1586,1603,1627,1640))
  const right=sip(b,[448+5*Math.sin(f/31),271-24*beat(f,968,986,1023,1044),-3],beat(f,394,414,443,463))
  const g=track(f,[
   [381,286,328,-21,.48],[392,308,242,-43,.92],[403,302,235,-56,.76],[416,296,278,-17,.5],[426,300,256,-32,.96],[442,314,240,-19,.98],[454,291,232,-43,.72],[466,315,212,-17,1],[482,286,302,-14,.3],
   [496,310,268,-24,.72],[517,309,246,-43,.92],[534,323,235,-32,.8],[547,305,268,-12,.59],[566,316,237,-21,.98],[578,307,216,-52,.82],[590,322,221,-38,.8],[604,309,205,-54,.96],[622,300,288,-23,.45],[637,288,337,-16,.3],
   [691,289,337,-23,.39],[703,277,231,-83,.4],[711,261,223,-111,.58],[722,261,226,-104,.58],[734,278,223,-72,.83],[749,268,236,-97,.82],[767,318,235,-23,.94],[777,303,262,-17,.7],[790,322,212,-42,.86],[807,338,231,-17,1],[830,303,278,-21,.55],[860,283,304,-33,.47],[887,299,287,-25,.58],[915,271,365,3,.18],
   [1028,277,350,-9,.35],[1047,317,239,-28,.96],[1062,334,223,-19,.99],[1082,311,257,-12,.7],[1099,291,252,-58,.65],[1123,325,192,-42,1],[1144,311,275,-24,.52],[1159,292,302,-26,.6],
   [1179,308,216,-52,.8],[1195,335,232,-35,.92],[1221,307,278,-25,.76],[1237,303,271,-31,.49],[1248,314,219,-47,.94],[1261,318,241,-34,.94],[1283,313,259,-22,.69],[1298,304,266,-23,.75],[1311,295,276,-27,.58],[1324,313,231,-21,.92],[1341,290,300,-25,.31],
   [1509,293,287,-24,.47],[1520,312,225,-51,.96],[1532,298,252,-44,.66],[1552,322,214,-22,.89],[1568,308,272,-24,.61],[1580,295,358,4,.38]])
  const finger=beat(f,673,684,693,705)
  const ask=beat(f,925,948,1027,1049)
  layer("I");if(finger>.05){
   if(finger>.78){b.amt=0}
   const x=b.x-22,y=b.y-12
   body(b);drink(b,-1,[406,278,3,1],1)
   const m=[mix(515,x+22,finger),mix(385,y+38,finger),56,finger]
   if(finger>.78)O(x,y,10,9,'ink')
   gesture(b,1,m,'two',-1)
  }else{
   if(!ask)back(b,1)
   body(b);drink(b,-1,right,1)
   if(ask)gesture(b,1,[539+18*ask,378-ask*(118+23*beat(f,971,988,1004,1027)),3-ask*23,ask*.91])
  }
  layer("E");body(a);drink(a,-1,left,1)
  gesture(a,1,g,f>=701&&f<756?'index':f>562&&f<611?'two':'open')
 }

 function guardHead(p){
  const y=p.yaw,dir=y<0?-1:1,b=Math.abs(y)
  S(0,0,0,dir,1)
  complexion('M-51 26L-47 -50 Q-46 -88 -6 -91 Q31 -96 46 -63 L53 16Z',dir)
  S(-b*5,-1,0,1+b*.14,1)
  path('M-46 -10L-46 -52Q-42 -86 -8 -88L-18 -81 1 -84 -17 -76 7 -80 -12 -70 4 -73 -19 -63 -13 -64 -24 -54 -27 -22L-39 -10Z','ink')
  R()
  if(b<.6&&options.polish){
   const k=1-ease(.26,.6,b)
   S(48,0,0,k,1);path('M-27 -85Q1 -75 3 -46L3 -15 -6 -16 -8 -55Z','ink');O(0,-24,8,12,'skin');R()
  }else if(b<.6){
   S(18*b,1,0,-1+b*.7,1)
   path('M-45 -8L-43 -54Q-36 -79 -12 -85L-26 -63 -22 -64 -32 -51 -33 -14Z','ink')
   R()
   O(47,-24,8*(1-b),12,'skin')
  }
  O(-46+b*17,-26,11,13,'skin')
  const front=3+43*b
  path('M'+(front-6)+' -50L'+(front+9+15*b)+' -21H'+(front-6)+'Z','skin')
  const width=28-9*b
  S(front-4,-44,3*b,1,1)
  line('M-'+width+' -7H'+(width-6*b),'ink',6,'butt')
  for(let d of [-1,1]){
   const k=d===1?1-ease(.53,.94,b):1
   if(k<=.04)continue
   S(d*width*.5,0,0,k,1)
   line('M-'+(width*.48)+' 1h'+width*.94,'ink',2.55,'butt')
   if(p.blink<.95)O((width*.24)*dir*p.look,2.4+p.down*2,2.1,3.5*(1-p.blink),'ink')
   R()
  }
  R()
  if(options.polish){
   path('M'+(front+1)+' -33l'+(6+10*b)+' 12h-14Z','#aa423729')
   line('M'+(front-4)+' -19l'+(7+5*b)+' 0','#9e343355',1)
  }
  lips(p,front-3,-8,options.polish?1.12:1.34,1*b)
  R()
 }
 function guard(p,point,step){
  options.polish?.perform(p)
  const yaw=p.body,x=p.x,y=p.y
  S(x,y,p.roll)
  const width=1-.12*Math.abs(yaw)
  S(0,0,0,width,1)
  path('M-167 279L-152 87Q-143 51 -77 27L-65 -3 44 -4 96 24Q138 48 145 99L170 270Z','navy')
  S(yaw*21,-3)
  path('M-74 5L-9 46 68 8 21 117Z','#111324')
  path('M-62 -15L-42 -15 54 -5 65 21 -70 13Z','#ac5440')
  S(p.yaw*9-p.body*10,p.nod,p.angle,1.09)
  guardHead(p);R()
  path('M-83 33L-73 1Q-28 4 21 19L28 56 60 17 61 2 80 17 93 47 50 42 21 78 -11 46Z','navy')
  line('M-86 32L-9 45 21 78 49 42 90 46M21 78L23 232','#0e1936',5,'butt')
  // shoulder mic and cable travel with the jacket, then settle after the step
  S(-72+yaw*23,36,12+step*4)
  const wire=P('M-6 34 '+Array.from({length:10},(_,i)=>'q-12 6 -2 9 q9 5 -3 9').join(' '))
  line(wire,'#161321',4.5)
  path('M-18 2Q-17 -3 -12 -3H19V36H-18Z','#573446')
  line('M-1 0V-30','#171524',6)
  for(let j=0;j<3;j++)line('M-10 '+(8+8*j)+'h22','#171523',4,'butt')
  R();R()
  for(let d of [-1,1]){
   S(102*d,47,(-3-7*step)*d,1,1)
   path('M-25 -5Q15 -22 31 16L66 221H-49Z','navy')
   line('M-12 10Q-29 28 -28 67','#42506a',2)
   R()
  }
  R();R()
  if(point>.06){
   let wr=[x-66+point*140,y+215-122*point]
   sleeve(p,-1,wr,1)
   S(...wr,-38-12*point,1.24)
   if(hands){
    S(0,0,0,1.3,1.47)
    hands.fist(.02+.14*(1-point),0,true)
    R();R();return
   }
   path('M-8 -16L7 -22Q24 -22 29 -15L33 13Q26 26 6 22L-7 19Z','skin')
   if(options.polish){
    path('M6 -13L12 -28 26 -41Q32 -46 35 -40Q36 -36 28 -28L25 -17Z','skin')
    for(let j=3;j>=0;j--){
     const y=j*9-13
     line('M17 '+y+'q12 -1 '+(19-j*1.5)+' 2','skin',10.7)
     if(j<3)line('M18 '+(y+4)+'l'+(18-j)+' 2','#a33933',1.15)
    }
    line('M11 -16l13 -2','#b65545',1.3)
   }else for(let j=0;j<4;j++)line('M20 '+(j*9-13)+'h'+(15-Math.abs(j-1)*3),'skin',12)
   if(!options.polish)line('M9 -12Q25 -32 38 -30','skin',11)
   R()
  }
 }
 const backs=[
  P('M25 350 Q45 272 82 250Q47 239 53 187Q65 128 111 99Q167 73 202 118L218 143Q240 146 228 177L219 187Q248 235 194 246L202 248Q244 247 262 350Z'),
  P('M400 350Q404 289 465 247L495 225 493 212Q476 213 462 163L455 186 457 107Q462 75 501 67Q479 38 509 16 Q538 2 548 41L537 66 Q591 77 553 80 Q590 135 536 185L542 209Q616 254 623 350Z')]
 function watch(t){
  options.lighting?.reverseAngle()
  const f=t.f,close=t.n===36
  const p=pose(t,'V',[
   [3966,8,7,-2,2,.75,.73,0,0],[3979,1,1,0,-2,.52,.45,.6,0],[4007,4,0,2,1,.81,.94,.13,0],[4025,1,0,0,1,.73,.7,.2,0],[4045,-3,3,-2,2,-.33,-.71,.31,0],[4059,0,0,0,-1,.21,.6,.34,0],[4073,4,1,2,-1,.62,.9,.42,0],[4095,3,4,2,1,.45,.59,.65,0],[4115,1,0,0,0,.4,.48,.41,0],
   [4196,0,1,0,0,.49,.5,.5,0],[4210,3,-2,1,-1,.22,-.65,.3,0],[4222,0,3,0,1,.13,-.46,.5,0],[4240,-4,0,-2,-1,.54,.91,0,0],[4262,-6,2,-3,1,.91,.93,.1,0],[4271,-8,1,-3,0,.78,-.31,.2,0],
   [4276,-12,4,-3,1,.34,-.94,.5,0],[4283,-22,2,-4,-1,-.67,-.82,0,0],[4292,-42,-5,-5,-3,-.99,-.92,.1,0],[4301,-61,3,-2,1,-.98,-.84,.5,0],[4307,-67,1,-1,0,-.96,-.7,.1,0],
   [4310,-68,0,0,0,-.92,.84,.12,0],[4316,-66,2,1,3,-.55,.97,.54,0],[4323,-60,0,3,4,.38,.9,.87,0],[4330,-52,-2,4,2,.89,.92,.99,0],[4341,-47,0,3,3,.84,.8,1,0],[4353,-41,3,1,4,.46,.39,.85,0],[4376,-40,1,1,1,.57,.45,.54,0],
   [4420,-25,0,1,-1,.57,.69,.66,0],[4442,-23,1,0,0,.24,-.39,.51,0],[4462,-21,0,0,1,.15,-.36,.71,0],[4483,-23,4,1,3,.51,.63,.94,0],[4503,-21,1,0,1,.45,.68,.67,0],
   [4569,-17,2,0,1,.28,.8,.42,0],[4578,-25,0,-2,-1,-.36,-.86,.24,0],[4598,-45,1,-4,-1,-.97,-.93,.31,0],
   [4661,0,0,0,0,.05,.1,.56,0],[4669,0,3,0,1,.05,.15,.6,0],[4685,0,0,0,0,.05,.14,.53,0],[4788,0,0,0,0,.05,.14,.53,0],[4794,0,1,0,1,.05,.18,.45,0],[4802,0,0,0,0,.05,.16,.51,0],[4886,0,0,0,0,.05,.14,.45,0],[4898,0,-2,0,-2,.13,.5,.16,0],[4906,0,2,0,1,.14,.6,.84,0],[4920,0,0,0,0,.08,.28,.56,0]
  ],[4015,4050,4091,4217,4281,4318,4370,4452,4579,4676,4915],325,155)
  p.body=K(f,[3966,.47,4017,.55,4046,.17,4068,.44,4196,.4,4266,.62,4278,.44,4290,-.62,4302,-.98,4317,-.94,4335,-.35,4356,.26,4420,.36,4569,.32,4598,-.81,4661,0])
  const step=beat(f,4280,4292,4295,4309)
  const point=beat(f,3984,4008,4036,4059)+beat(f,4230,4255,4262,4283)
  if(close||f>=4020&&f<4135||f>=4420&&f<4512){
   const z=close?2.16:1.55
   c.translate(320-p.x*z,202-p.y*z);c.scale(z,z)
  }
  layer("bg");wall(f);layer("V");guard(p,point,step)
  if(!close&&!(f>=4020&&f<4135||f>=4420&&f<4512)){
   for(let i=0;i<2;i++){
    const drop=i?0:options.polish?.emmaDrop||0
    layer(i?"I":"E");S(i?22:-16,6+Math.sin(f*.07+i)*2+drop)
    const turn=beat(f,4290+5*i,4304+5*i,4328,4341)
    move(c,i?537:145,362,(i?-1:1)*turn*4)
    c.translate(0,-5);c.scale(1,1.045)
    if(options.polish){
     // Emma left the tote on the floor. No strap on the reverse angle.
     c.clip(backs[i])
     path('M0 0H640V360H0Z',i?'jean':'knit')
     if(i)path('M400 0H620V160L455 188 420 150Z','gold')
     if(i){
      path('M488 167L530 170 539 212 501 248 479 221Z','skin')
      path('M463 107L497 88 521 164 494 220 475 212Z','skin')
      O(520,125,55,65,'gold')
      O(519,39,32,31,'gold')
      path('M519 68Q465 57 446 106Q469 72 516 73Q568 62 589 115Q581 66 532 62Z','gold')
      line('M507 66L534 64','#8f5731',2)
      line('M430 315Q481 252 594 272M440 327Q491 263 604 282','seam',4)
      line('M497 227L534 210 590 239','seam',4)
     }else{
      path('M20 253V60H245V252L221 251 217 239 212 254Z','bob')
      for(let j=0;j<10;j++)line('M'+(95+j*10)+' 253l-6 14','shade',2)
      path('M66 281L83 355 78 290Z','shade')
     }
     R();continue
    }
    c.clip(backs[i]);c.drawImage(frames[32],0,0)
    if(i){O(522,39,30,30,'gold');O(514,124,52,60,'gold')
     path('M519 68Q465 57 446 106Q469 72 516 73Q568 62 589 115Q581 66 532 62Z','gold')
     line('M507 66L534 64','#8f5731',2)}
    R()
   }
  }
 }

 function doorAction(t){
  const f=t.f
  const toDoor=K(f,[1686,0,1718,1,1814,1,1830,0,1860,0,1890,.4,1917,0,2074,0,2146,1,2189,1,2204,0,2282,.04,2299,.35,2310,1,2437,1,2468,.3,2480,0])
  const lean=beat(f,1852,1874,1897,1936)+beat(f,2100,2148,2180,2206)
  const shout=beat(f,2308,2329,2355,2371)
  const whisper=beat(f,2462,2486,2576,2616)
  const p=pose(t,'E',[
   [1686,0,0,0,2,.56,.67,.2,0],[1693,0,-1,0,-3,.89,.97,-.9,1],[1703,10,-3,3,-4,.94,.97,-.81,0],[1717,12,0,4,0,.91,.92,-.65,0],[1730,15,2,5,-2,.92,.95,-.74,0],
   [1780,2,1,1,0,.82,.83,.3,0],[1841,1,1,1,1,.69,.85,.23,0],[1868,3,7,5,0,.96,.93,.35,0],[1886,0,-1,2,-5,.82,.32,-1,2],[1895,-4,-7,-3,-9,.45,-.4,-1,2],[1919,3,1,0,0,.57,.45,.56,1],
   [1933,9,0,2,-3,.73,.77,.13,-3],[1954,-3,4,-2,3,.44,.49,.5,1],[1971,-5,2,-2,0,.28,-.45,.32,1],[1989,10,-3,5,-3,.89,.86,0,-5],[2015,3,2,2,3,.87,.82,0,-4],
   [2030,0,4,0,0,.59,.39,.3,0],[2049,8,1,3,2,.84,.83,-.2,-4],[2069,0,1,-1,-1,.58,.21,.6,1],[2086,-3,-4,-3,-3,.49,-.55,-.56,0],[2108,8,1,4,2,.71,.88,.12,0],
   [2135,4,4,3,5,.88,.9,.13,1],[2155,2,-3,5,-4,.92,.93,-.7,1],[2168,7,-1,7,-4,.94,.95,-.27,0],[2190,1,5,3,2,.85,.77,.43,0],[2207,-2,3,0,0,.66,.55,.3,2],[2224,0,1,0,0,.72,.72,.33,1],
   [2266,-1,4,-2,3,.6,-.65,.91,1],[2280,1,3,0,0,.54,.79,.43,1],[2317,3,0,1,0,.8,.82,0,0],[2334,-9,6,-5,3,.64,.41,.32,2],[2355,-5,2,-2,-1,.67,.64,.54,3],
   [2395,7,0,3,-2,.82,.81,0,1],[2427,7,4,1,0,.79,.91,.2,1],[2455,2,6,0,3,.61,-.37,.96,4],[2466,2,4,0,0,.71,.8,.11,4],
   [2480,8,-2,5,1,.9,.89,.28,4],[2501,10,1,5,4,.86,.78,.42,4],[2517,5,6,4,6,.83,.59,.77,5],[2538,11,-2,6,-3,.84,.92,.07,6],[2561,13,2,5,2,.91,.91,.28,4],[2584,6,3,2,0,.78,.76,.35,5],
   [2612,-4,4,-3,3,.44,-.3,.83,4],[2628,9,-3,4,-4,.75,.93,.01,2],[2655,1,1,0,1,.66,.63,.1,1],[2672,8,2,4,-2,.81,.82,.37,4],[2684,0,-2,-2,2,.57,-.41,.7,1],[2702,9,2,5,2,.88,.88,.06,4],
   [2721,4,2,0,0,.61,.8,.45,3],[2745,-7,-4,-4,-4,.31,-.64,-.77,3],[2762,1,2,1,4,.42,.3,.81,5],[2786,3,-1,0,0,.75,.56,.21,4],[2809,11,0,5,-3,.88,.96,0,4],[2835,6,1,3,1,.81,.94,.14,4],
   [3023,0,2,0,0,.4,-.78,.74,4],[3040,6,-2,3,-3,.94,.96,-.41,4],[3058,3,1,1,3,.32,-.46,.3,3],[3090,1,1,-2,1,.26,-.5,.4,3],[3112,4,2,1,2,.67,.83,.14,4],[3129,0,-1,0,-3,.73,.78,.06,4],
   [3149,-7,4,-3,2,.35,-.3,.61,6],[3171,-6,8,-3,5,.21,-.37,.97,6],[3194,-3,10,-1,6,.13,-.41,1,6],[3225,-3,9,0,4,.18,-.34,.9,5],[3242,0,7,0,2,.32,.82,.24,5],[3265,5,2,1,-1,.7,.9,0,-3],
   [3280,10,0,5,-3,.78,.94,.21,-5],[3302,13,1,6,0,.85,.9,.32,-4],[3315,9,3,4,1,.83,.83,.04,-3],[3330,-4,14,-4,7,.28,-.62,.92,1],[3404,-7,12,-4,5,.32,-.48,.93,2],[3438,-3,1,0,-1,.56,.82,.1,3],[3456,6,-4,3,-4,.61,.72,-.31,1],[3475,2,3,1,0,.61,.76,.33,1],[3489,1,4,1,2,.57,.82,.35,0]
  ],[1700,1750,1834,1891,1974,2058,2118,2198,2269,2331,2336,2412,2458,2516,2592,2641,2718,2767,2841,3051,3138,3193,3258,3320,3432],206+81*lean+49*whisper,199)
  const y=toDoor*1.6-.81
  const reaction=beat(f,2330,2332,2335,2339)+beat(f,2337,2339,2341,2346)
  const r=pose(t,'I',[
   [1686,0,3,0,0,-.8,-.81,.69,0],[1698,0,2,0,1,-.7,.7,.2,2],[1706,3,0,1,-2,.36,.91,-.77,0],[1715,9,-2,4,-4,.88,.91,-.7,0],[1741,8,0,4,-2,.95,.9,-.35,1],[1814,10,1,4,0,.81,.7,0,0],
   [1866,4,0,1,2,-.55,-.84,.5,0],[1887,0,3,0,0,-.75,-.91,.54,0],[1938,0,0,0,-1,-.68,-.68,.7,0],[1979,4,-2,2,3,-.67,-.73,.11,-2],[2010,5,0,1,1,-.71,-.78,.4,0],
   [2046,-3,3,-1,-3,-.76,-.8,.65,0],[2084,-3,2,-2,1,-.69,-.74,.34,1],[2115,5,1,1,3,-.57,.6,.51,0],[2148,6,2,3,-1,.92,.88,.31,0],[2183,2,0,2,-1,.82,.91,-.2,0],[2208,-3,5,-1,0,-.76,-.86,.52,1],
   [2267,1,5,-1,-2,-.66,-.8,.86,-4],[2285,-6,1,-3,-1,-.79,-.76,.46,-7],[2296,-2,3,-1,1,-.6,.62,.32,-8],[2311,3,0,1,1,.86,.9,.03,-9],[2324,-6,0,-2,3,.95,.89,.08,-8],[2333,5,3,5,4,.93,.93,.3,-9],[2358,3,0,3,0,.91,.94,.1,-6],[2374,8,-2,3,-2,.85,.93,-.06,-6],
   [2394,-5,3,-2,2,.68,.67,.57,-6],[2417,5,2,3,1,.89,.89,.07,-7],[2441,11,0,5,-3,.93,.88,-.43,-8],[2460,7,4,3,2,.78,.77,.4,-1],[2472,-2,1,0,0,-.74,-.82,.38,1],
   [2498,-5,2,-3,-1,-.92,-.87,.42,0],[2536,-7,4,-4,-2,-.88,-.81,.61,1],[2560,0,2,1,3,-.68,-.87,.39,3],[2574,8,-2,3,3,-.7,-.94,.08,4],[2597,-3,2,-2,-3,-.85,-.83,.41,-4],
   [2621,4,1,1,1,-.77,-.73,.82,3],[2671,6,-1,3,2,-.64,-.88,.5,3],[2709,1,0,0,0,-.73,-.84,.4,3],[2763,3,3,1,-1,-.62,.61,.83,3],[2818,-1,1,-1,0,-.81,-.9,.37,3],[2836,2,2,1,0,.8,.71,.7,3],
   [3022,0,1,1,0,-.73,-.71,.42,2],[3065,0,2,0,-2,-.8,-.8,.72,1],[3124,-3,3,-2,-1,-.8,-.91,.87,3],[3189,-9,7,-4,-5,-.87,-.78,.94,5],[3217,-9,7,-4,-5,-.86,-.77,.97,5],
   [3237,-12,6,-5,-2,-.89,-.88,.79,4],[3256,-7,5,-2,-3,-.76,-.85,.64,3],[3279,2,0,1,3,-.63,-.88,.47,1],[3326,1,4,0,-1,-.64,.65,.49,0],[3404,2,4,0,-2,-.7,-.72,.92,0],[3454,0,2,0,-3,-.74,-.7,.72,0],[3468,5,-1,2,2,-.61,-.65,-.42,-3],[3488,2,2,0,0,-.73,-.67,.08,0]
  ],[1711,1881,1961,2066,2141,2197,2301,2355,2421,2464,2552,2638,2746,2831,3079,3165,3221,3289,3457],435-43*shout-14*whisper,172-10*lean)
  if(f>1800&&f<2480){r.yaw=y;r.look=clamp(y*1.2,-.86,.9);r.x+=18*lean}

  const aKnock=f>=1855&&f<1923||f>=2123&&f<2196
  const bKnock=f>=2309&&f<2371
  if(options.polish){
   p.bag=false
   options.polish.door(t,p,r,{hands,options,ctx:()=>c,layer,body,back,drink,sleeve,gesture,hand,S,R,path,line,O,track,K,beat})
   return
  }
  layer("I");if(!bKnock)back(r,1)
  body(r)
  drink(r,-1,[r.x-40,280+shout*44+lean*72,-3,1],1)
  if(bKnock){
   const push=beat(f,2309,2325,2345,2371),k=K(f,[2323,-22,2328,-35,2331,0,2334,-36,2337,0,2340,-25,2344,-21])
   gesture(r,1,[505+push*(32+k),382-204*push-4*reaction,12-39*push,1-push])
  }
  layer("E");body(p)
  drink(p,-1,[p.x-39,277+lean*15+whisper*25-27*beat(f,1973,1988,2020,2036),-4,1],1)
  if(aKnock){
   const a=f<2000?1871:2153
   const h=beat(f,a-16,a-4,a+11,a+40)
   const tap=K(f,[a-4,-23,a-2,-30,a,0,a+2,-16,a+3.45,0,a+6,-18,a+11,-27])
   gesture(p,1,[p.x+84+(518+tap-p.x-84)*h,382-h*(152-5*Math.sin((f-a)*.41)),8-30*h,1-h])
  }else if(f>=3404){
   const k=beat(f,3429,3456,3480,3499),x=307+22*k,yy=418-281*k
   gesture(p,1,[x-25,yy-3,-12,.1])
   S(x,yy,7*Math.sin((f-3456)/4)*k)
   if(options.balm){
    S(-6,4,-9)
    path('M-10 -52Q0 -56 10 -52L10 6Q0 10 -10 6Z','#354432')
    path('M-9 -51Q0 -54 8 -51V-34H-9Z','#748361')
    line('M-8 -33H9M-8 1H9','#232d26',1.6)
    line('M-6 -49V-37M-6 -29V-4','#a7b490',1.6)
    for(const j of [-3,1,5])path('M'+(j-1.6)+' -25l1 1 1-2 1 2 1-1 -1 4h-3Z','#f1ce7b')
    c.font='bold 4px Arial';c.fillStyle='#ffedb9';c.textAlign='center'
    c.fillText('FÖRSVARETS',1,-16,15);c.fillText('LÄPPBALSAM',1,-11,15)
    R()
   }else{
    const loop=new Path2D();loop.arc(0,8,12,0,2*pi)
    line(loop,'#44301b',5);line(loop,'#d69949',2)
    path('M-3 15H4L5 87 15 87V98H5V113H-4Z','#734424')
    line('M-1 16V108','#d99c44',4)
    O(0,24,16,12,'#b86f2d');O(0,25,11,6,'#65371e')
   }
   R()
  }else if(whisper>0){
   const x=mix(338,p.x+52,whisper),y=mix(392,p.y+23,whisper)
   gesture(p,1,[x,y,-77,whisper],'flat')
  }else{
   const j=K(f,[1919,0,1941,.85,1961,.66,1988,1,2017,.43,2046,.94,2063,.42,2088,.83,2113,.8,2125,0,2614,0,2628,.8,2653,.53,2671,1,2685,.41,2704,1,2720,.52,2749,.91,2787,.64,2810,.85,2835,0,3019,0,3042,.9,3075,.3,3116,.57,3156,.29,3190,.08,3247,.02,3278,.75,3305,1,3330,0])
   if(j>.01)gesture(p,1,[p.x+72+28*j,383-148*j,-4-34*j,j*.96],f>=3022&&f<3075?'index':'open')
   else passive(p,1)
  }
 }

 function reveal(t){
  const f=t.f,close=t.n===34
  let a=pose(t,'E',[
   [4376,0,-1,0,-3,.12,-.63,.18,0],[4381,0,0,0,-1,.1,.25,1.8,0],[4389,2,9,2,5,.05,.22,2.4,1],[4394,2,9,1,6,.04,-.64,.12,3],[4403,-2,0,-3,-5,-.35,-.73,.1,4],[4417,0,2,-1,-1,-.38,-.88,.18,4],
   [4512,-3,3,-2,2,-.44,-.83,.12,1],[4531,-3,4,-2,1,-.4,-.78,.41,0],[4536,-3,4,-2,1,-.37,.91,.08,-3],[4544,1,1,0,-1,.46,.94,.18,-6],[4552,10,-3,4,-4,.89,.97,0,-9],[4568,9,-2,4,-3,.87,.94,.01,-8],
   [4601,-4,-1,-3,1,-.49,-.69,.2,1],[4614,-2,-4,-2,-5,-.51,-.82,-.5,4],[4628,3,3,2,3,-.25,-.6,.24,4],[4645,-8,2,-4,-4,-.65,-.88,-.3,4],[4660,-4,4,-2,1,-.58,-.8,0,3],
   [4688,0,4,0,4,-.31,-.54,1,1],[4702,0,0,-1,-1,-.47,-.74,.35,1],[4720,-7,-2,-4,-4,-.74,-.87,-.13,3],[4731,-4,0,-3,-1,-.67,-.82,.33,1],[4748,-13,-5,-5,-5,-.84,-.92,-.13,5],[4765,-6,2,-1,4,-.47,.74,.34,4],[4780,2,2,1,1,.62,.88,.18,4],
   [4802,2,2,1,2,-.33,-.77,.27,2],[4820,-2,-1,-1,-4,-.59,-.84,.22,0],[4835,-8,-2,-3,-3,-.66,-.91,-.44,2],[4850,-4,3,-1,2,-.57,-.8,.12,1],[4863,-8,0,-4,-5,-.74,-.85,-.13,3],[4884,-1,6,0,4,-.46,-.68,.74,2]
  ],[4396,4540,4610,4656,4705,4759,4826,4875],close?292:211,194)
  a.dust=true
  if(!close){
   const b=pose(t,'I',[
    [4512,1,1,1,0,-.7,-.85,0,0],[4526,-4,0,-2,-3,-.8,-.81,.1,1],[4541,-7,4,-3,2,-.79,-.79,.31,0],[4553,-4,-2,-1,0,-.53,-.51,.1,2],[4567,2,0,1,1,-.63,-.83,.7,1],
    [4688,2,1,1,1,-.72,-.74,.57,1],[4731,2,0,1,-2,-.67,-.92,.1,0],[4752,1,4,1,1,-.8,-.78,.7,1],[4781,1,3,1,1,-.74,-.77,.62,0]
   ],[4554,4720],455,175)
   layer('I');back(b,1);body(b)
   const k=beat(f,4512,4533,4551,4582)
   gesture(b,-1,[380+24*(1-k),362-89*k,29*k,.15+k*.81],'open',-1)
  }
  const up=K(f,[4376,0,4386,.72,4394,.91,4409,.22,4420,.1,4520,0,4552,.25,4590,.08,4610,.87,4630,.46,4646,1,4662,.19,4690,.05,4713,.63,4732,.28,4750,.93,4771,.63,4791,.16,4805,.29,4828,.87,4841,.48,4866,.97,4884,.21])
  const width=K(f,[4376,34,4389,27,4407,31,4529,37,4553,29,4606,51,4627,38,4643,59,4657,44,4698,34,4725,63,4758,50,4784,32,4812,51,4822,40,4868,66,4885,42])
  layer('E');body(a)
  for(const d of [-1,1]){
   const n=options.clock-(d>0?2:0)
   const hide=hands?beat(n,4505,4516,4522,4536)+.76*beat(n,4603,4613,4631,4643)+.7*beat(n,4682,4694,4705,4724):0
   drink(a,d,[a.x+Math.max(26,width-8*hide)*d,269-53*up+6*d*Math.sin(f/8)+14*hide,d*(2+10*up-5*hide),1],-d)
  }
 }
 function opening(t){
  const f=t.f
  const p=pose(t,'E',[
   [38,0,0,1,1,.69,.78,.4,0],[41,0,0,1,1,.69,-.95,.1,0],[52,-10,-3,-5,-3,-.78,-.91,.37,-2],[58,-12,-2,-5,-2,-.82,-.96,.28,-1],[62,-12,-2,-5,-2,-.76,.46,.94,0],[71,0,1,0,3,.21,.51,.93,1],
   [82,8,7,5,9,.48,-.28,1,1],[102,10,12,6,7,.37,-.46,1.5,1],[119,5,2,1,3,.62,.78,.2,-4],[176,1,1,0,-3,.64,.78,.35,1],[191,4,2,1,-3,.72,.86,.27,0],[202,3,3,1,-2,.67,.68,.4,0],[209,3,3,1,-1,.63,-.45,1.55,0],[222,0,10,1,8,.21,-.51,1.6,2],[238,0,8,1,4,.34,.64,.48,-2],[248,-4,0,-2,-1,.71,.83,.3,-1]
  ],[47,68,109,210,239],224,193)
  const r=pose(t,'I',[[36,0,2,1,1,-.69,-.68,.54,0],[80,-2,2,0,0,-.71,-.79,.89,0],[96,-14,0,-4,1,-.79,-.9,.27,2],[110,-11,2,-1,-3,-.73,-.84,.33,3],[176,-4,0,0,0,-.71,-.77,.39,0],[191,-7,2,-2,-3,-.84,-.8,.61,1],[204,-8,2,-2,-2,-.8,-.69,.95,-2],[217,-3,-2,1,2,-.68,-.91,.43,0],[239,-4,0,0,1,-.79,-.88,.53,1]], [63,117,185,225],453,176)
  if(t.revised){const step=beat(f,50,91,188,240);r.x-=50*step;r.y-=Math.sin(step*pi)*6}
  layer('I');back(r,-1);back(r,1);body(r)
  layer('E');back(p,1);body(p)
  if(f>66){
   const h=K(f,[67,0,80,1,105,.93,122,.86,191,.9,215,.82,236,.93,248,.99])
   S(187,392-h*91,4)
   O(0,0,87,20,'#5b3325')
   R()
   const [x,y]=track(f,[[68,131,310],[81,170,269],[95,196,326],[106,175,319],[120,198,308],[178,175,312],[206,188,306],[222,194,327],[238,177,319],[247,193,288]])
   gesture(p,-1,[x,y,61,.38],'flat',1)
   S(187,392-h*91,4)
   path('M-87 -4Q0 24 87 -4L101 109H-101Z','bone')
   line('M-84 -4Q-4 22 86 -4','#f8e6c6',5)
   line('M-69 1Q-20 24 66 8','#d8b27f',2)
   R()
  }else back(p,-1)
 }
 function soft(t){
  const f=t.f
  const p=pose(t,'I',[[2836,0,0,2,-3,.88,.86,.42,3],[2844,23,3,8,1,.94,.88,.68,3],[2854,33,5,12,6,.97,.72,.98,4],[2866,34,6,12,6,.97,.72,.98,4],[2890,34,5,12,6,.97,.72,.98,4],[2912,34,7,12,6,.97,.72,.98,4],[2952,34,7,12,6,.97,.72,.98,4],[2969,34,8,12,6,.97,.72,.98,4],[2978,32,8,12,5,.97,.71,.87,3]],[],438,174)
  p.blink=Math.max(p.blink,beat(f,2848,2854,2966,2971))
  layer('I');back(p,1);body(p);drink(p,-1,[409,292,2,1],1)
 }
 function car(t){
  const f=t.f,u=f-1341,v=take.pose(u)
  for(const [role,id,x,y] of [['I','ingrid',453,176],['E','emma',206,201]]){
   const a=v[id],d=role==='I'?1:-1
   const p={...expression(t,role),role,x:x+a.lean*3,y:y+a.down*3,roll:a.lean,angle:a.angle,yaw:-d*.67+a.gaze*.14,down:a.down,look:a.gaze,brow:role==='E'?-3:1,blink:a.blink,headX:0,nod:0,drag:-a.angle*.47,bag:d===-1}
   layer(role);back(p,1);body(p);drink(p,-1,[x-32+a.tilt,265-1.6*a.lift,a.tilt,1],1)
  }
 }

 function initialKnock(t){
  const f=t.f
  const p=pose(t,'I',[[1768,0,1,1,0,.91,.94,.18,0],[1774,6,2,4,0,.88,.86,.38,0],[1783,7,-2,4,-3,.96,.93,0,1],[1798,-1,2,-1,1,.75,.81,-.24,-3],[1808,6,0,3,-2,.94,.87,-.1,-3],[1823,2,4,1,3,.8,.82,.22,0]], [1791],411,181)
  layer('I')
  body(p)
  drink(p,-1,[380,275,-2,1],1)
  const [x,y,a,l]=track(f,[[1768,526,192,-19,0],[1770,504,198,-23,0],[1772,526,192,-19,0],[1775,503,197,-23,0],[1780,498,219,-23,.1],[1790,494,252,-10,.12],[1797,512,249,0,.84],[1804,525,233,-13,.96],[1814,525,278,2,.61],[1823,510,363,33,.52]])
  gesture(p,1,[x,y,a,l])
 }
 function plastic(x,y,a){
  const world=c.getTransform()
  S(x,y,a);const card=new Path2D()
  if(options.polish&&options.contact)
   options.contact.corner=world.inverse().multiply(c.getTransform()).transformPoint({x:32,y:-19})
  const flex=options.flex||0
  if(flex){
   card.moveTo(-32,-19);card.quadraticCurveTo(0,-19-20*flex,32,-19);card.lineTo(32,19)
   card.quadraticCurveTo(0,19-20*flex,-32,19);card.closePath()
  }else card.roundRect(-32,-19,64,38,3)
  path(card,'scarlet');line(card,'#e5ad8f',.78)
  line('M-28 -8Q0 '+(-8-flex*18)+' 28 -8','#7c2022',4)
  if(options.clock!==undefined){c.font='bold 11px Arial';c.fillStyle='#f9dfb1';c.fillText('ICA',-14,6)}
  line('M-17 19L-8 -8 3 -18M-23 8L24 13','#e69772',.57);R()
 }
 function cardPass(t){
  const f=t.f
  const [x,y,a]=track(f,[[3554,273,228,-24],[3568,293,213,-16],[3584,321,199,-11],[3594,327,197,-5],[3606,359,206,3],[3624,428,230,15]])
  const k=ease(3588,3606,f)
  const [rx,ry]=track(f,[[3554,444,317],[3567,404,256],[3583,375,223],[3592,375,213],[3603,396,219],[3624,480,246]])
  const l=[x-55-133*k,y+31+63*k],r=[rx,ry]
  layer('queue')
  bone([103,388],l,27,19,'olive')
  hand(...l,1,-29,.61,'flat')
  layer('I')
  const p={role:'I',x:530,y:206,roll:-2}
  sleeve(p,-1,r,1)
  hand(...r,-1,21,.58,'flat')
  layer('prop');plastic(x,y,a)
  layer('queue');line('M'+(l[0]+4)+' '+(l[1]-3)+'l37 -23','skin',11)
  layer('I');line('M'+rx+' '+ry+'l-31 -13','skin',11)
 }
 function approach(t){
  const f=t.f
  const p=pose(t,'E',[[3798,0,1,7,2,.88,.89,.45,1],[3810,19,3,14,2,.93,.95,.5,2],[3822,20,3,14,2,.91,.69,.32,4],[3843,18,4,13,3,.91,.69,.62,3],[3855,19,5,14,2,.94,.92,.6,3],[3872,17,5,14,4,.9,.82,.64,3],[3884,-5,2,7,-3,.45,-.58,.35,4],[3900,-4,4,8,-2,.41,-.81,.41,6]], [3802,3833,3874],436,199)
  p.dust=f>3872
  if(t.revised){p.slip=beat(f,3807,3816,3870,3891);p.dust=false;p.x+=10}
  layer('E')
  body(p)
  drink(p,-1,[p.x-39,284,1,1],1)
  drink(p,1,[p.x+18,289,3,1],-1)
 }
 function cardWork(t){
  const f=t.f
  const p=pose(t,'I',[[3689,-17,0,-3,1,-.87,-.8,.47,0],[3695,-14,0,0,0,-.8,.93,.8,0],[3707,3,2,5,4,.91,.91,.95,-3],[3716,10,8,7,3,.93,.92,.95,-4],[3900,11,7,6,4,.86,.88,.96,-5],[3913,15,12,8,8,.95,.89,.92,-6],[3926,11,9,6,6,.94,.87,.96,-5],[3938,19,12,9,4,.94,.9,.92,-6],[3946,7,2,1,-2,.52,-.55,.18,5],[3949,4,1,0,1,-.19,-.84,.12,3]], [3701,3929,3945],423,182)
  const [x,y,a]=track(f,[[3689,353,261,-24],[3696,384,262,-15],[3706,477,244,-8],[3716,524,219,-24],[3899,524,218,-23],[3908,529,212,-37],[3914,531,207,-48],[3919,522,217,-25],[3927,530,215,-35],[3938,531,206,-43],[3948,526,216,-32]])
  layer('I');back(p,-1);body(p)
  const wr=[x-42,y+29]
  sleeve(p,1,wr,-1);hand(...wr,1,-29,.48,'flat')
  layer('prop');plastic(x,y,a)
  layer('I')
  for(let i=0;i<3;i++)line('M'+(x-40+i*3)+' '+(y+12+i*7)+'l26 -14','skin',8)
 }

 function draw(g,t,opt={}){
  const f=t.f,chat=f>=381&&f<1636&&!(f>=1341&&f<1509)
  const v=[32,33,36].includes(t.n)
  const door=[16,20,21,22,23,26,28].includes(t.n)&&t.source!==29
  const swap=f>=3624&&f<3689
  const early=t.n===2||t.n===3,later=t.n===35||t.n===34&&!swap
  const road=f>=1341&&f<1509,quiet=t.n===24
  const first=t.n===18,card=f>=3554&&f<3624,ear=f>=3798&&f<3899,pry=f>=3689&&f<3717||f>=3899&&f<3949
  if(t.n!==5&&!chat&&!v&&!door&&!swap&&!early&&!later&&!road&&!quiet&&!first&&!card&&!ear&&!pry)return false
  output=c=g;options=opt;pass=null;materials(g);S(0,0,0,c.canvas.width/W,c.canvas.height/H)
  if(v){watch(t);layer(null);R();return true}
  let [z,ax,ay]=[1,320,180]
  if(chat){
   if(t.n===11)[z,ax,ay]=[1.75,124,120]
   if(f>=622&&f<697)[z,ax,ay]=[1.53,568,99]
   if(f>=697&&f<761)[z,ax,ay]=[1.48,158,179]
   if(f>=973&&f<1038)[z,ax,ay]=[1.42,540,110]
   if(f>=1160&&f<1241)[z,ax,ay]=[1.28,218,122]
   if(f>=1272&&f<1314)[z,ax,ay]=[1.49,161,131]
   if(f>=1581)[z,ax,ay]=[1.23,352,126]
  }
  if(door){
   if(t.n===16)[z,ax,ay]=[1.32,328,128]
   if(t.n===23)[z,ax,ay]=[1.47,411,136]
   if(t.n===26)[z,ax,ay]=[1.32,320,130]
   if(t.n===28)[z,ax,ay]=[1.17,352,118]
   if(t.n===21&&t.source===20)[z,ax,ay]=[1.33,190,144]
  }
  if(early&&t.n===2)[z,ax,ay]=[2.05,142,128]
  if(road&&f>=1408&&f<1472)[z,ax,ay]=[1.54,174,135]
  if(later&&t.n===34)[z,ax,ay]=[1.61,254,178]
  if(quiet)[z,ax,ay]=[1.65,602,175]
  if(first)[z,ax,ay]=[1.48,607,129]
  if(card)[z,ax,ay]=[1.94,323,193]
  if(ear)[z,ax,ay]=[1.78,611,170]
  if(pry)[z,ax,ay]=[1.44,613,172]
  if(swap)[z,ax,ay]=[1.93,323,307]
  c.translate(ax*(1-z),ay*(1-z));c.scale(z,z)
  layer("bg");wall(t.f)
  if(first)initialKnock(t)
  else if(card)cardPass(t)
  else if(ear)approach(t)
  else if(pry)cardWork(t)
  else if(early)opening(t)
  else if(later)reveal(t)
  else if(road)car(t)
  else if(quiet)soft(t)
  else if(chat)talk(t)
  else if(door)doorAction(t)
  else transfer(t,swap)
  layer("queue");corridor.extra(c,opt.clock??t.f,-107,23,1)
  if(f>=3931&&f<3949){layer("V");c.save();c.resetTransform();arrival(c,t);c.restore()}
  layer(null)
  R();return true
 }
 function direct(g,t,opt,act){
  output=c=g;options=opt;pass=null;materials(g);S(0,0,0,c.canvas.width/W,c.canvas.height/H)
  const [zoom,x,y]=t.cam
  c.translate(x*(1-zoom),y*(1-zoom));c.scale(zoom,zoom)
  layer('bg')
  if(t.establishing)corridor.widePlate(c,t.f,opt.concert!==false,opt.heart,opt.lighting?opt.clock:t.f)
  else wall(t.f)
  act({hands,options,layer,doorAction,armPose,noseTip,ctx:()=>c,contact:options.contact,pose,body,back,drink,sip,gesture,sleeve,hand,hold,can,guard,plastic,bone,cardPass,cardWork,transfer,watch,soft,approach,initialKnock,track,beat,blink,K,S,R,O,line,path,mix,clamp,expression})
  if(!t.noQueue){layer('queue');corridor.extra(c,t.f,-107,23,1)}
  layer(null);R()
 }
 return {draw,direct,pocketEdge,useHands}
})()
