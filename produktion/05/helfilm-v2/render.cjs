const fs=require('node:fs'),http=require('node:http'),path=require('node:path'),{spawn}=require('node:child_process')
process.chdir(__dirname)
const edit=require('./klipp.json'),dir=process.env.D
if(!dir)throw Error('Ange D för mellanlagring')
const source=[require('./rigg.cjs'),'const edit='+JSON.stringify(edit)+', mouths='+fs.readFileSync('mun.json'),...['rum','regn','regi','spel','bild','kontakt','slut','dialog','scen'].map(f=>fs.readFileSync(f+'.js','utf8'))].join('\n;\n')
new Function(source)
const [mode,...args]=process.argv.slice(2)
async function run(){
 const browser=await require('playwright').chromium.launch({args:['--disable-gpu']})
 let sink,prev
 const server=http.createServer((req,res)=>{
  if(req.url==='/'){res.end('<!doctype html>');return}
  if(req.method!=='POST'||!/^\/b(\d{1,4})$/.test(req.url)){res.writeHead(404);res.end();return}
  let f=+req.url.slice(2)
  if(mode==='still')req.pipe(fs.createWriteStream(path.join(dir,f+'.jpg'))).on('finish',()=>res.end('ok'))
  else{
   if(f!==prev+1)throw Error('Fel ordning '+f)
   prev=f;req.pipe(sink,{end:false});req.on('end',()=>res.end('ok'))
  }
 })
 try{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
  const pg=await browser.newPage()
  pg.on('pageerror',console.error)
  await pg.goto('http://127.0.0.1:'+server.address().port)
  await pg.addScriptTag({content:source})
  await pg.evaluate(async()=>{await init()})
  if(mode==='track'){
   const data=await pg.evaluate(()=>{
    let row
    function mark(key,x,y,...meta){
     const pt=c.getTransform().transformPoint({x,y})
     row[key]=[pt.x,pt.y,...meta].map(v=>Math.round(v*100)/100)
    }
    const a=arm,b=articulate,j=lips,g=cig
    arm=function(p,d,x,y,...rest){
     mark((p.e?'E':'I')+(d<0?'V':'H'),x,y)
     a(p,d,x,y,...rest)
    }
    articulate=function(p,x,y,...rest){
     mark(p.e?'E':'I',x,y,...p.mouth)
     b(p,x,y,...rest)
    }
    lips=function(p,x,y,...rest){
     if(p.lip==='#170e13'&&N===17)mark('J',x,y,...p.mouth)
     j(p,x,y,...rest)
    }
    cig=function(x,y,angle,d=1,len=56,...rest){
     mark(row.c1?'c2':'c1',x,y,angle,len)
     return g(x,y,angle,d,len,...rest)
    }
    // Geometrin körs i originalskalan men inga pixlar behövs för detta pass.
    c.canvas.width=1;c.canvas.height=1;c.scale(z,z)
    const result=[]
    for(let i=0;i<edit.cuts.at(-1);i++){
     row={};film(i);result.push(row)
    }
    return result
   })
   fs.writeFileSync(path.join(dir,'punkter.json'),JSON.stringify(data))
   return
  }
  async function send(a,b,mode){
   await pg.evaluate(async({a,b,mode})=>{
    const temp=surface(768,432),ctx=temp.getContext('2d')
    for(const f of Array.isArray(a)?a:Array.from({length:b-a},(_,i)=>a+i)){
     film(f)
     let canvas=c.canvas
     if(mode==='proxy'){ctx.drawImage(canvas,0,0,768,432);canvas=temp}
     const body=await new Promise(r=>canvas.toBlob(r,'image/jpeg',mode==='proxy'?.9:.976))
     if(await (await fetch('/b'+f,{method:'POST',body})).text()!=='ok')throw Error('Ruta '+f)
    }
   },{a,b,mode})
  }
  if(mode==='still'){await send(args.map(Number),null,mode);return}
  for(let n of args.length?args.map(Number):Array.from({length:24},(_,i)=>i+1)){
   const a=edit.cuts[n-1],b=edit.cuts[n];prev=a-1
   const enc=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','4','-preset',mode==='proxy'?'ultrafast':'veryfast','-crf',mode==='proxy'?'16':'14','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',path.join(dir,mode+n+'.mp4')],{stdio:['pipe','ignore','inherit']})
   sink=enc.stdin
   const done=new Promise(resolve=>enc.on('exit',resolve))
   await send(a,b,mode);sink.end();if(await done)throw Error('Kodning '+n)
   console.log(mode,n,b-a,new Date().toISOString())
  }
 }finally{server.close();await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
