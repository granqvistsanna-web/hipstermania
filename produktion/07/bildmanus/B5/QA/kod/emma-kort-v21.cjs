/* Endast kort 61. Återanvänd samma Canvas-rutin, textform och artikulation
   som i 004. Kontrollera först att gamla ordalydelsen ger originalbilden. */
const path=require('node:path'),fs=require('node:fs')
const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
const QA=path.resolve(__dirname,'..'),base=path.resolve(QA,'../../kod'),dir=path.join(QA,'manus-v21')
const read=(...bits)=>fs.readFileSync(path.resolve(...bits),'utf8')
const words=['Du, Emma, kan inte du','Emma, kan inte du']
const fn=read(QA,'../../../../05/helfilm-flow/dela/text.js').split('function captionDela(i)')[1]
const actor=read(QA,'kallor/v00/spel.js')
const gestures=actor.slice(actor.indexOf(' function tween('),actor.indexOf(' const timeline='))
const mouth=new Function('t',('const mix=(a,b,t)=>a+(b-a)*t,ease=(a,b,v)=>{let x=Math.min(1,Math.max(0,(v-a)/(b-a)));return x*x*(3-2*x)};'+gestures+';const keys=speech(3020,3062,t);return Array.from({length:42},(_,i)=>tween(keys,i+3020).map(v=>Math.round(100*v)/100))'))
const original=JSON.parse(read(base,'prov/spel.json')),old=mouth(words[0])
const expected=old.map((_,j)=>original[3020+j][1].slice(-3))
if(JSON.stringify(expected)!==JSON.stringify(old))throw Error('Artikulationen stämmer inte')
fs.mkdirSync(dir,{recursive:true})
async function run(){
 const b=await chromium.launch({channel:'chrome',headless:true})
 try{
  const page=await b.newPage()
  const frames=await page.evaluate(({fn,words})=>{
    const canvas=document.createElement('canvas');canvas.width=1080;canvas.height=440
    const c=canvas.getContext('2d'),save=()=>c.save(),restore=()=>c.restore(),metrics={},fokusDela={},tyngdDela={},replikerDela=[]
    const ease=(a,b,t)=>Math.min(1,Math.max(0,(t-a)/(b-a)))
    const caption=eval('(function captionDela(i)'+fn+')')
    return words.map(text=>{
     replikerDela[0]=[0,10,text]
     c.clearRect(0,0,1080,440)
     caption(5)
     return [metrics.text,canvas.toDataURL().split(',')[1]]
    })
  },{fn,words})
  const ref=Buffer.from(frames[0][1],'base64')
  if(!ref.equals(fs.readFileSync(path.join(base,'prov/t2960.png'))))throw Error('Se över font eller renderare')
  console.log('Originalbild och alla 42 munlägen överensstämmer före strykningen',frames[1][0])
  fs.writeFileSync(path.join(dir,'t2960.png'),Buffer.from(frames[1][1],'base64'),{flag:'wx'})
  fs.writeFileSync(path.join(dir,'kort61.json'),JSON.stringify({in:3020,out:3062,caption:words[1],bounds:frames[1][0],lips:mouth(words[1])},null,2),{flag:'wx'})
 }finally{await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
