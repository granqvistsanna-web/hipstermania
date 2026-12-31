const fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process'),{chromium}=require('playwright')
const here=__dirname,hybrid=path.resolve(here,'../../helfilm-hybrid')
const file=n=>path.join(here,n)
const png=n=>'data:image/png;base64,'+fs.readFileSync('../bildmanus/rutor/'+String(n).padStart(2,'0')+'.png').toString('base64')
const frames=process.argv.slice(2).map(Number)
const dir=process.env.D||file('rutor')
fs.mkdirSync(dir,{recursive:true})
process.chdir(hybrid)
// Hämta samma renderer som i hybridfilmen utan att starta dess export.
const code=fs.readFileSync('render.cjs','utf8').split('const [mode,...args]')[0]
const {lib,edit,speech}=new Function('require','__dirname',code+'\nreturn {lib,edit,speech}')(require('node:module').createRequire(path.join(hybrid,'render.cjs')),hybrid)
const bytes=execFileSync('ffmpeg',['-v','error','-i',file('Emma-frilagd.mov'),'-f','rawvideo','-pix_fmt','rgba','-'],{maxBuffer:100e6})
const motion=require('./rorelse.json')
async function run(){
 const browser=await chromium.launch({args:['--disable-gpu']})
 try{
 const p=await browser.newPage()
 const errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 await p.addScriptTag({content:'const edit='+JSON.stringify(edit)+',speech='+JSON.stringify(speech)+';\n'+lib+'\n'+fs.readFileSync(file('scen.js'),'utf8')})
 if(errors.length)throw Error(errors)
 await p.evaluate(async([url,more])=>{await duo.load();photo.src=url;await photo.decode();await setup(18,{8:more})},[png(18),png(8)])
 const sources=await p.evaluate(()=>timeline)
 for(const n of sources){
  const k=360*640*4
  await p.evaluate(([{n,x,y},data])=>loadTorso(n,data,x,y),[motion[n],bytes.subarray(k*n,k*(n+1)).toString('base64')])
 }
 for(const half of [0,1]){
  const title=await p.evaluate(half=>{
   const tile=surface(1120,1260),ctx=tile.getContext('2d')
   for(const [i,t] of ['Original','Flow + ansiktsrigg'].entries()){
    const top=630*i
    ctx.fillStyle='#101e2bd9';ctx.fillRect(0,top,238,53)
    ctx.fillStyle=i?'#fcbd88':'#f0e2d7';ctx.font='bold 22px Arial';ctx.fillText(t,19,top+34)
    if(half){ctx.fillStyle='#101e2bd9';ctx.fillRect(1000,top,120,53);ctx.fillStyle='#fff2e2';ctx.fillText('Halvfart',1021,top+34)}
   }
   return tile.toDataURL('image/png')
  },half)
  fs.writeFileSync(path.join(dir,'label'+half+'.png'),Buffer.from(title.split(',')[1],'base64'))
 }
 const stats=[]
 for(const i of frames.length?frames:Array.from({length:60},(_,j)=>2544+j)){
  const [img,m]=await p.evaluate(i=>{c.reset();frame(i);return [output.toDataURL('image/jpeg',.987),metrics]},i)
  fs.writeFileSync(path.join(dir,i+'.jpg'),Buffer.from(img.split(',')[1],'base64'))
  stats.push(m)
 }
 if(errors.length)throw Error(errors)
 if(!frames.length)fs.writeFileSync(file('kontroll.json'),JSON.stringify(stats,null,1))
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
