const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs'),path=require('node:path')
const root=path.resolve(__dirname,'../../../../../..')
const tmp=path.join(root,'renders/3d/4B-02'),src=path.join(root,'scenes/film'),prod=path.join(root,'produktion/04/v4/kort')
fs.mkdirSync(tmp,{recursive:true})
const read=f=>fs.readFileSync(f,'utf8')
const mode=process.argv[2]||'plan'
const timing=JSON.parse(read(path.join(prod,'tider.json')))
function patch(s,a,b){
 if(!s.includes(a))throw Error('Kontrollera scenens källa vid '+a)
 return s.replace(a,b)
}
async function run(){
 const browser=await chromium.launch({args:['--allow-file-access-from-files']})
 try{
  const p=await browser.newPage()
  p.on('pageerror',console.error)
  // Assemble an isolated preview page so other shots keep their own timing.
  const localSet=require('./publik.cjs')(read(path.join(src,'set.js')),patch)
  const html=patch(read(path.join(src,'index.html')),'<title>',
   '<base href="'+pathToFileURL(src+path.sep).href+'"><title>')
  const preview=path.join(tmp,'preview.html')
  fs.writeFileSync(preview,patch(html,'<script src="set.js"></script>','<script>'+localSet+'</script>'))
  await p.goto(pathToFileURL(preview).href)
  await p.evaluate(()=>window.ready)
  await p.evaluate(data=>{Object.assign(movie,data);stage.width=1920;stage.height=1080;window.acting=[]},timing)
  let ensemble=patch(read(path.join(src,'ensemble.js')),'const ensemble=','window.paperStage=')
  if(mode==='plan'){
   // The acting function computes final expressions before its first body pass.
   // Skip background rendering only during pose capture.
   const start=ensemble.indexOf('  const [zoom,x,y]=t.cam',ensemble.indexOf('function direct('))
   const end=ensemble.indexOf('  act({layer',start)
   if(start<0||end<0)throw Error('Saknar sceningång')
   ensemble=ensemble.slice(0,start)+ensemble.slice(end)
  }else{
   ensemble=require('./tyg.cjs')(ensemble,patch)
   // Keep the finger creases stable as the palm unfolds.
   ensemble=patch(ensemble,'if(j&&spread<.72)line(', 'if(j)line(')
   ensemble=patch(ensemble,"path('M-12 -16L14 -9 12 9Q-4 12 -12 -2Z','#ad493c')",`
    const neckShadow='M-13 22L'+(-16+p.yaw*13)+' -28L'+(15+p.yaw*13)+' -27L12 21Q0 33 -13 22'
    c.save();c.clip(P(neckShadow))
    path('M-30 -30H30V5Q0 13 -30 -4Z','skinShadow')
    c.globalAlpha=.58;path('M-14 -16L-10 3 -12 23 -18 23Z','peach')
    c.restore()
   `)
   ensemble=patch(ensemble,'if(e)emmaHead(p);else ingridHead(p)',`
    c.rotate((e?-3.3:2.4)*Math.PI/180)
    const scale=e?59.5:52
    const atlas=window.atlas
    c.imageSmoothingQuality='high'
    c.drawImage(atlas,e?0:atlas.width/2,0,atlas.width/2,atlas.height,-1.8*scale,-(2.14+(e?1:1.07))*scale,3.6*scale,3.6*scale)
    const [x,z,w]=window.mouth[p.role]
    lips(p,x*scale,-(z+(e?1:1.07))*scale,w*(e?.83:.72),e?-4:3)
   `)
  }
  await p.addScriptTag({content:ensemble})
  await p.addScriptTag({content:read(path.join(__dirname,'spel.js'))})
  if(mode==='plan'){
   const poses=await p.evaluate(()=>{for(let i=0;i<159;i++)act02(i,true);return acting})
   if(poses.length!==159||poses.some(x=>!x.E||!x.I))throw Error('Missing poses')
   fs.writeFileSync(path.join(tmp,'poses.json'),JSON.stringify(poses))
   return
  }
  const anchors=JSON.parse(read(path.join(tmp,'mouth.json')))
  const cache=path.join(tmp,'cut')
  fs.mkdirSync(cache,{recursive:true})
  const frames=mode==='sample'?process.argv.slice(3).map(Number):Array.from({length:159},(_,i)=>i)
  const checks=[]
  for(const i of frames){
   const source=pathToFileURL(path.join(tmp,i+'.png')).href
   const {data,joints}=await p.evaluate(async ({i,source,anchor})=>{
    const img=new Image()
    img.src=source;await img.decode()
    window.atlas=img;window.mouth=anchor
    const joints=act02(i,false)
    return {data:stage.toDataURL('image/png').split(',')[1],joints}
   },{i,source,anchor:anchors[i]})
   checks.push(joints)
   fs.writeFileSync(path.join(cache,String(i).padStart(3,'0')+'.png'),Buffer.from(data,'base64'))
  }
  if(mode==='film')fs.writeFileSync(path.join(tmp,'joints.json'),JSON.stringify(checks))
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
