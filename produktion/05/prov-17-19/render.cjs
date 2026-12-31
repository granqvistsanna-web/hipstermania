const fs=require('node:fs'),http=require('node:http')
process.chdir(__dirname)
fs.mkdirSync('work',{recursive:true})
const source=[require('./rigg.cjs'),...['rum','spel','bild'].map(f=>fs.readFileSync(f+'.js','utf8'))].join('\n;\n')
new Function(source)
const args=process.argv.slice(2)
async function run(){
 const browser=await require('playwright').chromium.launch({args:['--disable-gpu']})
 // Bara lokalt. Lämna bildrutorna som JPEG utan att koda stora base64-strängar.
 const server=http.createServer((req,res)=>{
  if(req.url==='/'){res.end('<!doctype html>');return}
  if(req.method!=='POST'||!/^\/b(\d{1,3})$/.test(req.url)){res.writeHead(404);res.end();return}
  req.pipe(fs.createWriteStream('work'+req.url+'.jpg')).on('finish',()=>res.end('ok'))
 })
 try{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
  const pg=await browser.newPage()
  pg.on('pageerror',console.error)
  pg.on('console',m=>console.log(m.text()))
  await pg.goto('http://127.0.0.1:'+server.address().port)
  await pg.addScriptTag({content:source})
  await pg.evaluate(async frames=>{
   await init()
   for(const f of frames){
    draw(f)
    const body=await new Promise(r=>c.canvas.toBlob(r,'image/jpeg',.97))
    const result=await fetch('/b'+f,{method:'POST',body})
    if(await result.text()!=='ok')throw Error('Ruta '+f)
    if(f%24===0)console.log(f)
   }
  },args.length?args.map(Number):Array.from({length:240},(_,k)=>k))
 }finally{server.close();await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
