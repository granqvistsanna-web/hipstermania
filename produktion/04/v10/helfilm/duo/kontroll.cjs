const path=require('node:path'),fs=require('node:fs')
const dir=path.join(__dirname,'../finish')
process.env.ACTING10='1'
const s=fs.readFileSync(path.join(dir,'kontroll.cjs'),'utf8')
 .replace('const frames=[],changes=[]',`vm.runInContext(fs.readFileSync(path.resolve(__dirname,'../duo/performance.js'),'utf8'),ctx)
 const frames=[],changes=[]`)
new Function('require','__dirname',s)(require('node:module').createRequire(path.join(dir,'kontroll.cjs')),dir)
