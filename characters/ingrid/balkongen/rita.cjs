// Samma teckning som i 002. Inparametrar är uttrycken och fästpunkten i aktuell scen.
const fs=require('node:fs'),path=require('node:path')
const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
const cfg=require('./ansikte.json')
const job=JSON.parse(fs.readFileSync(process.argv[2],'utf8'))
let source=fs.readFileSync(path.resolve(__dirname,'../../..',cfg.source),'utf8')
// Dela och Tempo i 002 lägger till reglaget för ögonöppning i ingridFlow.
for(const [a,b] of [
 ['const height=1-.16*soft-.1*down','const height=(1-.16*soft-.1*down)*(1+(p.eyes||0))'],
 ['S(ex,ey-.82*smile,side*brow','S(ex,ey-.82*smile-3.1*(p.eyes||0),side*brow']
]){
 if(!source.includes(a))throw Error('Kontrollera Balkongens rigg vid '+a)
 source=source.replace(a,b)
}
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true})
 try{
  const page=await browser.newPage()
  await page.addScriptTag({content:source})
  const data=await page.evaluate(({cfg,job})=>{
   const canvas=document.createElement('canvas'),s=4
   canvas.width=job.w*s; canvas.height=job.h*s
   const c=canvas.getContext('2d')
   const clamp=(n,a=0,b=1)=>Math.min(b,Math.max(a,n)),mix=(a,b,u)=>a+(b-a)*u
   const P=p=>typeof p==='string'?new Path2D(p):p
   Object.assign(globalThis,{c,clamp,mix,P,noseChoice:cfg.nose,
    ease:(a,b,t)=>{const u=clamp((t-a)/(b-a));return u*u*(3-2*u)},
    S:(x=0,y=0,a=0,z=1,h=z)=>{c.save();c.translate(x,y);c.rotate(a*Math.PI/180);c.scale(z,h)},
    R:()=>c.restore(),coord:(x,y)=>new DOMPoint(x,y).matrixTransform(c.getTransform()),
    path:(p,color)=>{c.fillStyle=color;c.fill(P(p))},
    line:(p,color,width)=>{c.strokeStyle=color;c.lineWidth=width;c.stroke(P(p))},
    O:(x,y,rx,ry,color)=>{c.fillStyle=color;c.beginPath();c.ellipse(x,y,rx,ry,0,0,2*Math.PI);c.fill()}
   })
   return job.poses.map(([g,h,m])=>{
    const p={...cfg.neutral,mouth:cfg.mouths[m]}
    const [stage,look]=Array.isArray(g)?g:['',g]
    if(look==='down')Object.assign(p,{look:-.22,down:1.82,eyes:.035})
    if(look==='wide')Object.assign(p,{eyes:.87,look:-.91,offsetLid:.12})
    p.blink=look==='blink'?1:({shut:.51,open:.35,lift:.77}[stage]||0)
    if(m==='smile')p.smile=4.8
    if(h===2){p.brow=-11.2;p.intent=-.25;p.eyes+=.09}
    else {p.brow=h*3.1;p.intent=h*.85}
    c.reset();c.lineJoin='round';c.lineCap='round'
    c.scale(s,s);c.translate(...job.anchor);c.rotate((job.angle||0)*Math.PI/180);c.scale(...job.scale)
    c.translate(15.45*1.17-5,60.215*1.17+11)
    ingridFlow(p,0,0,0,1.17)
    return canvas.toDataURL('image/png').split(',')[1]
   })
  },{cfg,job})
  for(const [i,png] of data.entries())
   fs.writeFileSync(path.join(path.dirname(process.argv[2]),i+'.png'),Buffer.from(png,'base64'))
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
