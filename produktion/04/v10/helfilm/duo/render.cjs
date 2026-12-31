// Isolated take. Inherit the V10 camera, ICA contacts and the dialogue clock.
const fs=require('node:fs'),path=require('node:path')
const parent=path.join(__dirname,'..'),entry=path.join(parent,'render.cjs')
const local=require('node:module').createRequire(entry)
process.env.ICA10='1'
// Accelerated canvases can lose large texture tiles during a long parallel render.
delete process.env.GPU
let source=fs.readFileSync(entry,'utf8')
function edit(a,b){if(!source.includes(a))throw Error(a);source=source.replace(a,()=>b)}
edit("require('./ica/rigg.cjs')","require('./duo/rigg.cjs')")
edit("'renders/ica10'","'renders/duo10'")
edit('if(newRig)await rig.installShoes(page)','if(newRig)await rig.installShoes(page);await rig.install(page,root)')
edit('const rows=await pg.evaluate(()=>kinetic.rows.splice(0))',`const rows=await pg.evaluate(()=>kinetic.rows.splice(0))
   fs.writeFileSync(target+'/poses-'+label+'.json',JSON.stringify(await pg.evaluate(()=>window.duoFilm.audit.splice(0))))`)
new Function('require','__dirname','__filename',source)(local,parent,entry)
