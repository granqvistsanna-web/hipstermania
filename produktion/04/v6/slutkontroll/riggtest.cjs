// Spela samma bildklocka som exporten. Registrera poser innan de ritas.
const fs=require('node:fs'),path=require('node:path')
const work=path.resolve(__dirname,'../../../../renders/kontroll7')
const source=fs.readFileSync(__dirname+'/render.cjs','utf8')
const checks=fs.readFileSync(__dirname+'/../../fortsattning/polish/render.cjs','utf8')
const from=checks.indexOf('   const tests={}')
const to=checks.indexOf("   return {jpg:",from)
if(from<0||to<0)throw Error('Kontrollfunktionerna måste uppdateras')
const code=source.slice(0,source.indexOf('async function run()'))
 .replace("async function setup(browser)",`html=html.replaceAll('options.polish?.perform(p)','options.polish?.perform(p);if(window.gaze)window.gaze.push([p.role,p.look,p.yaw,p.down,p.mouth?.[0],p.blink])')
 async function setup(browser)`)
 .replace('revision.display(frame,{mobile:!wide,u,omtag,contact:{}})',`
    const joints=[],contact={},height=true,n=f
    window.gaze=[]
    revision.display(frame,{mobile:!wide,u,omtag,contact,joints})
    {
    const door=n>=3614&&n<4433
    ${checks.slice(from,to).replace('contact.ingridEyes+24','contact.ingridEyes')}
    return [n,arms,tests,window.gaze]
    }`)
 .replaceAll("mode==='prov'",'true')
const setup=new Function('require','__dirname',code+';return setup')(require,__dirname)
const {chromium}=require('playwright')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await setup(b)
  const rows=[],counts={}
  for(let start=0;start<5285;start+=48){
   const page=await p.evaluate(start=>Array.from({length:Math.min(48,5285-start)},(_,j)=>pic(start+j)),start)
   rows.push(...page)
   if(start%480===0)console.log(start)
  }
  for(const [n,arms,tests] of rows){
   for(const k in tests)counts[k]=(counts[k]||0)+1
   for(const a of arms)if(a.at(-1)>187)throw Error('Räckvidd '+n)
  }
  const looks=rows.slice(96,182).map(x=>x[3].find(v=>v[0]==='E'))
  for(const [label,c] of [['blick',1],['huvud',2]]){
   const runs=looks.filter((v,j)=>v[c]<-.6&&(j===0||looks[j-1][c]>=-.6))
   if(runs.length!==1)throw Error(label+' '+runs.length)
   counts[label]=runs.length
  }
  counts.arms=rows.reduce((s,r)=>s+r[1].length,0)
  counts.frames=rows.length
  console.log(counts)
  fs.writeFileSync(work+'/rigg.json',JSON.stringify({counts,rows}))
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
