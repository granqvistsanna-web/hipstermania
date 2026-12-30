const pack='Emma-paket',leaning='Emma-lutning',smoking='Emma-bloss',resting='Ingrid-rokpaus',mobile='Ingrid-mobil'
// X och Y i bildmanusets koordinater, vid hakan. Tid anges alltid i klippta bildrutor.
const role={
 2:{E:[pack,285,213,.94],I:[resting,539,197,.92]},
 3:{E:[pack,162,291,1.50],I:[resting,574,284,1.46]},
 5:{I:[resting,493,297,1.59]},
 6:{E:[smoking,254,245,1.10],I:[resting,607,221,1.08]},
 8:{E:[leaning,241,266,1.18],I:[resting,555,249,1.20]},
 9:{I:[resting,518,303,1.59]},
 12:{E:[leaning,246,236,1.06],I:[mobile,575,221,1.09]},
 14:{E:[smoking,280,283,1.73]},
 15:{E:[smoking,250,242,1.06],I:[mobile,585,221,1.05]},
 18:{E:[leaning,240,258,1.06],I:[mobile,503,230,1.06]}
}
const movies=new Map(),layersFlow=new Map()
async function loadClips(n){
 layersFlow.clear();grainIngrid=null;bobGrain=null;emmaPlates.clear()
 const required=new Set(Object.values(role[n]).map(v=>v[0]))
 if(refined&&required.has(mobile))required.add(resting)
 if(refineEmma&&role[n].E)required.add(leaning)
 for(const k of movies.keys())if(!required.has(k))movies.delete(k)
 for(const k of required)if(!movies.has(k)){
  const bytes=await(await fetch('/flow/'+k)).arrayBuffer()
  if(bytes.byteLength!==96*360*640*4)throw Error(k)
  movies.set(k,bytes)
 }
}
function cell(k,j){
 const key=k+j
 if(layersFlow.has(key))return layersFlow.get(key)
 const wide=k==='F02'||k==='F11'||k==='F06',width=wide?640:360,height=wide?360:640
 const w=width*height*4,rgba=new Uint8ClampedArray(movies.get(k),j*w,w)
 const img=surface(width,height),ctx=img.getContext('2d')
 const d=new Uint8ClampedArray(rgba),emma=k.startsWith('Emma')||k==='F10'
 for(let i=0;i<w;i+=4){
  if(!d[i+3])continue
  let u=(i/4)%width,v=Math.floor(i/(4*width))
  const lit=wide?.6:emma?1-u/360:u/360
  const shade=.79+.13*lit-.11*clamp((v-220)/156)
  const skin=clamp((d[i]-d[i+1]-46)/31)*clamp((d[i]-147)/61)
  const edge=!wide&&v>2&&u>2&&u<357?1-rgba[i-2880+3+(emma?4:-4)]/255:0
  const rim=edge*(emma?.74:.6)*clamp((365-v)/155)
  const amber=emma?0:clamp((d[i]-163)/48)*clamp((d[i+1]-144)/40)
  // Återför det gula i Ingrids hår i tagningar där originalhuvudet följer med.
  const gold=(k==='F07'||k==='F06')?clamp((d[i+1]-d[i+2]-33)/38)*clamp((d[i]-170)/45):0
  d[i]=mix(d[i]*(shade+.035*skin+.06*amber),245,rim)+gold*15
  d[i+1]=mix(d[i+1]*(shade*.965+.02*skin),146,rim)+gold*29
  d[i+2]=mix(d[i+2]*(shade+.08-.162*skin-.1*amber)+3,93,rim)
 }
 ctx.putImageData(new ImageData(d,width,height),0,0)
 layersFlow.set(key,img)
 return img
}
function takeFlow(k,i){
 const ramp=(a,b,start,end)=>mix(start,end,clamp((i-a)/(b-a)))
 switch(k){
 case pack:return N===2?3:i<270?ramp(178,223,20,61):ramp(290,335,61,24)
 case smoking:return N===14?4:N===6?ramp(629,687,17,75):ramp(2079,2111,36,75)
 case resting:return N===5?ramp(487,527,7,40):N===8?ramp(942,984,50,85):N===9?85:42
 case leaning:return N===12?3:N===8?ramp(969,995,31,61):ramp(2588,2603,32,61)
 case mobile:return N===12?64:N===15?2:i<2588?ramp(2576,2588,14,42):ramp(2588,2598,42,56)
 }
}
const sceneBase=setting
setting=function(){
 const old=cast.map(m=>m.body)
 for(const m of cast)if(role[N][m.id])m.body=null
 try{sceneBase()}finally{cast.forEach((m,j)=>m.body=old[j])}
}
function playFlow(m){
 const e=m.id==='E',i=metrics.index,p=duoPose[e?0:1]
 const [k,x,y,s]=role[N][m.id],j=Math.round(takeFlow(k,i))
 const [dx,dy,a,look,down,blink,brow,sm,weight,roll,mouth]=m.keys
 const [fx,fy,rot]=headsFlow[k][j]
 const cig=cigs[k][j],contact=k===smoking?ease(39,45,j)*ease(56,51,j):0
 const reading=!e?(N===5?1-ease(490,520,i):N===8?ease(950,980,i):N===9?1:N===18?ease(2578,2598,i):0):0
 const r=e?1:-1
 Object.assign(p,{flow:true,mouth:contact>.45?[0,4,0,0]:mouth,jaw:mouth[0]*.22,blink,smile:sm,inflect:.12*sm,brow,look:r*.79+look,down:(e?-.43:.28)+down,squint:.06,offsetLid:.28*r-.09*brow,yaw:e?.8:-.79,purse:contact*2})
 if(N===18){p.purse=.4;p.brow=sm*.22}
 if(k===pack&&N===3){p.down+=.68*U(188,210,262,286)}
 if(N===18||N===8||N===9||N===5){
  const read=N===18?ease(e?2586:2576,e?2591:2581,i):N===8?ease(e?965:946,e?975:956,i)*ease(1059,1031,i):N===9?U(1081,1094,1192,1220):1-B(504,535)
  p.down=mix(p.down,1.58,read);p.look=mix(p.look,e?.66:.03,read)
 }
 if(N===3&&e)p.look-=.52*U(188,210,262,286)
 if(N===5||N===8||N===9||N===18){
  if(!e)p.down+=.74*reading
 }
 if(!e&&refined){
  const cue=(a,b,c,d)=>ease(a,b,i)-ease(c,d,i)
  p.intent=({2:cue(94,103,114,128),3:.68*cue(206,216,238,266),5:cue(528,543,557,571),
   6:.7*cue(694,708,727,746),8:cue(1029,1038,1053,1070),9:.78*cue(1081,1091,1111,1128),
   12:.45*cue(1535,1553,1574,1599),15:.58*cue(2261,2284,2303,2328),18:.72*cue(2574,2581,2588,2599)})[N]||0
  if(N===5){
   const turn=ease(523,529,i)
   p.look=mix(.08-.15*cue(456,460,475,480),-.83,turn);p.down=mix(1.95,.36,turn)
  }
  if(N===18){
   const turn=ease(2576,2580,i)
   p.look=mix(-.8+.085*cue(2552,2555,2569,2572),.07,turn);p.down=mix(.32,2.06,turn)
  }
 }
 if(N===1)return lightPair(e,p,k,j,fx,fy,rot)
 const ox=e?155:178,oy=e?201:208
 save(x+4.4*Math.tanh(dx/12),y+3.1*Math.tanh(dy/7),1.6*Math.tanh(a/6),s)
 c.translate(-ox,-oy)
 c.imageSmoothingQuality='high'
 if(e&&refineEmma){p.contact=contact;emmaBody(k,j,cell(k,j),fx,fy,rot)}
 else if(!e&&refined)paperHair(cell(k,j),fx,fy,rot)
 else c.drawImage(cell(k,j),0,0)
 const scale=e?1.245:1.17
 const angle=rot+(e?-6:3)
 const offset=spin((e?20:-15.45)*scale,(e?-47.085*1.035:-60.215)*scale,angle*degree)
 const ax=fx-offset[0],ay=fy-offset[1]
 m.lipXY=duo.draw(p,ax,ay,angle,scale)
 if(!e&&refined)lockFlow(fx,fy,rot)
 metrics[m.id]=[...m.lipXY,angle,...p.mouth,k,j]
 if(k===smoking||k===resting){
  if(k===smoking&&j>=36&&j<=60){
   save()
   const {end:u,ey:v,tip:X,ty:Y}=cig
   line('M'+(u+1)+' '+(v+1)+'L'+(X-1)+' '+(Y+2),'#ebdfd4',4.2)
   restore()
  }
  emberV(cig.tip-1,cig.ty+1,.13+.83*contact,4.4)
 }
 if(reading>0){
  glow(155,260,116,'rgba(118,190,255,'+.27*reading+')')
  glow(154,203,68,'rgba(124,198,255,'+.12*reading+')')
 }
 restore()
}
playHands=function(){
 for(const m of cast){
  if(role[N][m.id])playFlow(m)
  else {torsoV(m);face(m)}
 }
 if(N===9)limb('other',0,440,-8+17*U(1101,1140,1203,1240),0,1.1)
}
