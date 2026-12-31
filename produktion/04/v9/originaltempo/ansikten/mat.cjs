const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const root=path.resolve(__dirname,'../../../../..'),work=path.join(root,'renders/faces04')
const timing=JSON.parse(fs.readFileSync(root+'/renders/tagning/hela.json'))
const edits=JSON.parse(fs.readFileSync(root+'/renders/tempo04/klipp.json'))
const spare=JSON.parse(fs.readFileSync(root+'/renders/tempo04/tider.json'))
for(const [a,b,i,j] of edits.reverse())timing.splice(a,b-a,...spare.slice(i,j))
fs.writeFileSync(work+'/tider.json',JSON.stringify(timing))
process.argv=[process.execPath,__filename,'mini','--balans','--wide']
const {setup}=require('../../../v6/atelje/render.cjs')
const edit=require('../lager.cjs')
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try{
 const pg=await setup(b,{studio:html=>edit(html,root).replace('  if(e)emmaHead(p);else ingridHead(p)',`  if(window.probe){window.probe[p.role]=[p.yaw,p.angle,p.headX,p.nod,p.down,p.look,p.blink,p.roll,p.x,p.y]}
  if(e)emmaHead(p);else ingridHead(p)`),async install(page){await page.addScriptTag({path:__dirname+'/../../arbetskopia/dorren.js'})}})
 const data=await pg.evaluate(rows=>{
  pic(50);pic(4010);pic(4301)
  stage.width=160;stage.height=90
  for(const name of ['drawImage','stroke','fill','fillRect','clearRect','clip','strokeRect','fillText','putImageData']) CanvasRenderingContext2D.prototype[name]=function(){}
  HTMLCanvasElement.prototype.toDataURL=()=>',x'
  return rows.map(([f,meta])=>{
   window.dub=meta||null;window.probe={}
   if(f>=0)pic(f)
   return window.probe
  })
 },timing)
 fs.writeFileSync(work+'/pose.json',JSON.stringify(data))
 console.log(data.length,data.filter(r=>r.E).length,data.filter(r=>r.I).length)
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
