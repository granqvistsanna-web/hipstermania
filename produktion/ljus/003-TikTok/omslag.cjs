const {data,base}=require('./plan.cjs')
const {execFileSync:run}=require('node:child_process'),sharp=require('sharp')
const labels=JSON.parse(run('python3',['-B','-c',`import sys,json
sys.path.insert(0,'../001-TikTok/Kortklipp')
from titlar import title_svg
print(json.dumps([title_svg(t) for t in json.load(sys.stdin)]))`],{input:JSON.stringify(data.map(d=>d.title)),maxBuffer:4e6}))
async function render(){
 const tiles=[]
 for(const [i,d] of data.entries()){
  const source=base+'003-Lista-utan-text.mp4'
  const still=run('ffmpeg',['-v','error','-ss',(d.frame/24).toFixed(9),'-i',source,'-frames:v','1','-vf',([1,3,8,10,12].includes(i)?'crop=900:1600:90:320,':'')+'scale=1080:1920:in_color_matrix=bt709,format=rgb24','-c:v','png','-f','image2pipe','-'],{maxBuffer:12e6})
  const jpg='Omslag/'+d.id+'.jpg'
  await sharp(still).composite([{input:Buffer.from(labels[i])}]).jpeg({quality:96,chromaSubsampling:'4:4:4'}).toFile(jpg)
  tiles.push({left:i%5*273,top:Math.floor(i/5)*483,input:await sharp(jpg).resize(270,480).png().toBuffer()})
 }
 await sharp({create:{width:1362,height:1446,channels:3,background:'#ffefdc'}}).composite(tiles).jpeg({quality:94}).toFile('Omslag.jpg')
}
render().catch(e=>{console.error(e);process.exitCode=1})
