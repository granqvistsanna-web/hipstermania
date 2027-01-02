/* Fristående exteriör. Återskapa först Vasaplatsen från B5. Skriv endast till QA.
   För rörlig hund ersätt avgränsat lager i de 60 rutorna. Utanför lagret
   används åter B5:s ordinarie stilla gata. */
const path=require('node:path'),io=require('node:fs')
const root=path.resolve(__dirname,'..'),code=path.resolve(root,'../../kod'),assets=root+'/kallor/exterior-v01'
const dest=root+'/prov/Ide-hund-v03'
const load=f=>io.readFileSync(f,'utf8')
const arg=process.argv[2]||'kontroll'
if(!['kontroll','tagning','mask'].includes(arg))throw Error(arg)
const body=load(root+'/kallor/v00/atelje.cjs').split('const actors=')[0]
 .replace(/function write[^\n]+/,'function write(n){ store(n,c.canvas) }')
let stage=load(assets+'/resenar.js')
 .replace("fs.readFileSync('hallplats.js','utf8')","fs.readFileSync(assets+'/hallplats.js','utf8')")
 .replace(';(async()=>','return (async()=>')
if(arg!=='kontroll')stage=stage.replace("loadImage('../B5/prov/Resenar.png')","loadImage(dest+'/resenar.png')")
 .replace('c.drawImage(extra,0,0)',"c.drawImage(extra,0,0);if (frame){c.drawImage(await loadImage(dest+'/hund/h'+frame.id+'.png'),450,1050)}")
 .replace("line('M568 997 Q545 1244 686 1347'","if(frame)line('M568 997 Q545 1244 '+frame.x+' '+frame.y")
 .replace("line('M569 998 Q546 1244 687 1347'","if(frame)line('M569 998 Q546 1244 '+(frame.x+1)+' '+frame.y")
 .replace('of [false,true]','of [false]')
if(/writeFile|mkdirSync|unlink|\.rename/.test(body+stage))throw Error('Oväntad sökväg för bilder')
const req=require('node:module').createRequire(path.join(code,'atelje.cjs'))
const paint=new Function('require','__dirname','assets','dest','frame','store',body+'\n'+stage)
function store(f,c,name){
 if(!['kur/gata','kur/gatapar','kur/infart'].includes(f))throw Error(f)
 let pathout=root+'/prov/Ide-hund-v04'+'/'+name+'-'+f.slice(4)+'.png'
 let plate=c
 if(arg!=='kontroll'){
  if(f!=='kur/gata')return
  const {createCanvas}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas')
  plate=createCanvas(150,220)
  plate.getContext('2d').drawImage(c,-615,-1275)
 }
 io.writeFileSync(pathout,plate.toBuffer('image/png'),{flag:'wx'})
}
async function render(){
 if(arg!=='tagning')return paint(req,code,assets,dest,null,(f,c)=>store(f,c,arg))
 const frames=JSON.parse(load(dest+'/hund/linje.json'))
 for(const frame of frames){
  await paint(req,code,assets,dest,frame,(f,c)=>store(f,c,'h'+frame.id))
  if(frame.id%10===0)console.log(frame.id)
 }
}
render().catch(e=>{console.error(e);process.exitCode=1})
