const fs=require('node:fs'),path=require('node:path'),{chromium}=require('playwright')
const root=path.resolve(__dirname,'../../../..'),out=root+'/renders/bildmesh6'
process.chdir(__dirname)
const local=f=>fs.readFileSync(f,'utf8')
const leadOnly=process.env.LAGER==='1'
const archive=leadOnly?local('../../lager/Lagerstudio.html'):''
const keys=['const Arm=', 'const Cels=', 'const shots =', '// Only cloth','// Cutout rig','// Coordinates in the two','const data=']
function read(f){
 const j=leadOnly?['arm.js','rig.js','mesh.js','leder.js','kort.js','huvud.js'].indexOf(path.basename(f)):-1
 return j<0?local(f):archive.slice(archive.indexOf(keys[j]),archive.indexOf(keys[j+1]))
}
const spans=require('./utsnitt.json'), preview=process.argv[2]==='prov'
const pick=process.argv.slice(3).map(Number)
const frames=preview||process.argv[2]==="rutor"?pick:spans.filter(([a])=>!pick.length||pick.includes(a)).flatMap(([a,b])=>Array.from({length:b-a},(_,j)=>j+a))
const cues=read('../granskning/Toalettkon-v6.srt').trim().split(/\r?\n\r?\n/).map(s=>{
 const [,times,...words]=s.split(/\r?\n/)
 return [...times.split(' --> ').map(t=>{
  const [h,m,s,ms]=t.split(/[:,]/).map(Number)
  return Math.round((h*3600+m*60+s+ms/1000)*24)
 }),words.join('\n')]
})
const lines=require('../../v5/tider.json').lines.filter(l=>l.f<3700)
const sheet='characters/biroller/sheets/'
if(leadOnly&&frames.some(f=>f>=1500))throw Error('Lagerarkivet gäller bara tvåbilden')
const saved=leadOnly?JSON.parse(archive.split('const data={"images":')[1].split('],"audio":')[0]+']'):[]
const urls=leadOnly?[saved[0],saved[0],saved[0],...saved.slice(1)]:[sheet+'01-Kepsen.png',sheet+'02-Baskern.png',sheet+'05-Vakten.png','characters/emma/cels/04b.png','characters/ingrid/cels/04b.png','backgrounds/04-ko.png']
 .map(f=>'data:image/png;base64,'+fs.readFileSync(root+'/'+f).toString('base64'))
const studio=read(root+'/renders/kontroll6/fore/Hojdstudio.html')
const prop=studio.slice(studio.indexOf('function slots('),studio.indexOf('// Fingers fan',studio.indexOf('function slots(')))
if(!prop.includes('function can('))throw Error('Saknar burk')
function edit(src,a,b){
 if(!src.includes(a))throw Error(a)
 return src.replace(a,()=>b)
}
let mesh=edit(read('../../biroller/mesh.js'),'const shot=shots.findIndex','const shot=f>=3209&&f<3249?1:shots.findIndex')
mesh=edit(mesh,'const t=f-shots[shot][0]','const t=shot===1&&f<3249?f-3209:f-shots[shot][0]')
let card=edit(read('../../lager/kort.js'),'function draw(ctx,f,line','printCard(hand)\n  function draw(ctx,f,line')
let lead=edit(read('../../lager/huvud.js'),'c.drawImage(can,0,0)','c.drawImage(drink,0,0)')
lead=edit(lead,'const shoulder=','const drink=label(emma)\n  const shoulder=')
lead=edit(lead,'return function draw(ctx,f,line','wardrobe(body,img,emma)\n  return function draw(ctx,f,line')
lead=edit(lead,'const t=f-677','const t=motion(f)')
lead=edit(lead,'const lean=strength','direct(f,emma,expression)\n    const lean=strength')
lead=edit(lead,'[70,492,.292]:[349,466,.336]','[77,480,.30]:[365,466,.332]')
// Ingrid håller sin burk i motsatt hand. Spegla jackan runt halsen.
// Läsriktningen på etiketten och blicken undantas.
lead=edit(lead,'const root=new DOMMatrix()', 'const torso=new DOMMatrix()')
lead=edit(lead,'const head=root.multiply', 'const root=emma?torso:torso.translate(1110,0).scale(-1,1)\n    const head=torso.multiply')
// Om matrisen är speglad går även samtliga trianglar åt andra hållet.
const cloth=edit(read('../../lager/leder.js'),'const a=4*tri[i],b=4*tri[i+1],c=4*tri[i+2]', 'const flip=m.a*m.d<m.b*m.c,a=4*tri[i],b=4*tri[i+(flip?2:1)],c=4*tri[i+(flip?1:2)]')
const script=['../../../../scenes/4b/arm.js','../../../../scenes/4b/rig.js','../granskning/mobil.js'].map(read)
 .concat([cloth,mesh,card,lead,edit(read('regi.js'),'/* PROPS */',prop)]).join('\n')
async function run(){
 const browser=await chromium.launch({args:['--disable-dev-shm-usage']})
 try{
  const page=await browser.newPage()
  page.on('pageerror',e=>console.error(e.message))
  await page.addScriptTag({content:'(()=>{'+script+'\n})()'})
  await page.evaluate(args=>window.init(args),{urls,cues,lines,preview})
  const base=out+(preview?'/prov':'')
  for(const d of ['w','p'])fs.mkdirSync(base+'/'+d,{recursive:true})
  const start=Date.now()
  for(const [j,f] of frames.entries()){
   const result=await page.evaluate(f=>window.draw(f),f)
   for(const d of ['w','p'])fs.writeFileSync(base+'/'+d+'/'+String(f).padStart(5,'0')+'.jpg',Buffer.from(result[d],'base64'))
   if(j%40===0||j===frames.length-1)console.log(f,j+1,frames.length,Math.round((Date.now()-start)/1000)+'s')
  }
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e.message.slice(0,800));process.exitCode=1})
