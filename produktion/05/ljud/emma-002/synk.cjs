const path=require('path'),fs=require('fs')
const hybrid=path.resolve(__dirname,'../../helfilm-hybrid')
const speech=require(hybrid+'/mun.json')
for(const k of Object.keys(speech))delete speech[k]
for(const [k,v] of Object.entries(require('../ingrid-195113/mun.json')))if(v[0]==='I')speech[k]=v
Object.assign(speech,require('./mun.json'))
const edit=require(hybrid+'/klipp.json')
const flow=process.env.FLOW==='1'
if(flow&&process.argv.includes('2'))edit.cuts[2]+=36
if(flow&&process.argv.includes('6'))edit.cuts[6]+=60
const read=fs.readFileSync
fs.readFileSync=function(file,...args){
 let s=read.call(this,file,...args)
 if(String(file).endsWith('/scener.js')){
  s=s.replace('function chorus(f,r){',"function chorus(f,r){if(r!=='J')return speech[2472+f+(r==='E'?30000:0)]?.slice(1)||[0,6,0,0];")
  .replace('const q=speech[F]',"const q=speech[N===2?10000+metrics.index:N===6?20000+metrics.index:F]")
 }
 if(String(file).endsWith('/film.js'))s=s.replace('F=i+(i>=2568?12:0);','F=N===2?72+(i-72)*96/132:N===6?576+(i-576)*264/324:i+(i>=2568?12:0);')
 if(String(file).endsWith('/scen.js'))s=s.replace('ramp(629,687','ramp(653,711')
 return s
}
require(flow?'../../helfilm-flow/render.cjs':'../../helfilm-hybrid/render.cjs')
