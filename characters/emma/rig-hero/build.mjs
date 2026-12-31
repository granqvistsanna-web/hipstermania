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
const parent={boots:'root',torso:'root',head:'torso',resting:'torso',upper:'torso',forearm:'upper',hand:'forearm'}
const bones=[{name:'root'}]
for(const [name,p] of Object.entries(parent)){
 const [x,y]=pivots[name],[a,b]=pivots[p]
 bones.push({name,parent:p,x:x-a,y:b-y})
}
const [rx,ry]=pivots.root
const wave={bones:{},slots:{}}
const rig={skeleton:{spine:'4.2.00',images:'./images/',fps:24,x:-rx,y:ry-2048,width:2048,height:2048},
 bones,slots:[{name:'boots'}],skins:[{name:'default',attachments:{}}],animations:{wave}}
const clips={wave:{duration:3,loop:true}}
const parts={},pages=[]
mkdirSync(resolve('.rig-hero/rigs'),{recursive:true})
mkdirSync(dir)
const save=(file,data)=>write(join(dir,file),data)
for(const slot of ['boots','torso','head','blink','resting','upper','forearm','hand']){
 const bone=slot==='blink'?'head':slot,[px,py]=pivots[bone]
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
 attach(rig,{name:slot,bone,x:left+width/2-px,y:py-top-height/2,...(slot==='boots'?{replace:true}:{above:rig.slots.at(-1).name})},width,height)
 if(slot==='blink')rig.slots.at(-1).color='ffffff00'
}
// Offsets in local degrees from Vinka frame 39. Ease into two diminishing waves.
function keys(bone,points){
 const rotate=[]
 for(let i=0;i<points.length-1;i++){
  const [a,u]=points[i],[b,v]=points[i+1]
  for(let f=a;f<b;f+=2) {
   const t=(f-a)/(b-a)
   rotate.push({time:f/24,value:+(u+(v-u)*t*t*(3-2*t)).toFixed(4)})
  }
 }
 rotate.push({time:3,value:points[0][1]})
 wave.bones[bone]={rotate}
}
keys('torso',[[0,0],[7,-.8],[22,1.9],[36,.9],[48,1.4],[65,-.25],[72,0]])
keys('head',[[0,0],[6,-3],[17,3.8],[29,1],[43,2.4],[60,-2],[70,0],[72,0]])
keys('resting',[[0,0],[10,1],[24,-.4],[39,.1],[51,-.25],[68,.3],[72,0]])
keys('upper',[[0,0],[8,-6],[18,10],[28,6],[37,9],[45,6],[53,7],[66,-1.5],[72,0]])
keys('forearm',[[0,0],[9,-7],[19,-3],[27,-19],[35,0],[43,-16],[51,-2],[59,-7],[68,1],[72,0]])
keys('hand',[[0,0],[10,-5],[20,12],[29,-12],[37,15],[45,-11],[53,9],[61,-4],[69,1],[72,0]])
for(const id of ['head','blink']){
 const k=id==='head'?1:0
 wave.slots[id]={alpha:[[0,k],[5.49,k],[5.51,1-k],[8.49,1-k],[8.51,k],[72,k]].map(([f,value])=>({time:f/24,value}))}
}
const review={bounds:[-rx,ry-2048,2048-rx,ry],floor:{slots:['boots'],y:0,tolerance:1},
 swaps:[['head','blink']],separate:[['hand','head'],['hand','blink']],
 contacts:[-78,78].map(x=>({clip:'wave',bone:'boots',point:[x,-502.5],from:0,to:3,floor:0,tolerance:.5})),
 seams:[['boots','torso','torso',180],['torso','resting','resting',50],['torso','upper','upper',60],['upper','forearm','forearm',50],['forearm','hand','hand',40]].map(([a,b,bone,radius])=>({a,b,bone,radius}))}
const guide={source:'characters/studio/Karaktarsstudio.html · Emma, Vinka, Efter, frame 39',pivots,review}
const atlas=pages.join('\n')
const audit={id,sourceKind:'regions',parts,rigSha256:sha256(json(rig)),clipsSha256:sha256(json(clips)),
 atlasSha256:sha256(atlas),bundleGuideSha256:sha256(json(guide)),masterSha256:sha256(read(join(src,'source.png'))),
 rest:{changedPixels:null,comparison:'Individual canvas layers from the studio.'}}
for(const [file,data] of Object.entries({'guide.json':guide,'audit.json':audit,'rig.json':rig,'rig.atlas':atlas,'clips.json':clips}))save(file,data)
