/* Samma generator, bara mellanlagring. Diskcachen är valfri.
   Mot sha256-listan från den verifierade råfilen testas även komprimerade byte. */
const path=require('node:path'),io=require('node:fs'),z=require('node:zlib'),crypto=require('node:crypto')
const QA=path.resolve(__dirname,'..'), saved=path.join(QA,'kallor/v00')
const basedir=path.resolve(QA,'../../kod'),temp=path.join(QA,'kontroll')
const sha=b=>crypto.createHash('sha256').update(b).digest('hex')
const checks=new Map(io.readFileSync(path.join(temp,'b5-v00.sha256'),'utf8').trim().split('\n').map(l=>[l.slice(66),l.slice(0,64)]))
const raw=io.readFileSync(path.join(basedir,'prov/spel.json'))
if(sha(raw)!==checks.get('../../kod/prov/spel.json'))throw Error('Annan ursprungsversion')
const original=JSON.parse(raw)
const req=require('node:module').createRequire(path.join(basedir,'atelje.cjs'))
let env=io.readFileSync(path.join(saved,'atelje.cjs'),'utf8').split('const front=')[0]
env=env.replace(/function write[^\n]+/,'')
let src=io.readFileSync(path.join(saved,'spel.js'),'utf8')
let painter=src.slice(src.indexOf(' function render('),src.indexOf(' for(const [a,b,n,role,caption]'))
painter=painter.replace("fs.writeFileSync('prov/ansikten/'+id+'.bin',deflate(pixels,{level:1}))","dump(id,pixels)")
if(/writeFile|mkdirSync/.test(env+painter)||!painter.includes('dump(id,pixels)')) throw Error('oväntad utdata')
const list={},table={},bad=[]
for(const [k,pair] of Object.entries(original))
 for(const [j,item] of pair.entries())if(item)list[item[0]]=[j,item.slice(1)]
const file=io.openSync(path.join(temp,'riggbank-v01.bin'),'wx')
let offset=0,expected=0
function dump(id,pixels){
 const b=z.deflateRawSync(pixels,{level:1})
 const sum=sha(b)
 if(sum!==checks.get('../../kod/prov/ansikten/'+expected+'.bin'))bad.push(expected)
 else {table[expected]=[offset,b.length];io.writeSync(file,b);offset+=b.length}
 if(expected%400===0)console.log(expected,offset,bad.length)
}
async function run(){
 const gen=new Function('require','__dirname','dump',env+
  "\nreturn (async()=>{ actors.originalE=await loadImage('../../../../characters/emma/cels/04b.png');const ids=new Map();\n"+
  painter+"\n return render })()")
 const render=await gen(req,basedir,dump)
 for(const [k,p] of Object.entries(list)){expected=Number(k);render(p[0],p[1])}
 io.closeSync(file)
 const count=Object.keys(table).length
 const unique=Object.keys(list).length
 io.writeFileSync(path.join(temp,'riggbank-v01.json'),JSON.stringify({unique,count,offset,bad,table}),{flag:'wx'})
 console.log('Identiska lager',count,'använda',unique,'utanför buffert',bad.length, 'byte',offset)
}
run().catch(e=>{console.error(e);process.exitCode=1})

