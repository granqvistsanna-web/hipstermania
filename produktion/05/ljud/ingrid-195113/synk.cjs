const path=require('path'),fs=require('fs')
const hybrid=path.resolve(__dirname,'../../helfilm-hybrid')
const speech=require(hybrid+'/mun.json')
for(const k of Object.keys(speech))delete speech[k]
Object.assign(speech,require('./mun.json'))
const edit=require(hybrid+'/klipp.json')
const flow=process.argv.includes('3')||process.argv.includes('2')
if(!flow)edit.cuts[11]+=68
const read=fs.readFileSync
fs.readFileSync=function(file,...args){
 let s=read.call(this,file,...args)
 if(String(file).endsWith('/scener.js')){
  s=s.replace('function chorus(f,r){',"function chorus(f,r){if(r==='I')return speech[2472+f]?.slice(1)||[0,6,0,0];")
 }
 if(String(file).endsWith('/insatser.js'))s=s.replace('B(1369,1407)-.26*B(1438,1460)+.16*B(1476,1494)','B(1369,1425)-.26*B(1460,1502)+.16*B(1531,1566)')
 return s
}
require(flow?'../../helfilm-flow/render.cjs':'../../helfilm-hybrid/render.cjs')
