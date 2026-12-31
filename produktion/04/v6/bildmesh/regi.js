function wardrobe(body,img,emma){
 const c=body.getContext('2d')
 if(emma){
  // Färga bärremmen som i bilden före frågan, med bevarad struktur.
  const part=c.getImageData(270,600,156,442),pix=part.data
  for(let n=0;n<pix.length;n+=4){
   if(pix[n+1]>117&&pix[n]>170&&pix[n+2]>90){
    pix[n]*=.23;pix[n+1]*=.19;pix[n+2]*=.21
   }
  }
  c.putImageData(part,270,600)
 }else{
  // Jackan är speglad. Flytta nålen till det andra slaget före speglingen.
  for(const [x,src] of [[667,462],[462,667]]){
   c.save();c.beginPath();c.arc(x,818,22,0,2*pi);c.clip();c.drawImage(img,x-src,0);c.restore()
  }
 }
}
// Återanvänd burkens originalteckning i handens lokala koordinater.
function label(emma){
 const el=canvas(1122,1402),c=el.getContext('2d')
 const options={rigid:true,label:'SLOTS'},colors={bone:'#ecdcc1',metal:'#948c87',ink:'#28202a'}
 const P=s=>typeof s==='string'?new Path2D(s):s
 const S=(x=0,y=0,a=0,w=1,h=w)=>{c.save();c.translate(x,y);c.rotate(a*rad);c.scale(w,h)},R=()=>c.restore()
 const path=(p,col)=>{c.fillStyle=colors[col]||col;c.fill(P(p))}
 const line=(p,col,w)=>{c.strokeStyle=colors[col]||col;c.lineWidth=w;c.stroke(P(p))}
 const O=(x,y,w,h,col)=>{c.beginPath();c.ellipse(x,y,w,h,0,0,2*pi);c.fillStyle=colors[col]||col;c.fill()}
 /* PROPS */
 c.translate(...(emma?[488,830]:[448,991]))
 c.scale(emma?3.92:-3.47,emma?4.1:3.64)
 can(0,0,0,true,emma?1:-1)
 return el
}
function printCard(hand){
 const c=hand.getContext('2d')
 c.save();c.translate(937,539);c.rotate(-.375)
 c.fillStyle='#821f23';c.fillRect(-75,-35,150,12)
 c.fillStyle='#fff0c8';c.font='bold 30px Helvetica';c.textAlign='center';c.fillText('ICA',9,14)
 c.restore()
}
// Nycklar på replikernas betoningar. Värdena väljer poser i lagerstudion.
const beats=[[677,0],[824,147],[835,137],[864,110],[891,87],[903,70],[913,71],[939,103],
 [1063,112],[1083,132],[1092,133],[1124,107],[1151,123],[1160,129],[1185,115],[1205,127],[1224,115],[1260,114],
 [1261,113],[1287,130],[1312,119],[1334,106],[1350,108],[1376,127],[1384,129],[1405,115]]
