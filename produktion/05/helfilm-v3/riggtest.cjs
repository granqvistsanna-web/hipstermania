// Isolerad siluett i exakt samma Canvas-motor. Mät fyrsammanhängande hål.
const {chromium}=require('playwright'),fs=require('node:fs'),path=require('node:path')
const d=process.env.D,source='../bildmanus/rutor/07.png',broken=process.argv.includes('--fel')
async function test(){
 const b=await chromium.launch({args:['--disable-gpu']})
 try{
  const p=await b.newPage(),errors=[];p.on('console',m=>{if(m.text().startsWith('gap'))console.log(m.text())})
  p.on('pageerror',e=>errors.push(e.message))
  await p.addScriptTag({content:'const edit='+JSON.stringify(require('./klipp.json'))+',speech='+JSON.stringify(require('./mun.json'))+';\n'+['mesh','lager','spel','rum','figur','poser','scener','insatser','film'].map(n=>fs.readFileSync(n+'.js','utf8')).join('\n')})
  const areas=await p.evaluate(async ({url,broken})=>{
   photo.src=url;await photo.decode();await setup(7,{})
   const areas=[],width=850,height=1080,queue=new Int32Array(width*height)
   for(let i=840;i<919;i++){
    F=i;f=i-840;metrics={index:i,triangles:0}
    c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,1920,1080)
    c.scale(Z,Z);characters()
    if(broken&&i===896)c.clearRect(219,175,12,12)
    const pix=c.getImageData(96,0,width,height).data
    const air=idx=>pix[4*idx+3]===0
    let largest=0
    for(let n=0;n<width*height;n++){
     if(!air(n))continue
     let top=0,tail=0,border=false
     function visit(k){if(air(k)){pix[k*4+3]=255;queue[tail++]=k}}
     visit(n)
     while(top<tail){
      const k=queue[top++],x=k%width
      if(!x||x===width-1||k<width||k>=width*(height-1))border=true
      if(x)visit(k-1);if(x<width-1)visit(k+1)
      if(k>=width)visit(k-width);if(k<width*(height-1))visit(k+width)
     }
     if(!border){largest=Math.max(largest,tail);if(tail>12)console.log('gap',i,(96+n%width)/Z,Math.floor(n/width)/Z,tail)}
    }
    areas.push(largest)
   }
   return areas
  },{url:'data:image/png;base64,'+fs.readFileSync(source).toString('base64'),broken})
  const metrics={char:'Emma',clip:'07',held:true,torch:'off',fps:24,viewport:[1920,1080],crop:[96,0,850,1080],scale:{pxPerSkeletonUnit:1920/816},holes:{maxAreaPx:Math.max(...areas),areas},errors}
  const out=path.join(d,broken?'negativ':'normal')
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'metrics.json'),JSON.stringify(metrics,null,2))
  console.log(out,metrics.holes.maxAreaPx)
 }finally{await b.close()}
}
test().catch(e=>{console.error(e);process.exitCode=1})
