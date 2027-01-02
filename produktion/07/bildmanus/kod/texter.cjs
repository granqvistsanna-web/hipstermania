// Återanvänd samma Canvas-rutin och typsnitt som i Balkongen, inklusive radbrytaren.
const fs=require('fs'),{chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
process.chdir(__dirname)
const fn=fs.readFileSync('../../../05/helfilm-flow/dela/text.js','utf8').split('function captionDela(i)')[1]
const dir=process.env.ROLL?'prov/roll/':'prov/'
const rows=JSON.parse(fs.readFileSync(dir+'repliker.json'))
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true})
 try{
 const page=await b.newPage()
 const frames=await page.evaluate(({fn,rows})=>{
  const canvas=document.createElement('canvas');canvas.width=1080;canvas.height=440
  const c=canvas.getContext('2d'),save=()=>c.save(),restore=()=>c.restore(),metrics={},fokusDela={},tyngdDela={},replikerDela=[]
  const ease=(a,b,t)=>Math.min(1,Math.max(0,(t-a)/(b-a)))
  const caption=eval('(function captionDela(i)'+fn+')')
  return rows.map(([a,z,i,role,words])=>{
   const text=words.replaceAll('|',' ')
   replikerDela[0]=[0,10,text]
   c.clearRect(0,0,1080,440)
   caption(5)
   return [a,metrics.text,canvas.toDataURL().split(',')[1]]
  })
 },{fn,rows})
 let m={}
 for(let [a,stats,png] of frames){
  fs.writeFileSync(dir+'t'+a+'.png',Buffer.from(png,'base64'))
  m[a]=stats
 }
 fs.writeFileSync(dir+'texter.json',JSON.stringify(m))
 }finally{await b.close()}
})()
