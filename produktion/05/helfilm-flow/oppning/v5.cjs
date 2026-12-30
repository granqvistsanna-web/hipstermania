// Bildklockan följer tagningarna. Dialog, text och munformer följer den nya mixen.
const fs=require('node:fs'),path=require('node:path')
const hd=require('./hd.cjs'),server=hd.server,portrait=hd.portrait
const timeline=JSON.parse(fs.readFileSync(path.join(process.env.D,'v5.json')))
function edit(s,from,to){
 const r=s.replace(from,to)
 if(r===s)throw Error('Saknar '+from)
 return r
}
hd.server=code=>edit(server(code), ' const pass=mode', `
 const bounds=${JSON.stringify(timeline.cuts)}
 for(const row of portrait){row[1]=bounds[row[0]-1];row[2]=bounds[row[0]]}
 const pass=mode`)
hd.portrait=s=>{
 s=edit(portrait(s),'portraitFrame(i);metrics.sources','currentV5=i;portraitFrame(v5.rows[i][0]);metrics.sources')
 s=edit(s,'const cue=dialogue002.find(([a,b])=>t>=a&&t<b)','const cue=v5.subs.find(([a,b])=>currentV5>=a&&currentV5<b)')
 return s+'\nconst v5='+JSON.stringify(timeline)+';let currentV5;\n'+fs.readFileSync(path.join(__dirname,'v5.js'),'utf8')
}
require('./render.cjs')
