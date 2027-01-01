const base=require('../finish/rigg.cjs')
const path=require('node:path')
function studio(html,root){
 let s=base.studio(html,root)
 function set(a,b){
  if(!s.includes(a))throw Error('Missing rig anchor '+a)
  s=s.replace(a,()=>b)
 }
 // In a pinch the card dictates the thumb pad, never the angle of the elbow.
 const start=s.indexOf('    const roll=actor.roll*rad'),end=s.indexOf('   const arm={...actor,insert:true}',start)
 if(start<0||end<0)throw Error('Card')
 s=s.slice(0,start)+`    actor=kinetic.press(actor,wr,tilt)
   }
`+s.slice(end)
 set('const tilt=press?angle*.48:angle*.65','const tilt=press?kinetic.tilt(angle):angle*.65')
 set('const arm={...actor,insert:true}', 'const arm={...actor,insert:true,pinch:tilt,grasp:d}')
 set('if(p.cardElbow)elbow.splice(0,2,...p.cardElbow)','')
 set('if(p.knockElbow)elbow.splice(0,2,...p.knockElbow)',`if(p.knockElbow)elbow.splice(0,2,...p.knockElbow)
  kinetic.solve(p,s,elbow,wr,d,rest,free,back,guidedElbow)`)
 set('sleeve(p,d,wr,-d)\n   S(...wr,a,dir,1)',`p.canGrip={dir,a,axis,k}
   sleeve(p,d,wr,-d)
   delete p.canGrip
   S(...wr,a,dir,1)`)
 set('sleeve(p,d,[x,y],-d);hand(x,y,dir,a,spread,pose)',`p.intent=a+(dir===1?0:180)
  sleeve(p,d,[x,y],-d)
  delete p.intent
  hand(x,y,dir,kinetic.gesture(a,dir,p.handAxis),spread,pose)`)
 // The knock drawing points about 58 degrees above horizontal.
 // Reorient the fist on the return stroke without moving the knuckle hits.
 set('S(x,wristY,rot,unit);c.translate(-220,-308);c.clip(outline)',
     'S(x,wristY,rot+ease(202,268,wristY)*(58+arm.handAxis-rot),unit);c.translate(-220,-308);c.clip(outline)')
 set('const x=tipX-dx,y=tipY-dy',`const drift=kinetic.withdraw()
  const x=tipX-dx+drift[0],y=tipY-dy+drift[1]`)
 set('const tilt=press?kinetic.tilt(angle):angle*.65','const tilt=press?kinetic.tilt(angle):angle*.65+(actor?24:0)')
 set('finishLight.cast(c,id);pool','finishLight.cast(c,id);kinetic.light(c,id);pool')
 set('samspel.ljus(c,id);finishLight.cast(c,id)','samspel.ljus(c,id);finishLight.cast(c,id);kinetic.light(c,id)')
 // Take the can from the near side. Separate the palms along the
 // cylinder, with fingers releasing only after both contacts are made.
 set("const a=p.role==='E'&&p.exchange&&d===1?axis-78*ease(4748,4762,window.outputFrame):axis",
    `if(p.exchange)dir=d
  const a=axis+kinetic.release(p,d)`)
 set('e.e-27,e.f-60,i.e+27,i.f-25','e.e+27,e.f-60,i.e-27,i.f-25')
 set('[3710,397,274,-2],[3719,382,251,-4]', '[3710,343,261,-2],[3719,339,246,-4]')
 set('const left=[x-117*(1-reach),y+57*(1-reach)', 'const left=[x-38*(1-reach),y+34*(1-reach)')
 set('const cardX=428+98*ease(3710,3759,f)','const cardX=428+39*ease(3710,3759,f)')
 set('[3750,385,200,2],[3756,408,248,22],[3763,404,313,42]', '[3750,348,233,2],[3756,337,275,13],[3763,336,318,21]')
 set('[3743,317,211,-7],[3747,353,191,-9]', '[3743,316,220,-7],[3747,337,217,-9]')
 set('const right=[x+148*(1-reach),y+93*(1-reach)', 'const right=[x+118*(1-reach),y+73*(1-reach)')
 set('const left=u<=93?[x,y,a,1,46+14*reach]:[320-66*release,232+117*release', 'const left=u<=93?[x,y,a,1,46+14*reach]:[320-18*release,232+97*release')
 set('b.x-38,273+lean*18', 'b.x-38+27*(ease(2998,3019,window.outputFrame)-ease(3052,3064,window.outputFrame)),273+lean*18')
 set('a.x+77+14*k,375-61*k,76-64*k', 'a.x+67+7*k,375-70*k,76-122*k')
 set('studioSleeve(arm,e,true)','kinetic.record(p,s,elbowNow,wr,d,"acting");studioSleeve(arm,e,true)')
 // Replace the stock mitten in both copies of the shared hand library.
 s=s.replaceAll('function simpleGrip(){',`function simpleGrip(){
  return kinetic.grip(path,line)
`)
 s=s.replaceAll('function simpleHand(hand,open,second,rest){',`function simpleHand(hand,open,second,rest){
 if(hand==='soft'&&rest||hand==='open')return kinetic.hand(path,line,hand,open)`)
 return s
}
function door(){
 let s=base.door()
 const a=s.indexOf('    r.bone([hx,hy]'),b=s.indexOf('   }\n   p.fullHeight',a)
 if(a<0||b<0)throw Error('feet')
 s=s.slice(0,a)+`    kinetic.leg(r,emma,front,knee,hx,hy,ax,ay,rise,lift,cloth,n)
`+s.slice(b)
 s=s.replace('i.x+=bend+(reply?16:0)', 'i.x+=bend+(reply?-12:-8)')
 s=s.replace('const thumb=pinch(r,cx,cy,a,1,0,1,i)',`const slip=kinetic.withdraw()
  const thumb=pinch(r,cx+slip[0],cy+slip[1],a,1,0,1,i)`)
 s=s.replace('plastic(cx,cy,a)','plastic(cx+slip[0],cy+slip[1],a)').replace('corner.x-x,corner.y-y','corner.x-x-slip[0],corner.y-y-slip[1]')
 s=s.replace('42+49*open+6*dip','42+23*open+4*dip').replace('54-43*open+13*dip-12','54-17*open+13*dip-9')
 return s.replace('const cx=p.x+90,cy=p.y+73-19*lift+finishLight.sway(1)',`const cx=p.x+133+7*dip-7*lift,cy=p.y+92-18*lift+finishLight.sway(1)`)
}
async function installShoes(page){
 await base.installShoes(page)
 const sharp=require('sharp'),images=[]
 for(const [role,left,top] of [['emma',820,475],['ingrid',805,775]]){
  const file=path.resolve(__dirname,'../../../../../characters',role,'sheets/rigg/01-Modell.png')
  const crop=await sharp(file).extract({left,top,width:120,height:125}).png().toBuffer()
  images.push('data:image/png;base64,'+crop.toString('base64'))
 }
 await page.evaluate(async list=>{
  kinetic.profiles=await Promise.all(list.map(async url=>{const img=new Image();img.src=url;await img.decode();return img}))
 },images)
}
module.exports={...base,studio,door,installShoes}

