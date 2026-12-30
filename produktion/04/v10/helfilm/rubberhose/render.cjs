// Adapt the Duo launcher in memory. All intermediate frames go to their own directory.
const fs=require('node:fs'),path=require('node:path')
const entry=path.resolve(__dirname,'../duo/render.cjs')
const patch=fs.readFileSync(entry,'utf8').replace("require('./duo/rigg.cjs')","require('./rubberhose/rigg.cjs')")
 .replace("'renders/duo10'","'renders/rubberhose10'")
 .replace("fs.writeFileSync(target+'/poses-","fs.writeFileSync(target+'/hoses-'+label+'.json',JSON.stringify(await pg.evaluate(()=>window.hoseAudit.splice(0))))\n   fs.writeFileSync(target+'/poses-")
if(!patch.includes('rubberhose10')||!patch.includes('hoseAudit'))throw Error('Duo launcher changed')
new Function('require','__dirname','__filename',patch)(require('node:module').createRequire(entry),path.dirname(entry),entry)
