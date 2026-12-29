// Thirty consecutive drawings per shot, all shown once, at 12 fps.
const {chromium}=require('playwright')
const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
const work=path.resolve(process.argv[2])
const shots=[
 [533,624,440,'Överlämningen'],[572,0,420,'Öppningsfliken'],
 [1000,672,440,'Fyra band'],[1558,980,240,'Klunken'],
 [1665,770,332,'Mobilen'],[1940,360,382,'Skägget'],
 [2444,1120,298,'Knackningarna'],[3558,560,224,'Hudsalvan'],
 [3659,544,216,'ICA-kortet'],[3725,488,440,'Håll min öl'],
 [4058,912,440,'Vakten'],[4495,444,440,'Baren?']
]
const run=args=>execFileSync('ffmpeg',['-v','error','-y',...args],{cwd:__dirname})
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  for(const [f,x,y,title] of shots){
   const image=await p.evaluate(({title,f})=>{
    const canvas=document.createElement('canvas')
    canvas.width=1600;canvas.height=80
    const c=canvas.getContext('2d')
    c.fillStyle='#241924';c.fillRect(0,0,1600,80)
    c.font='bold 30px Arial';c.fillStyle='#f9dec5';c.fillText('Före',36,51)
    c.fillStyle='#ff9979';c.fillText('Efter',836,51)
    const sec=Math.floor(f/24),tc=n=>('0'+n).slice(-2)
    c.font='26px Arial';c.textAlign='right';c.fillStyle='#e3c9b8'
    c.fillText(tc(Math.floor(sec/60))+':'+tc(sec%60)+'    '+title,765,51)
    c.fillText('Halvfart',1564,51)
    return canvas.toDataURL().split(',')[1]
   },{title,f})
   fs.writeFileSync(path.join(work,'remsa-'+f+'.png'),Buffer.from(image,'base64'))
  }
 }finally{await b.close()}
 const list=[]
 for(const [f,x,y] of shots){
  const inputs=['ljus','hander'].flatMap(id=>['-threads','2','-ss',String(f/24),'-i','Toalettkon-'+id+'.mp4'])
  const crop='crop=800:640:'+x+':'+y+',setpts=PTS-STARTPTS'
  const out=path.join(work,'par-'+f+'.mp4')
  run([...inputs,'-loop','1','-framerate','24','-i',path.join(work,'remsa-'+f+'.png'),
    '-filter_complex','[0:v]'+crop+'[a];[1:v]'+crop+'[b];[a][b]hstack,drawbox=x=798:y=0:w=4:h=640:c=0x241924:t=fill[pair];[2:v][pair]vstack,setpts=2*PTS[v]',
    '-map','[v]','-frames:v','30','-r','12','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out])
  list.push("file '"+out+"'")
 }
 const file=path.join(work,'par.txt')
 fs.writeFileSync(file,list.join('\n'))
 run(['-f','concat','-safe','0','-i',file,'-c','copy','-movflags','+faststart','Hander-fore-efter.mp4'])
})().catch(err=>{console.error(err);process.exitCode=1})
