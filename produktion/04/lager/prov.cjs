const fs=require('node:fs'),path=require('node:path'),{chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const {execFileSync}=require('node:child_process')
const out=path.resolve(__dirname,'../../../renders/lager')
const full=process.argv.includes('--film')
;(async()=>{
 const b=await chromium.launch({args:['--enable-unsafe-swiftshader']})
 try{
  const page=await b.newPage({viewport:{width:1180,height:940}})
  page.on('pageerror',err=>{throw err})
  await page.goto(pathToFileURL(path.join(__dirname,'Lagerstudio.html')).href+(full?'#export':''))
  await page.evaluate(()=>ready)
  await page.screenshot({path:out+'/studio.png'})
  async function frame(n,file,opt={},wire=false){
   const image=await page.evaluate(([n,opt,wire])=>{
    const p=rig.draw(n,wire,1,opt)
    if(p.both){
      // Midpoints of the open eyelids in the original cels, independent of blinking.
      const [emma,ingrid]=p.both
      const e=emma.head.transformPoint({x:636,y:327})
      const i=ingrid.head.transformPoint({x:521,y:423.5})
      if(!(e.y-i.y>=25))throw Error('För liten höjdskillnad mellan Emma och Ingrid i ruta '+n)
    }
    for(const a of p.both||[p]){
      if(!a.joints)continue
      const [s,e,w]=a.joints
      const get=(m,at)=>m.inverse().transformPoint(at)
      const diff=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y)
      for(const [x,y,j] of [[a.root,a.arm,s],[a.arm,a.sleeve,e],[a.sleeve,a.palm,w]]){
        if(!(diff(get(x,j),get(y,j))<.001))throw Error('Glapp '+n)
      }
    }
    return document.querySelector('canvas').toDataURL('image/jpeg',.965).split(',')[1]
   },[n,opt,wire])
   fs.writeFileSync(out+'/'+file+'.jpg',Buffer.from(image,'base64'))
  }
  for(const [n,opt,wire] of [[677,{}],[744,{}],[738,{},true],[744,{shot:1,mode:'parts'}],[744,{shot:2,mode:'parts'}],[3614,{}],[3641,{}],[3642,{mode:'parts'}],[3643,{},true],[3617,{mode:'mesh'}]])
    await frame(n,'qa'+n+(opt.shot||''),opt,wire)
  if(!full)return
  let i=0
  for(const [a,end] of [[677,825],[3614,3657]])for(let n=a;n<end;n++){
    await frame(n,'f'+String(i++).padStart(3,'0'))
  }
  execFileSync('ffmpeg',['-v','error','-y','-framerate','24','-i',out+'/f%03d.jpg','-i',out+'/ljud.wav',
    '-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',out+'/Lagerprov.mp4'])
  console.log(i,'rutor klara')
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
