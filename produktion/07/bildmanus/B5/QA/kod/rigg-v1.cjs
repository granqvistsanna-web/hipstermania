/* Samma pappersriggar och renderingsfunktion som i v00.
   Allt material i bildmanus/kod och characters är enbart läsunderlag.
   Skriv bara ändrade poser och endast under QA/prov/version/ansikten. */
const path=require('node:path'),io=require('node:fs'),z=require('node:zlib')
const QA=path.resolve(__dirname,'..'), saved=path.join(QA,'kallor/v00')
const basedir=path.resolve(QA,'../../kod'),version=process.argv[2]
const qa=(...bits)=>path.join(QA,...bits)
const check=version==='kontroll'
if(!check&&!/^v[0-9]{2}[a-z]?$/.test(version)) throw new Error('version krävs')
const original=JSON.parse(io.readFileSync(path.join(basedir,'prov/spel.json')))
const req=require('node:module').createRequire(path.join(basedir,'atelje.cjs'))
let env=io.readFileSync(path.join(saved,'atelje.cjs'),'utf8').split('const front=')[0]
env=env.replace(/function write[^\n]+/,'')
let src=io.readFileSync(path.join(saved,'spel.js'),'utf8')
let painter=src.slice(src.indexOf(' function render('),src.indexOf(' for(const [a,b,n,role,caption]'))
painter=painter.replace("fs.writeFileSync('prov/ansikten/'+id+'.bin',deflate(pixels,{level:1}))","dump(id,pixels)")
if(/writeFile|mkdirSync/.test(env+painter)||!painter.includes('dump(id,pixels)')) throw Error('oväntad utdata')
function targets(){
 const all=[]
 for(const k of [60,123,441,514,660,805,959,1308,1701,1932,2325,2480,2923,3059,3205,3268,3281,3412,3463])
  for(const j of [0,1])if(original[k][j])all.push([k,j,original[k][j].slice(1)])
 return all
}
const base=qa('prov',version)
const changes=check?targets():JSON.parse(io.readFileSync(path.join(base,'spelval.json')))
const states={},bins=new Map()
const dir=path.join(base,'ansikten')
if(!check)io.mkdirSync(dir)
function dump(id,pixels){
 const raw=Buffer.from(pixels)
 if(check)bins.set(id,raw)
 else io.writeFileSync(path.join(dir,id+'.bin'),z.deflateRawSync(raw,{level:1}),{flag:'wx'})
}
async function run(){
 const gen=new Function('require','__dirname','dump',env+
  "\nreturn (async()=>{ actors.originalE=await loadImage('../../../../characters/emma/cels/04b.png');const ids=new Map();\n"+
  painter+"\n return render })()")
 const render=await gen(req,basedir,dump)
 let count=0
 for(const [k,j,state] of changes) {
  if(!original[k][j]||state.length!==9||!state.every(a=>Number.isFinite(a)))throw Error('ogiltigt ansikte '+[k,j])
  let id=render(j,state)
  if(check){
   let srcid=original[k][j][0],orig=z.inflateRawSync(io.readFileSync(path.join(basedir,'prov/ansikten',srcid+'.bin')))
   if(!orig.equals(bins.get(id)))throw Error('olika pixlar i ursprungsriggen '+[srcid,k,j])
  }else{
   const key=path.relative(path.join(basedir,'prov/ansikten'),path.join(dir,String(id)))
   if(!states[k])states[k]=[null,null]
   states[k][j]=[key,...state]
  }
  count++
 }
 if(!check)io.writeFileSync(path.join(base,'ansikten.json'),JSON.stringify(states),{flag:'wx'})
 console.log(version,count,check?'ursprungslager identiska med bildmanus 004':'ansiktsrutor ändrade')
}
run().catch(e=>{console.error(e);process.exitCode=1})
