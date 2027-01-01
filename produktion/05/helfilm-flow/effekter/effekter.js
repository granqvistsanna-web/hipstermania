// Effektklippningen, alla tider är källrutor i dialog v3, 24 b/s.
function beatFX(t,a,b,d,e){return ease(a,b,t)-ease(d,e,t)}
const v3Camera=view3
view3=function(n,t){
 const v=v3Camera(n,t)
 function push(x,w,y,k){return [mix(v[0],x,k),mix(v[1],w,k),mix(v[2],y,k),v[3]]}
 if(n===5)return push(508,291,-75,ease(650,703,t))
 if(n===9){
  const k=1.065*ease(1611,1616,t)-.065*ease(1616,1621,t)
  return push(503,247,-13,k)
 }
 if(n===11&&t<1789)return push(427,264,-25,ease(1738,1784,t))
 if(n===12&&!v[3])return [448,558,-239]
 if(n===15&&t<2632)return [292,313,-68,'E']
 if(n===20)return push(373,353,-74,ease(3257,3329,t))
 if(n===27)return push(444,361,-139,ease(3729,3777,t))
 return v
}
const directV3=direct002
direct002=function(p,id,k,j){
 directV3(p,id,k,j)
 const t=now3
 if(id==='I'&&part002===9&&t>1595){
  p.blink=beatFX(t,1617,1621,1625,1631)
  p.look=-.77+.78*ease(1632,1637,t)
  p.down=.2+1.54*ease(1632,1637,t)
 }
 if(part002===17&&t>=3075)p.blink=beatFX(t,3085,3087,3088,3091)
 if(part002===12&&id==='I'&&t>=2100&&t<2142){
  p.down=1.55-1.3*ease(2129,2133,t);p.look=-.89*ease(2129,2133,t)
 }
 if(part002===15&&t<2604)p.blink=beatFX(t,2591,2593,2595,2599)
 if(part002===8&&id==='I')p.blink=Math.max(p.blink,beatFX(t,1418,1420,1424,1428))
 if(part002===13&&id==='E'&&t>2300)p.brow+=1.3*ease(2300,2326,t)
 metrics['mun'+id]=[p.mouth[0],p.look,p.down,p.blink]
}
// Reflektionsremsor i linsens egna koordinater.
function lensFX(ctx,side){
 const v=(now3-1184-(side+1)*1.5)/12
 if(v<0||v>1)return
 ctx.save();ctx.translate(-164+328*v,0);ctx.rotate(.41)
 ctx.fillStyle='#fffee6bf';ctx.fillRect(-28,-180,38,360)
 ctx.fillStyle='#fffcec91';ctx.fillRect(23,-180,11,360);ctx.restore()
}
// Först en vanlig skärmdump. Två steg med allt färre bildpunkter.
// Skala om enbart fotot, så att mobilens kant och tummen förblir skarpa.
const takeScreenshotFX=screenshot3
screenshot3=function(){
 const t=now3
 if(t<1771)return takeScreenshotFX()
 const step=t<1778?0:t<1784?1:2
 const w=[24,11,5][step],h=Math.round(w*223/140)
 const small=surface(w,h),prev=c
 c=small.getContext('2d')
 c.scale(w/140,h/223)
 const z=1+.99*ease(1769,1788,t)
 c.translate(70,112);c.scale(z,z);c.translate(-70,-112)
 takeScreenshotFX()
 c=prev;save();c.imageSmoothingEnabled=false;c.drawImage(small,0,0,140,223);restore()
}
const finishV3=finish002
finish002=function(t){
 save()
 if(t>=1389&&t<1451){
  const k=(t-1389)/62
  const rng=seed(621)
  for(let j=0;j<24;j++){
   const u=clamp(k*1.36-rng()*.36),x=316+670*u+(rng()-.5)*140*u,y=927-313*u+92*u*Math.sin(u*11+j*.48)
   c.globalAlpha=.145*Math.sin(Math.PI*u)
   glow(x,y,33+u*(118+rng()*131),'#d8e6e9')
  }
 }
 if(part002===8&&t>=1429){
  const a=beatFX(t,1429,1441,1463,1477);c.globalCompositeOperation='screen'
  c.globalAlpha=.4*a;glow(680,1160,581,'#ffb167')
  c.globalAlpha=.19*a;glow(549,847,470,'#fcbe97')
 }
 restore()
 finishV3(t)
}
// Glöden är svag vid det obesvarade sms:et och växer när han till slut svarar.
function lightFX(x,y,w,h,tint,strength){
 save(x,y,0,w,h)
 const g=c.createRadialGradient(0,0,0,0,0,1)
 g.addColorStop(0,tint);g.addColorStop(.52,tint+'70');g.addColorStop(1,tint+'00')
 c.globalAlpha=strength;c.fillStyle=g;c.fillRect(-1,-1,2,2);restore()
}
function glintFX(x,y,size,amt){
 if(amt<.01)return
 save(x,y,0,size*.78*amt)
 c.globalAlpha=.55*amt
 glow(0,0,2.4,'#ffd57f92')
 fill('M0 -1.5Q.04 -.12 1 0Q.06 .09 0 1.5Q-.04 .13 -1 0Q-.06 -.1 0 -1.5','#fff5d5')
 restore()
}
function blushFX(t){
 const main=part002===20
 let k=0
 if(main)k=1
 if(t>=3329&&t<3570)k=.52+.13*Math.cos(.045*(t-3329))
 if(t>=3131&&t<3161)k=ease(3131,3143,t)
 if(t>=3161&&t<3257)k=.39+.23*ease(3194,3204,t)
 if(t>=521&&t<587)k=.33*(1-ease(565,572,t))
 save()
 if(k>0){
  c.globalCompositeOperation='screen'
  if(t<3161&&t>3130){
   const x=757,y=1220
   for(let j=0;j<11;j++){
    const a=-.98+j*.153+.037*Math.sin(t*.09+j)
    const b=a+.034+.006*(j%3)
    const g=grad(x,y,x+Math.sin(a)*1060,y-Math.cos(a)*1060,'#ffb35f14','#ffe4a60e','#ffd05a00')
    fill('M'+x+' '+y+'L'+(x+1100*Math.sin(a))+' '+(y-1100*Math.cos(a))+'L'+(x+1100*Math.sin(b))+' '+(y-1100*Math.cos(b))+'Z',g)
   }
   lightFX(x,y,688,918,'#ffad53',.54*k)
   lightFX(x,y,382,439,'#ffe6ac',.47*k)
   lightFX(425,967,495,630,'#fd8760',.25*k)
  }else if(main){
   lightFX(329,756,497,472,'#ffa453',.36)
   lightFX(493,555,490,450,'#fff0ae',.42)
   lightFX(285,902,525,107,'#ffc091',.18)
   lightFX(1024,1136,765,849,'#ff737b',.32)
  }else{
   lightFX(508,910,780,1140,'#ff8745',k*.31)
   lightFX(109,420,577,814,'#ff9b67',k*.34)
  }
  if(t>=3132&&(typeof tempoKlipp==='undefined'||part002<20)){
   const r=seed(main?713:142)
   for(let j=0;j<36;j++){
    const x=r()*1120,y=245+r()*1450-((t-3132)*.39)%140
    const a=.5+.5*Math.cos(t*.112+r()*15)
    const s=13+66*r()
    if(j<16)lightFX(x,y,s,s,'#ffb56f',k*.13*a)
    else if((x<214||x>817||main&&y<706||y>1180)&&y>364)
     glintFX(x,y,s*.7,k*a*a)
   }
  }
 }else if(t>=3570&&t<3777){
  box(0,0,1080,1920,'#0e304746')
  lightFX(795,1682,934,887,'#4292cb',.12)
 }
 restore()
}
const fxFinish=finish002
finish002=function(t){blushFX(t);fxFinish(t)}
// Emma har precis askat. Behåll greppet ur Emma-bloss när de tittar på armen.
// Cigarett, fingrar och handled kommer då från en och samma källruta.
role[12].E=[smoking,276,236,1.06]
role[12].I[1]=561
const heldCigFX=takeFlow
takeFlow=function(k,i){
 if(N===12&&k===smoking)return Math.round(21+5*beatFX(now3,1812,1851,1884,1932)+4*beatFX(now3,1995,2020,2058,2100))
 return heldCigFX(k,i)
}
// Före askningen håller Emma handen nere i lutningen. Lägg filtret i
// springan mellan pek- och långfingret innan räcket tecknas i förgrunden.
const bodyWithoutCigFX=emmaBody
emmaBody=function(k,j,img,...args){
 bodyWithoutCigFX(k,j,img,...args)
 if(N!==8||k!==leaning)return
 const x=219.5,y=503+.034*(j-30)
 save(x,y,21+2.6*ease(32,61,j))
 box(.1,-2.05,36,4.1,grad(0,-2,0,2,'#fff0d6','#e6cebc','#a78577'))
 box(.1,-2.05,6,4.1,'#c38a56')
 box(34,-2.05,2.4,4.1,'#74534e')
 restore()
 const tip=spin(36,0,(21+2.6*ease(32,61,j))*degree)
 emberV(x+tip[0],y+tip[1],.17,4.4)
}
