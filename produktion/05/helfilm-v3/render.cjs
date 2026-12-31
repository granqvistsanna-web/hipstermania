const fs=require('node:fs'),path=require('node:path'),{chromium}=require('playwright'),{spawn}=require('child_process'),http=require('http')
process.chdir(__dirname)
const d=process.env.D,edit=require('./klipp.json'),speech=require('./mun.json')
const lib=['mesh','lager','spel','rum','figur','poser','scener','insatser','film'].map(n=>fs.readFileSync(n+'.js','utf8')).join('\n')
const [mode,...args]=process.argv.slice(2)
async function run(){
 const b=await chromium.launch({args:['--disable-gpu']})
 let sink,previous
 const server=http.createServer((req,res)=>{
  if(req.url=='/'){res.end('<!doctype html>');return}
  const index=Number(req.url.slice(1))
  if(req.method!=='POST'||!Number.isInteger(index)){res.writeHead(404);res.end();return}
  if(mode==='still')req.pipe(fs.createWriteStream(path.join(d,index+'.jpg'))).on('finish',()=>res.end('ok'))
  else{
   if(index!==previous+1)throw Error('Fel ruta '+index)
   previous=index;req.pipe(sink,{end:false});req.on('end',()=>res.end('ok'))
  }
 })
 try{
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
 const p=await b.newPage()
 p.on('pageerror',console.error)
 await p.goto('http://127.0.0.1:'+server.address().port)
 await p.addScriptTag({content:'const edit='+JSON.stringify(edit)+',speech='+JSON.stringify(speech)+';\n'+lib})
 const ids=args.map(Number)
 const src=n=>'data:image/png;base64,'+fs.readFileSync('../bildmanus/rutor/'+String(n).padStart(2,'0')+'.png').toString('base64')
 const pass=mode==='still'?ids.map(i=>[edit.cuts.findIndex(f=>f>i),i,i+1]):(ids.length?ids:edit.names.map((_,i)=>i+1)).map(n=>[n,edit.cuts[n-1],edit.cuts[n]])
 let current=0
 for(const [n,a,end] of pass){
  if(current!==n){
   await p.evaluate(async ({url,n,more})=>{photo.src=url;await photo.decode();await setup(n,more)},{url:src(n),n,more:Object.fromEntries(({2:[17],16:[10],18:[8],20:[],21:[],22:[]}[n]||[]).map(k=>[k,src(k)]))})
   current=n
  }
  let done
  if(mode==='film'){
   const enc=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','14','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',path.join(d,'film'+n+'.mp4')],{stdio:['pipe','ignore','inherit']})
   sink=enc.stdin;previous=a-1;done=new Promise(ok=>enc.on('exit',ok))
  }
  const stats=await p.evaluate(async({a,end})=>{
   const out=[]
   for(let i=a;i<end;i++){
    frame(i);out.push(metrics)
    const body=await new Promise(r=>output.toBlob(r,'image/jpeg',.98))
    if(await (await fetch('/'+i,{method:'POST',body})).text()!=='ok')throw Error('Bildruta '+i)
   }
   return out
  },{a,end})
  if(done){sink.end();if(await done)throw Error(n);fs.writeFileSync(path.join(d,'data'+n+'.json'),JSON.stringify(stats));console.log(n,end-a,new Date().toISOString())}
 }
 }finally{server.close();await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
