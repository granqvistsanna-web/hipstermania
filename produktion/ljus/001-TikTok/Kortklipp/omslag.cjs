// Titlar i samma grad och på samma höjd som kortklippen från Balkongen.
const {execFileSync:run}=require('node:child_process')
const fs=require('node:fs')
const sharp=require('sharp')
process.chdir(__dirname)
const cuts=JSON.parse(run('python3',['-B','-c','from klipp import *; print(json.dumps([[n,a,f,l,t, sum(y-x for x,y in spans(c)[:-1])] for c in CUTS for n,a,b,f,l,t,_ in [c]]))']))
const labels=JSON.parse(run('python3',['-B','titlar.py'],{maxBuffer:4e6}))
async function main(){
  fs.mkdirSync('Omslag',{recursive:true})
  const grid=[]
  for(const [i,[name,a,f,left,title,offset]] of cuts.entries()){
    const crop=name.startsWith('001-10-')?'setsar=1':'crop=846:1504:'+left+':416,scale=1080:1920:flags=lanczos'
    const still=run('ffmpeg',['-v','error','-ss',((f-a+offset)/24).toFixed(9),'-i',name+'.mp4','-frames:v','1','-vf',crop,'-f','image2pipe','-c:v','png','-'],{maxBuffer:12e6})
    const jpg='Omslag/'+name.slice(0,6)+'.jpg'
    await sharp(still).composite([{input:Buffer.from(labels[title])}]).jpeg({quality:96,chromaSubsampling:'4:4:4'}).toFile(jpg)
    grid.push({left:(i%5)*273,top:Math.floor(i/5)*483,input:await sharp(jpg).resize(270,480).png().toBuffer()})
  }
  await sharp({create:{width:1362,height:963,channels:3,background:'#ffefdc'}}).composite(grid).jpeg({quality:94}).toFile('Omslag.jpg')
}
main().catch(e=>{console.error(e);process.exitCode=1})
