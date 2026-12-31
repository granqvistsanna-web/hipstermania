// Bara bild 18. Använd hybridfilmens ordinarie spel, ljudklocka och lagerordning.
const baseTorso=torsoV,baseFace=face,baseSetting=setting
const cells=new Map()
function loadTorso(n,rgba,x,y){
 const progress=(x-181.6)/52.6
 const neckX=149+22*progress,neckY=227-progress*2
 const b=surface(360,640),ctx=b.getContext('2d')
 const data=new Uint8ClampedArray(Uint8Array.from(atob(rgba),v=>v.charCodeAt(0)))
 // Skär ovanför kragen. Avlägsna även hårspetsen över den bortre axeln.
 for(let j=0;j<360*640;j++){
  const u=j%360,v=Math.floor(j/360),i=4*j
  if(v<220+Math.max(0,u-neckX-26)*.51){data[i+3]=0;continue}
  if(!data[i+3])continue
  const side=clamp((u-58)/172)
  const rim=clamp((72-u)/42)*.07
  const shadow=clamp(1-Math.hypot((u-neckX)/68,(v-217)/53))*.34
  const shade=.83-side*.14+rim-shadow
  if(data[i]>172&&v<249){data[i]=83;data[i+1]=25;data[i+2]=38}
  else {data[i]*=shade;data[i+1]*=shade*.94;data[i+2]=data[i+2]*(shade+.12)+3}
 }
 ctx.putImageData(new ImageData(data,360,640),0,0)
 cells.set(n,{b,progress,neckX,neckY,x,y})
}
// Blockera inte fonden med den tidigare tröjans rektangel under räcket.
setting=function(){
 const em=by('E'),old=em.body
 em.body=null;try{baseSetting()}finally{em.body=old}
}
// Blicken går ned före lutningen. Använd några extra källrutor för att landa.
const timeline=[32,34,36,37,39,40,42,43,45,47,50,53,55,57,59,61]
const sourceFrame=i=>timeline[Math.max(0,Math.min(timeline.length-1,i-2588))]
const flowLeft=82,flowTop=24,sx=1.135,sy=1.13
torsoV=function(m){
 if(m.id!=='E')return baseTorso(m)
 const {b}=cells.get(sourceFrame(metrics.index))
 save();c.imageSmoothingQuality='high';c.drawImage(b,flowLeft,flowTop,360*sx,640*sy);restore()
}
face=function(m){
 if(m.id!=='E')return baseFace(m)
 const n=sourceFrame(metrics.index),{x,y,progress:t,neckX,neckY}=cells.get(n)
 const p=duoPose[0]
 const [dx,dy,a,look,down,blink,brow,sm,weight,roll,mouth]=m.keys
 const nod=ease(2585,2590,metrics.index)
 Object.assign(p,{mouth,jaw:mouth[0]*.22,blink,smile:sm,inflect:.12*sm,brow:sm*.22,
   look:.79+look+.18*nod,down:-.43+down-.25*t,squint:.06,offsetLid:.28-.09*brow,yaw:.8,purse:.4})
 const u=250+.48*dx+.94*(x-181.6),v=273+.44*dy+.85*(y-150.1)
 const angle=-4+a*.44+15*t
 const root=flowLeft+neckX*sx,base=flowTop+neckY*sy
 const tip=u+10+15*t
 const neck='M'+(root-24)+' '+(base-1)+'Q'+(root-5)+' '+(base+30+7*t)+' '+(root+22)+' '+(base+7+3*t)+'L'+(tip+17)+' '+(v-37)+'H'+(tip-24)+'Z'
 oval(root,base+10,23,11,"#571a26");fill(neck,grad(root,base+20,tip,v-17,'#d5735d','#b85449','#80343a'))
 m.lipXY=duo.draw(p,u,v,angle,1.23)
 metrics.E=[...m.lipXY,angle,...mouth]
 metrics.source=n
}
