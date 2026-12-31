// Adapt the studio's pre-separated regions to Rig Hero's layered bundle format.
import {readFileSync as read, mkdirSync} from 'node:fs'
import {join,resolve} from 'node:path'
import {createRequire} from 'node:module'
import {page} from '../../../.agents/skills/rig-hero/scripts/lib/rig.mjs'
import {attach} from '../../../.agents/skills/rig-hero/scripts/lib/equip.mjs'
import {write,json,sha256,name} from '../../../.agents/skills/rig-hero/scripts/lib/core.mjs'
const sharp=createRequire(import.meta.url)('sharp')
const src=resolve(process.argv[2]),id=name(process.argv[3]),dir=resolve('.rig-hero/rigs',id)
const {pivots}=JSON.parse(read(join(src,'studio.json')))
const parent={legs:'root',torso:'root',head:'torso',resting:'torso',upper:'torso',forearm:'upper',hand:'forearm'}
const bones=[{name:'root'}]
for(const [name,p] of Object.entries(parent)){
 const [x,y]=pivots[name],[a,b]=pivots[p]
 bones.push({name,parent:p,x:x-a,y:b-y})
}
const [rx,ry]=pivots.root
const e=process.argv[4]==='E'
const heads=['head','blink','glance','smile','grin'],hands=['hand','point','peace','fist']
const rig={skeleton:{spine:'4.2.00',images:'./images/',fps:24,x:-rx,y:ry-2048,width:2048,height:2048},
 bones,slots:[{name:'legs'}],skins:[{name:'default',attachments:{}}],animations:{}}
