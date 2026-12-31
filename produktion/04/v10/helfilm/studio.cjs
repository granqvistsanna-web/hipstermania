// Återanvänd höjdstudion i v6 med samma lager som i den liggande tagningen.
const fs=require('node:fs'),path=require('node:path')
const root=path.resolve(__dirname,'../../../..')
const dir=root+'/produktion/04/v6/granskning'
const read=p=>fs.readFileSync(p,'utf8')
const studio=root+'/produktion/04/fortsattning/polish/Hojdstudio.html'
const base=dir+'/../atelje/'
const door=require(dir+'/tider.json')
const span=door.end-door.start
let html=require(base+'lager.cjs')(read(studio).replace(/data:audio[^"']+/,' '),root)
html=require(base+'ingrid/lager.cjs')(html,root)
html=require(base+'balans/lager.cjs').studio(html,root)
function edit(before,after){
 if(!html.includes(before))throw Error('Stående kamera saknar '+before)
 html=html.replace(before,()=>after)
}
const captions=require(path.join(root,'renders/helfilm10',process.env.TAJT==='1'?'tajt':'','text.json'))
if(process.env.SAMREGI==='1')require('./samregi/text.cjs')(captions)
const wide=false
// Injicera den stående kameran före bakgrundspasset, efter ordinarie zoom.
// Ändringarna gäller bara för den här renderingen.
{
 edit('else late(opt)','else if(flags.omtag)dorren(flags.u,opt,frameData(k),pinch);else late(opt)')
 edit('if(!after&&!close)advice(r)','')
}

// Låt Ingrid sänka det böjda kortet ut ur bild innan motbilden.
edit('[4178,536,207,-21],[4252,532,220,-13]', '[4178,497,218,-19],[4200,499,222,-18],[4221,514,272,-3],[4252,527,349,23]')
edit('[3786,544,198,-22]', '[3786,551.76495,198,-22]')
edit('r.contact?.corner?.x-544','r.contact?.corner?.x-(f===3786?551.76495:544)')
if(!wide){
edit('function layer(id){',`function layer(id){
 if(id==='bg'&&options.mobile)mobil.rig(output,options.clock,options.u)
 if(pass==='bg'&&options.mobile)mobil.wall(c,options.clock)`)
edit('S(0,0,0,c.canvas.width/960)',`if(options.mobile)S(-290*c.canvas.width/420,0,0,c.canvas.width/420)
 else S(0,0,0,c.canvas.width/960)`)
edit("'#10152c63']],960,540)","'#10152c63']],960,flags.mobile?750:540)")
edit("c.drawImage(paper,0,0,960,540)","c.drawImage(paper,0,0,960,options.mobile?750:540)")
edit('portrait(0,-17,151','portrait(0,89,151')
edit('portrait(768,627,162','portrait(768,526,162')
edit("const origins=foreground(f,on('smokers'))",`if(options.mobile){
 const g=c.createLinearGradient(0,524,0,750)
 g.addColorStop(0,'#2d2332');g.addColorStop(1,'#19152a')
 shape('M280 539L722 526V755H280Z',g)
 S();c.globalAlpha=doorOpen(f)
 shape('M345 537L662 528 850 755H140Z','#ffb74c38')
 pen('M345 537L140 708M662 528L780 622','#ffce784d',1.3);R()
 for(let n=0;n<1700;n++){
   const x=290+rand(n)*420,y=540+rand(n+9)*210
   box(x,y,rand(n+300)*5,.76,n%2?'#ffab7b20':'#140f2033')
 }
 pen('M275 541L723 526M275 546L730 531','#1b1524',3)
 pen('M275 539L723 524M275 548L730 533','#bf835f91',1.6)
 for(let n=0;n<25;n++)oval(291+rand(n)*418,540+rand(n+23)*90,1+rand(n+33)*4,1.3,n%2?'#a56231':'#653830',n)
 S(166,347,0,.70)
 }
 const origins=foreground(f,on('smokers'))`)
edit('options.lighting?.street(c,doorOpen(f))',`if(options.mobile){R();mobil.texture(c)}
 options.lighting?.street(c,doorOpen(f))`)
}
edit('if(options.bagInsert&&!e)', 'if(options.mobile&&!p.fullHeight)lyft.hip(e,path,line);if(options.bagInsert&&!e)')
edit("const neck=P('M-13 22", "if(options.mobile&&!p.fullHeight)lyft.hem(e,path,line);const neck=P('M-13 22")
async function setup(browser,custom){
 const page=await browser.newPage()
 page.on('pageerror',e=>console.error(e.message))
 await page.setContent(custom.studio(html),{timeout:120000})
 await page.evaluate(()=>window.inspectorReady)
 await page.addScriptTag({path:dir+'/lyft.js'})
 await page.addScriptTag({path:__dirname+'/kamera.js'})
 const preview=process.argv[2]==='mini'
 await require(dir+'/load-door.cjs')(page,preview)
 await page.evaluate(({preview,captions,door,span})=>{
  stage.width=preview?432:1080;stage.height=preview?768:1920
  window.endCaption=()=>{
   const sub=captions.find(([a,b])=>window.outputFrame>=a&&window.outputFrame<b)?.[2]
   if(sub)mobil.text(out,sub,1490)
  }
  window.endShot=f=>{
   out.resetTransform()
   out.clearRect(0,0,stage.width,stage.height)
   const txt=captions.find(([a,b])=>window.outputFrame>=a&&window.outputFrame<b)?.[2]
   pubFilm(f,txt)
   return stage.toDataURL('image/jpeg',.965).split(',')[1]
  }
  window.pic=f=>{
   out.clearRect(0,0,stage.width,stage.height)
   const local=f-3614
   let frame=f,u,omtag=false
   if(local>=0&&local<span){
    u=local+door.start
    const [start,src,play,take]=door.shots.findLast(row=>row[0]<=u)
    frame=src+(play?u-start:0)
    omtag=take
   }else if(local>=span)frame=4178+local-span
   window.filmFrame=f
   revision.display(frame,{mobile:true,u,omtag,contact:{}})
   atelje.finish(out,f)
   const sub=captions.find(([a,b])=>window.outputFrame>=a&&window.outputFrame<b)?.[2]
   mobil.caption(out,frame,sub,u)
   return stage.toDataURL('image/jpeg',.965).split(',')[1]
  }
 },{preview,captions,door,span})
 await page.evaluate(t=>{window.timing=t},require(root+'/produktion/04/4g/tider.json'))
 const balance=require(base+'balans/lager.cjs')
 const pub=require('../../staende/pub.cjs')(balance.pub(read(root+'/scenes/film/sejdeln.js')).replace('openingRig.print(','revision.print('),true)
 await page.addScriptTag({content:custom.pub?custom.pub(pub):pub})
 await custom.install(page)
 return page
}
module.exports={setup}
