const fs=require('node:fs'),path=require('node:path')
const base=require('../kontinuitet/rigg.cjs')
const chars=path.resolve(__dirname,'../../../../../characters')
const emma=require(chars+'/studio/emma.cjs')
const ingrid=require(chars+'/studio/ingrid.cjs')
const rig=fs.readFileSync(chars+'/studio/rigg.js','utf8')
function part(a,b){
 const i=rig.indexOf(a),j=rig.indexOf(b,i+1)
 if(i<0||j<0)throw Error('Saknas i karaktärsstudion '+a)
 return rig.slice(i,j)
}
function edit(src,from,to){
 if(!src.includes(from))throw Error('Saknar filmankare '+from)
 return src.replace(from,()=>to)
}
function studio(html,root,parent=base){
 let src=ingrid.style(emma.style(parent.studio(html,root)))
 const set=(a,b)=>{src=edit(src,a,b)}
 set('lips(p,x,y,.68,a)',"lips({...p,lipstick:'red'},x,y,.68,a)")
 set('lips(p,0,0,.64,2*y)',"lips({...p,lipstick:'pink'},0,0,.64,2*y)")
 // Identiska konturer och ledgränser i studion och filmen.
 const arm=part('function guidedElbow','function sample')+part('function emmaSkirt','function bodyDraw')+
   part('function sleeve(a','function drawFigure').replace('function sleeve(a','function studioSleeve(a')
 const fitted='function fittedSleeve(p,d,wr,back){'
 set(fitted,arm+'\n'+fitted)
 set('seam:[177,164,143,.28]', 'skirt:[41,40,39,.68],seam:[177,164,143,.28]')
 set("texture('jean',",`const paperSeed=seed
  texture('skirt','#292827',actors.originalE,[253,325,129,160],.3)
  seed=paperSeed
  texture('jean',`)
 set('if(options.mobile&&!p.fullHeight)lyft.hip(e,path,line);',
   'if(e)emmaSkirt(p.roll,!!p.fullHeight);else if(options.mobile&&!p.fullHeight)lyft.hip(false,path,line);')
 set('duo.torso(c,e,p,mat);',`
  S()
  if(e)c.clip(P('M-100 -30H100V157H-100Z'))
  duo.torso(c,e,p,mat);R()
  if(e){
   S(0,-65);lyft.hem(true,path,line);R()
   path('M-67 139Q-14 143 29 129L-14 144L-64 149Z','#56092447')
  }`)
 set('if(options.mobile&&!p.fullHeight)lyft.hem','if(!e&&options.mobile&&!p.fullHeight)lyft.hem')
 set('c.rotate(side*(p.brow||0)*.014)','c.rotate((side*(p.brow||0)-2)*.014)')
 set('s*(p.brow||0)*Math.PI/180','(s*(p.brow||0)+4)*Math.PI/180')
 // Behåll regins handledsmål, kortets och knogarnas låsta kontakter.
 set('p.free?.wrist||[p.x+d*93,p.y+201]',`p.free?.wrist||[p.x+d*(p.role==='E'?80:76)-1.6*p.roll,
   p.y+(p.role==='E'?218:210)+d+d*p.roll]`)
 set('const {s,elbow,z,free,ez}=armPose(p,d,wr,back)',`
  const rest=back&&!p.free
  const rig=rest?{...p,shoulders:{[d]:[-d*(e?8:6),(e?7:4)+d*.8]}}:p
  const joint=armPose(rig,d,wr,back)
  const {s,z,free,ez}=joint
  const goal=rest?[p.x+d*(e?72:73)-1.25*p.roll,p.y+(e?130:125)+d*p.roll]:
     [joint.elbow[0]-d*3,joint.elbow[1]+3]
  const elbow=free?joint.elbow:guidedElbow(s,wr,goal)`)
 set('if(hands&&!back)p.handAxis=yaw/rad',`if(hands&&!back)p.handAxis=yaw/rad
  if(!free){
   const a={s,elbow,wr,d,axis:yaw/rad,rest}
   studioSleeve(a,e,true)
   if(rest)drawHand({...a,angle:a.axis+90+d*(e?12:9),hand:'soft'},true)
   else{
    if(p.insert||p.seat)p.cuff=yaw
    if(!p.insert&&!(p.seat&&p.exchange)){
     S(...wr,a.axis);line('M'+(-6+10*(p.seat||0))+' 0H4','skin',17);R()
    }
   }
   return
  }`)
 // Specialritade kontaktlager kan gå framför bålen eller under mudden.
 set('path(edge,cloth)\n   if(!back||free)',`path(edge,cloth)
   S();c.clip(edge);c.scale(d,1)
   path('M-23 -4Q-18 6 -4 12L-17 8L-11 20L-23 13Z',e?'#49092391':'#11254180')
   if(!e)line('M15 5L12 '+end+'M17 7L14 '+end,'#dcbd9266',1.1)
   R()
   if(!back||free)`)
 set('if(pull)line(\'M-17 1',`if(!e)O(10*d,-rib/2,2.4,2.4,'bone')
    if(pull)line('M-17 1`)
 const grip='function grip(p,dir,rotation,frame,back){'
 set(grip,part('function simpleHand','function drawHand')+grip)
 set('heel(rotation)',`heel(rotation)
   if(!back&&!p.exchange&&!p.insert){
    const pressure=sat(p.pressure??p.squeeze??.18)
    S(0,0,0,1+.12*sat(p.spread||0)-.045*pressure,1+.04*pressure)
    simpleGrip();R();return
   }`)
 set('heel(axis)\n   if(style===2',`heel(axis)
   if(['two','index','open','flat'].includes(pose)){
    const hand=pose==='index'?'point':pose==='two'?'two':'open'
    S(0,0,90,pose==='flat'?.82:1,1)
    simpleHand(hand,hand==='open'?s:1,1,false);R();return
   }
   if(style===2`)
 return src
}
async function installShoes(page){
 const sharp=require('sharp'),images=[]
 for(const [id,left,top,width] of [['emma',150,480,180],['ingrid',130,780,240]]){
  const png=await sharp(chars+'/'+id+'/sheets/rigg/01-Modell.png').extract({left,top,width,height:120}).png().toBuffer()
  images.push('data:image/png;base64,'+png.toString('base64'))
 }
 images.push('data:image/png;base64,'+fs.readFileSync(chars+'/studio/emma-pin.png','base64'))
 await page.evaluate(async images=>{
  window.shoes=await Promise.all(images.map(async src=>{const img=new Image();img.src=src;await img.decode();return img}))
 },images)
 await page.addScriptTag({content:`(()=>{
  (${emma.installPin})(shoes[2])
  ${part('const bootMask','const soleY')}
  const masks=[new Path2D(bootMask),new Path2D(sneakerMask)]
  window.filmShoe=(ctx,e,d)=>{
   const i=e?0:1,img=shoes[i],w=img.width*5,mid=e?481:625
   ctx.save();ctx.scale(e?.218:.202,e?.163:.19)
   ctx.translate(-(e?d<0?352:611:d<0?462:784),e?-564:-542)
   ctx.beginPath();ctx.rect(d<0?0:mid,0,d<0?mid:w-mid,600)
   ctx.clip();ctx.clip(masks[i]);ctx.drawImage(img,0,0,w,600);ctx.restore()
  }
 })()`})
}
function door(parent=base){
 let s=parent.door()
 s=edit(s,"front?'#382337':'#271d2f'","front?'#201c24':'#131216'")
 const start=s.indexOf("    path('M-20 -34L17 -33"),end=s.indexOf('    R()',start)
 if(start<0||end<0)throw Error('Saknar steget')
 s=s.slice(0,start)+'    r.ctx().translate(0,25);window.filmShoe(r.ctx(),emma,side)\n'+s.slice(end)
 return edit(s,"'M-400 -220H400V202H-400Z'","emma?'M-400 -220H400V340H-400Z':'M-400 -220H400V202H-400Z'")
}
function pub(s){
 s=emma.jacket(s)
 s=edit(s,"if(!wide){\n   r.path('M-71 189","if(!wide&&!e){\n   r.path('M-71 189")
 s=edit(s,"'M-200 -200H200V202H-200Z'","e?'M-200 -200H200V520H-200Z':'M-200 -200H200V202H-200Z'")
 s=edit(s,'  const role=p.role\n  r.layer(role);c=r.ctx();S(x,y,0,s)','  const role=p.role; if(e)p.fullHeight=wide\n  r.layer(role);c=r.ctx();S(x,y,0,s)')
 s=edit(s,"34,25,e?'#302337'","34,25,e?'#19181b'")
 s=edit(s,"25,17,e?'#35233a'","25,17,e?'#19181b'")
 // Both versions of the walk anchor the sole at footX, footY.
 if(s.includes('streetShoe(e,d);R()'))return edit(s,'streetShoe(e,d);R()','window.filmShoe(c,e,d);R()')
 return edit(s,`S(footX,footY,0,d,1)
    draw('M-19 -41H18L21 -19Q39 -7 32 0H-19Z','#181524')
    pen('M-18 -3H31','#9f7258',4);R()`,`S(footX,footY);window.filmShoe(c,e,d);R()`)
}
module.exports={...base,studio,door,installShoes,pub}