const clips={}
const parts={},pages=[]
mkdirSync(resolve('.rig-hero/rigs'),{recursive:true})
mkdirSync(dir)
const save=(file,data)=>write(join(dir,file),data)
for(const slot of ['legs','torso',...heads,'resting','upper','forearm',...hands]){
 const bone=heads.includes(slot)?'head':hands.includes(slot)?'hand':slot,[px,py]=pivots[bone]
 const rgba=await sharp(join(src,slot+'.png')).raw().toBuffer()
 let l=2048,t=2048,r=0,b=0
 for(let i=0;i<2048*2048;i++)if(rgba[i*4+3]){
  const x=i%2048,y=i>>11
  l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y)
 }
 const width=r-l+5,height=b-t+5,left=l-2,top=t-2
 const png=await sharp(join(src,slot+'.png')).extract({left,top,width,height}).png().toBuffer()
 save('images/'+slot+'.png',png)
 parts[slot]={sha256:sha256(png),left,top,width,height}
 pages.push(page(slot,width,height))
 attach(rig,{name:slot,bone,x:left+width/2-px,y:py-top-height/2,...(slot==='legs'?{replace:true}:{above:rig.slots.at(-1).name})},width,height)
 if(slot!==bone)rig.slots.at(-1).color='ffffff00'
}
// Three independent 72-frame gestures. All start and return to the same neutral raised palm.
function move(label,rotations,face,gesture=[]){
 const act={bones:{},slots:{}}
 clips[label]={duration:3,loop:true}
 rig.animations[label]=act
 for(const [bone,pts] of Object.entries(rotations)){
  const rotate=[],points=[[0,0],...pts,[72,0]]
  for(let i=1;i<points.length;i++){
   const [a,u]=points[i-1],[b,v]=points[i]
   for(let f=a;f<b;f+=2){
    const t=(f-a)/(b-a)
    rotate.push({time:f/24,value:+(u+(v-u)*t*t*(3-2*t)).toFixed(4)})
   }
  }
  rotate.push({time:3,value:0})
  act.bones[bone]={rotate}
 }
 // Preserve a single visible drawing at each integer frame.
 for(const [group,switches] of [[heads,face],[hands,gesture]]){
  for(const name of group){
   let value=Number(name===group[0])
   const alpha=[{time:0,value}]
   for(const [frame,next] of switches){
    if(value===Number(next===name))continue
    alpha.push({time:(frame-.51)/24,value})
    value=Number(next===name)
    alpha.push({time:(frame-.49)/24,value})
   }
   if(value!==alpha[0].value)throw Error('Open loop '+name)
   alpha.push({time:3,value})
   act.slots[name]={alpha}
  }
 }
}
const rest=e?[[9,.6],[26,-.35],[41,.5],[58,.15]]:[[14,1.1],[31,.5],[45,1.3],[58,.5]]
move('wave',e?{
 torso:[[7,-.8],[22,1.9],[36,.9],[48,1.4],[65,-.25]],
 head:[[6,-3],[17,3.8],[29,1],[43,2.4],[60,-2],[70,0]],resting:rest,
 upper:[[8,-6],[18,10],[28,6],[37,9],[45,6],[53,7],[66,-1.5]],
 forearm:[[9,-7],[19,-3],[27,-19],[35,0],[43,-16],[51,-2],[59,-7],[68,1]],
 hand:[[10,-5],[20,12],[29,-12],[37,15],[45,-11],[53,9],[61,-4],[69,1]]
}:{
 torso:[[12,1.2],[27,-2],[47,-.6],[64,.5]],head:[[8,1],[20,-6],[36,-2],[54,-5],[65,1]],resting:rest,
 upper:[[11,-3],[22,10],[34,6],[44,12],[57,8],[66,-1]],
 forearm:[[13,-9],[25,0],[35,-20],[46,-2],[56,-15],[65,0]],
 hand:[[14,-8],[27,13],[37,-11],[48,15],[58,-6],[66,4]]
},e?[[6,'blink'],[9,'head'],[18,'smile'],[59,'head']]:[[13,'blink'],[16,'head'],[26,'smile'],[61,'head']])
// Sideways glance, fold in first, extend the index and rebound.
const delay=e?0:6
const shift=pts=>pts.map(([f,v])=>[f+delay,v])
move('point',{
 torso:shift([[8,1],[21,-2],[30,-1.3],[41,-2],[57,.5]]),
 head:shift([[7,-4],[18,e?-5:-12],[26,e?-2:-8],[42,e?-4:-10],[59,2]]),resting:rest,
 upper:shift([[9,-8],[21,16],[29,12],[39,15],[49,8],[59,-4]]),
 forearm:shift([[9,10],[21,-78],[29,-73],[39,-78],[49,-69],[60,4]]),
 hand:shift([[8,8],[18,-13],[24,-9],[36,-11],[47,-9],[59,9]])
},shift([[4,'glance'],[50,'blink'],[53,'head']]),shift([[9,'fist'],[14,'point'],[53,'fist'],[59,'hand']]))
move('peace',{
 torso:[[8,1],[23,e?-5:-4],[34,-3.6],[52,-4.6],[66,.5]],
 head:[[9,2],[22,e?-5:-10],[34,e?-1:-8],[48,e?-5:-14],[63,1]],resting:rest,
 upper:[[7,-10],[21,15],[33,11],[47,14],[62,-3]],
 forearm:[[8,-6],[24,-11],[36,-16],[48,-10],[62,0]],
 hand:[[10,-4],[25,8],[34,-6],[49,11],[60,-3]]
},e?[[10,'smile'],[32,'grin'],[52,'smile'],[61,'head']]:[[5,'blink'],[8,'head'],[18,'smile'],[39,'grin'],[55,'smile'],[63,'head']],
 e?[[6,'fist'],[12,'point'],[17,'peace'],[56,'fist'],[61,'hand']]:[[12,'fist'],[18,'peace'],[58,'hand']])
const review={
 bounds:[-rx,ry-2048,2048-rx,ry],floor:{slots:['legs'],y:0,tolerance:1},
 separate:hands.flatMap(h=>heads.map(face=>[h,face])),
 contacts:Object.keys(clips).flatMap(clip=>[-1,1].map(d=>({clip,bone:'legs',point:[d*(e?78:120),pivots.legs[1]-ry],from:0,to:3,floor:0,tolerance:.5}))),
 seams:[['legs','torso','torso',180],['torso','resting','resting',50],['torso','upper','upper',60],['upper','forearm','forearm',50],
 ...hands.map(h=>['forearm',h,'hand',40]),...heads.map(h=>['torso',h,'head',45])].map(([a,b,bone,radius])=>({a,b,bone,radius}))}
const guide={source:'characters/studio/Karaktarsstudio.html · '+(e?'Emma':'Ingrid')+', Vinka, Efter, frame 39',pivots,review}
const atlas=pages.join('\n')
const audit={id,sourceKind:'regions',parts,rigSha256:sha256(json(rig)),clipsSha256:sha256(json(clips)),
 atlasSha256:sha256(atlas),bundleGuideSha256:sha256(json(guide)),masterSha256:sha256(read(join(src,'source.png'))),
 rest:{changedPixels:null,comparison:'Individual canvas layers from the studio.'}}
for(const [file,data] of Object.entries({'guide.json':guide,'audit.json':audit,'rig.json':rig,'rig.atlas':atlas,'clips.json':clips}))save(file,data)
