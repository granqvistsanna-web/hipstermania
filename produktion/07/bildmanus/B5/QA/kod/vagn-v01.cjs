/* Återskapa vagn 315 i läge B. Byt ut endast markreflexen efter kontrollen. */
const path=require('node:path'),io=require('node:fs'),crypto=require('node:crypto')
const QA=path.resolve(__dirname,'..'),code=path.resolve(QA,'../../kod'),assets=QA+'/kallor/exterior-v01'
const dest=QA+'/prov/Ide-vagn-v01'
io.mkdirSync(dest,{recursive:true})
const src=io.readFileSync(QA+'/kallor/v00/atelje.cjs','utf8')
const head=src.split('const actors=')[0].replace(/function write[^\n]+/,'function write(n){ store(n,c.canvas) }')
 .replace("read=n=>fs.readFileSync(f+n,'utf8')","read=n=>fs.readFileSync(assets+'/'+n.split('/').pop(),'utf8')")
const front=src.split('\n').find(x=>x.startsWith('const front='))
const all=io.readFileSync(assets+'/ankomst.js','utf8')
const clean=all.slice(0,all.indexOf(' const r=seed('))+all.slice(all.indexOf(' S(x,ground'))
const req=require('node:module').createRequire(path.join(code,'atelje.cjs'))
const sha=x=>crypto.createHash('sha256').update(x).digest('hex')
const equal={},diff=[]
for(const light of [true,false]){
 const script=head+'\n'+front+'\n'+(light?all:clean)
 if(/writeFile|mkdirSync|unlink|\.rename/.test(script)||!front.includes('Bergsjön'))throw Error('Kontrollera ritkoden')
 const go=new Function('require','__dirname','assets','store',script)
 go(req,code,assets,(n,canvas)=>{
   if(!/^fram\d+$/.test(n))throw Error(n)
   const buf=canvas.toBuffer('image/png')
   const file=n+'.png'
   if(light){
    const h=sha(io.readFileSync(code+'/prov/'+file))
    if(h!==sha(buf))diff.push(file)
    equal[n]=[h,sha(buf)]
   }else{
    if(diff.length)throw Error('Avvikande skikt '+diff.join(','))
    io.writeFileSync(dest+'/'+file,buf,{flag:'wx'})
   }
 })
 if(light && Object.keys(equal).length!==27)throw Error('27 lager krävs')
}
io.writeFileSync(QA+'/kontroll/vagn-lager-v01.json',JSON.stringify(equal,null,2))
console.log('Kontroll',Object.keys(equal).length,'avvikande',diff.length)
