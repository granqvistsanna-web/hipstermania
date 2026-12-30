// Keep the three renders out of Duo and the can test's output directories.
const fs=require('node:fs'),path=require('node:path')
const entry=path.resolve(__dirname,'../../duo/render.cjs')
const take=process.env.TAKE||'film'
if(!['film','wide','original'].includes(take))throw Error('Unknown take')
let patch=fs.readFileSync(entry,'utf8')
function edit(a,b){
 if(!patch.includes(a))throw Error('Duo launcher changed: '+a)
 patch=patch.replace(a,()=>b)
}
edit("require('./duo/rigg.cjs')","require('./rubberhose/gang/rigg.cjs')")
edit("'renders/duo10'","'renders/gang10/"+take+"'")
edit("fs.writeFileSync(target+'/poses-",`fs.writeFileSync(target+'/walk-'+label+'.json',JSON.stringify(await pg.evaluate(()=>[window.hoseAudit.splice(0),window.steps.splice(0)])))
   fs.writeFileSync(target+'/poses-`)
new Function('require','__dirname','__filename',patch)(require('node:module').createRequire(entry),path.dirname(entry),entry)
