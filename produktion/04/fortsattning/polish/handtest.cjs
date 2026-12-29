const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
const assert=require('node:assert/strict')
const temp=fs.mkdtempSync(path.join(require('node:os').tmpdir(),'handtest-'))
;(async()=>{
 const b=await chromium.launch({args:['--disable-accelerated-2d-canvas']})
 try{
  const errors=[]
  async function load(file){
   const page=await b.newPage()
   page.on('pageerror',err=>errors.push(err.message))
   await page.goto(pathToFileURL(file).href)
   await page.evaluate(()=>window.inspectorReady)
   return page
  }
  const base=path.join(temp,'ljus.html')
  fs.writeFileSync(base,execFileSync('git',['show','1c10340:produktion/04/fortsattning/polish/Ljusstudio.html'],{cwd:__dirname,maxBuffer:50e6}))
  const p=await load(path.join(__dirname,'Handstudio.html'))
  const prev=await load(base)
  const pixels=(page,n,button)=>page.evaluate(([n,button])=>{
   paint(n);paint(n)
   if(button)document.getElementById(button).click()
   if(f!==n)throw Error('Fel ruta '+f)
   const image=out.getImageData(0,0,stage.width,stage.height).data
   let hash=0
   for(let j=0;j<image.length;j+=5)hash=(Math.imul(hash,31)+image[j])|0
   return hash
  },[n,button])
  const frames=[14,238,549,583,1016,1575,1696,1872,1945,2451,2610,2926,3345,3447,3575,3678,3737,3808,4071,4509,4944]
  const seen=new Map()
  for(const n of frames){
   const after=await pixels(p,n)
   const before=await pixels(p,n,'old-hands')
   assert.equal(before,await pixels(prev,n),'Ljuskopian skiljer på '+n)
   assert.notEqual(after,before,'Oförändrad hand på '+n)
   assert.equal(after,await pixels(p,n,'new-hands'),'Omkoppling '+n)
   seen.set(n,after)
  }
  for(const n of frames.reverse())assert.equal(await pixels(p,n),seen.get(n),'Omvänd uppspelning '+n)
  await p.setViewportSize({width:390,height:844})
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  assert.deepEqual(errors,[])
  console.log('Före och efter, omvänd uppspelning och mobilbredd OK på',frames.length,'kontrollbilder')
 }finally{await b.close();fs.rmSync(temp,{recursive:true,force:true})}
})().catch(err=>{console.error(err);process.exitCode=1})
