const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const root=path.resolve(__dirname,'../../../..'),work=path.join(root,'renders/social-v9')
const test=process.argv.slice(2).map(Number)
process.argv=[process.execPath,__filename,'prov','--balans','--wide']
const {setup}=require('../../v6/atelje/render.cjs')
const edit=require('../arbetskopia/lager.cjs')
const rows=fs.existsSync(work+'/tider.json')?JSON.parse(fs.readFileSync(work+'/tider.json')):[]
const options={studio(html){
 html=edit(html,root)
 if(!html.includes('window.socialTake'))html=require('./gest.cjs')(html)
 return html
},async install(page){
 await page.evaluate(rows=>{
  window.gagPic=n=>{
   const [f,take]=rows[n]||[n,null]
   window.socialTake=take
   return pic(f)
  }
 },rows)
}}
;(async()=>{
 const b=await chromium.launch({channel:'chrome',args:['--enable-gpu','--enable-accelerated-2d-canvas','--disable-renderer-backgrounding']})
 try{
 const frames=test.length?test:rows.map((_,i)=>i)
 await Promise.all(Array.from({length:test.length?1:3},async()=>{
   const page=await setup(b,options)
   while(frames.length){
    const n=frames.shift()
    const jpg=await page.evaluate(n=>gagPic(n),n)
    fs.writeFileSync(work+'/'+n+'.jpg',Buffer.from(jpg,'base64'))
   }
 }))
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
