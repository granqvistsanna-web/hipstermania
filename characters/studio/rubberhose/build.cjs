const fs=require('node:fs'),path=require('node:path')
const {characterSource}=require('../build.cjs')
const read=file=>fs.readFileSync(path.join(__dirname,file),'utf8')
async function build(){
 const code=[await characterSource(),read('../../../.agents/skills/rubberhose-2d/assets/rubberhose.js'),
  read('limbs.js'),read('lab.js')].join('\n;\n')
 new Function(code)
 const html=read('lab.html').replace('/* SCRIPT */',()=>code).replace('/* STYLE */',()=>read('lab.css'))
 fs.writeFileSync(path.join(__dirname,'Rubberhose.html'),html)
}
build().catch(err=>{console.error(err);process.exitCode=1})