function motion(f){
 const j=beats.findIndex(([k])=>k>f)
 if(j<0)return beats.at(-1)[1]
 const [a,x]=beats[j-1],[b,y]=beats[j]
 return x+(y-x)*(f-a)/(b-a)
}
function direct(f,emma,e){
 const s=(a,b)=>ease(a,b,f),beat=(a,b,c,d)=>s(a,b)-s(c,d)
 if(f<825){
  if(!emma)e.gaze=-.9+.9*beat(706,711,739,745)
  return
 }
 if(emma&&f>=1224&&f<1261){
  const sigh=beat(1225,1232,1242,1256)
  e.mouth=sigh>.62?'o':sigh>.15?'e':'-'
  e.blink=beat(1225,1228,1237,1241)
  e.gaze=.10+.74*s(1248,1255)
  e.down=.42-.85*s(1247,1258)
  return
 }
 const blinks=emma?[853,922,1099,1217,1329,1397]:[897,1122,1190,1255,1356]
 e.blink=Math.max(...blinks.map(k=>beat(k,k+2,k+3,k+5)))
 e.gaze=emma?.84-.82*beat(856,861,880,886)-.67*beat(1216,1220,1254,1258)-.34*beat(1330,1334,1356,1361)
             :-.86+.94*beat(1119,1124,1151,1155)+.73*beat(1311,1316,1343,1348)
 e.down=emma?-.43+.97*beat(1216,1222,1254,1258):.45-.55*beat(1311,1315,1343,1348)
}
window.init=async({urls,cues,lines,preview})=>{
 const [cap,beret,guard,E,I,bg]=await Promise.all(urls.map(async src=>{const img=new Image();img.src=src;await img.decode();return img}))
 const w=preview?960:1920,h=w*9/16,stage=canvas(w,h),c=stage.getContext('2d',{willReadFrequently:true})
 const wide=canvas(w,h),mobile=canvas(h,w),cloth=clothRenderer(stage)
 const actors=[cap,beret,null,null,guard]
 const drawMesh=makeScene(actors,lines,stage),keps=makeCardRig(prepare('card',actors),cloth)
 const emma=makeLead(E,true,cloth),ingrid=makeLead(I,false,cloth)
 window.draw=f=>{
  const line=lines.find(v=>v.f<=f&&f<v.end)||{chars:[],env:[],f}
  c.clearRect(0,0,w,h)
  let center,span,txt=237,zoom=1,wideX=400
  if(f<1500){
   const onE=f<800||f>=825&&f<1063||f>=1224&&f<1261
   center=onE?249:550;span=onE?306:330
   const strength=f<825?.82:f<1063?.68:.54
   emma(c,f,line,strength,{},true);ingrid(c,f,line,strength,{},true)
   if(f>=825&&f<940||f>=1261){zoom=1.135;wideX=397}
  }else if(f<2600){
   center=365;span=310
   drawMesh(2526+Math.round((f-2537)*28/17),false,.82,()=>[386,.98])
  }else if(f<3500){
   center=425;span=360
   drawMesh(f,false,1,(_,p)=>{
    if(f<3249){
     const t=f-3209,s=(a,b)=>ease(a,b,t)
     Object.assign(p,{turn:.11-.13*s(4,16),nod:4-9*s(5,15)+6*s(19,31),lean:7+12*s(6,23),lift:-23+7*s(8,21),look:-.25+1.01*s(2,7),blink:s(1,3)-s(4,7)})
    }
    return [401,.91]
   })
  }else if(f<3700){
   keps(c,f,line,1,{})
   span=404;center=394+23*ease(3619,3642,f);txt=482;wideX=355;zoom=1.09
  }else{
   center=400;span=306;zoom=f<5100?1.13:1.19
   drawMesh(f-255,false,1,()=>[400,1.05])
  }
  function compose(target,port){
   const g=target.getContext('2d'),k=target.width/(port?span:800/zoom),x=port?center:wideX
   const bottom=port?449:450-(zoom-1)*(f>4900?353:280),top=bottom-target.height/k
   g.setTransform(k,0,0,k,target.width/2-k*x,target.height-k*bottom)
   const z=Math.max(1.16,(470-top)/450),left=400-400*z
   g.drawImage(bg,left,457-450*z,800*z,450*z)
   g.fillStyle='rgba(25,27,42,.49)';g.fillRect(0,top-1,800,451-top)
   const light=g.createRadialGradient(40,105,5,40,105,540)
   light.addColorStop(0,'rgba(200,43,43,'+(.34+.025*Math.sin(f/12))+')')
   light.addColorStop(1,'rgba(133,23,53,0)')
   g.fillStyle=light;g.fillRect(0,top-1,800,451-top)
   g.drawImage(stage,0,0,800,450)
   const shade=g.createLinearGradient(0,0,0,455)
   shade.addColorStop(0,'#36132809');shade.addColorStop(1,'#21152f29')
   g.fillStyle=shade;g.fillRect(0,top-1,800,451-top)
   if(port)mobil.text(g,cues.find(([a,b])=>a<=f&&f<b)?.[2],txt)
   return target.toDataURL('image/jpeg',.962).split(',')[1]
  }
  return {w:compose(wide,false),p:compose(mobile,true)}
 }
}
