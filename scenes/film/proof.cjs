const {chromium}=require('playwright'),fs=require('fs')
;(async()=>{
let b=await chromium.launch({args:['--allow-file-access-from-files']})
try{
const p=await b.newPage()
p.on('pageerror',console.error)
await p.goto(require('url').pathToFileURL(__dirname+'/index.html').href)
await p.evaluate(()=>window.ready)
const second=process.argv.includes('--v2')
if(second){
 await p.evaluate(data=>Object.assign(movie,data),JSON.parse(fs.readFileSync(__dirname+'/../../produktion/04/v2/tider.json')))
 await p.addScriptTag({path:__dirname+'/v2.js'})
 await p.evaluate(()=>{if(!window.revision)throw Error('Fel på v2')})
}
let list=process.argv.slice(3).filter(arg=>arg!=='--v2').map(Number)
if(!list.length&&second)list=await p.evaluate(()=>window.revision.beats.map(s=>s.f+Math.floor(s.d*.52)))
if(!list.length)list=await p.evaluate(()=>movie.clips.map((s,i)=>s.f+Math.floor(((movie.clips[i+1]?.f||movie.total)-s.f)*.4)))
for(let n of list){
 const data=await p.evaluate(n=>{stage.width=640;stage.height=360;display(n,false);return stage.toDataURL().split(',')[1]},n)
 fs.writeFileSync(process.argv[2]+'/'+n+'test.png',Buffer.from(data,'base64'))
}
console.log(list)
}finally{await b.close()}
})()
