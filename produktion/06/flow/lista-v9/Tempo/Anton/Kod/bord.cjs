const fs=require('node:fs'),path=require('node:path')
const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const sample=fs.readFileSync(path.resolve(process.argv[2],'../../fem/v2/publik.cjs'),'utf8')
const {resting,lager,defs}=new Function(sample.slice(sample.indexOf('let seed'),sample.indexOf(';(async()=>'))+';return {resting,lager,defs}')()
async function save(name,body,w,h){
 const data=Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w*2+'" height="'+h*2+'" viewBox="0 0 '+w+' '+h+'">'+defs+body+'</svg>')
 await sharp(data).resize(w,h).png().toFile(name+'.png')
}
let glas=lager(154,237,1,145).replace(/<circle [^>]+\/>/g,'')
let mobil=resting(190,95,118,true).replace('scale(1 .42)','scale(1 .30)').replaceAll('#ad8e71','#676265').replace('#e9dcc4','#23212a').replace('#fff2d6','#848088').replace('#4a3d48','#423642')
Promise.all([save('lager',glas,330,295),save('lur',mobil,400,200)])
