const fs=require('node:fs'),path=require('node:path'),{chromium}=require('playwright')
process.chdir(__dirname)
const d=process.env.D,src=fs.readFileSync('../bildmanus/rutor/07.png').toString('base64')
const lib=['mesh','lager','spel'].map(n=>fs.readFileSync(n+'.js','utf8')).join('\n')
const speech=require('../helfilm-v2/mun.json')
async function run(){
 const b=await chromium.launch({args:['--disable-gpu']})
 try{
 const p=await b.newPage()
 p.on('pageerror',console.error)
 await p.addScriptTag({content:'const speech='+JSON.stringify(speech)+';\n'+lib})
 await p.evaluate(async url=>{photo.src=url;await photo.decode();prepare()},'data:image/png;base64,'+src)
 const ids=process.argv.slice(2).map(Number)
 const stats=[]
 for(const n of ids.length?ids:Array.from({length:79},(_,i)=>i)){
  const [data,m]=await p.evaluate(f=>{draw(f);return [output.toDataURL('image/jpeg',.992),metrics]},n)
  fs.writeFileSync(path.join(d,'m'+n+'.jpg'),Buffer.from(data.split(',')[1],'base64'));stats.push(m)
 }
 if(!ids.length)fs.writeFileSync(path.join(d,'motion.json'),JSON.stringify(stats))
 }finally{await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
