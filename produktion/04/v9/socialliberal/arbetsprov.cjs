// Återge arbetskopians verkliga röstspår och lokala bildtider utan att skriva i tagning.
const {chromium}=require('playwright')
const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
const root=path.resolve(__dirname,'../../../..'),src=root+'/renders/tagning',dest=root+'/renders/social-v9/prov'
fs.mkdirSync(dest,{recursive:true})
const start=JSON.parse(fs.readFileSync(src+'/marks.json')).Socialliberal
const rows=JSON.parse(fs.readFileSync(src+'/tider.json')).slice(start)
const end=rows.findIndex(([f,d])=>d?.id===22)
if(end<1)throw Error('Saknar nästa replik')
const frames=rows.slice(0,end)
execFileSync('ffmpeg',['-v','error','-y','-ss',String(start/24),'-i',src+'/mix.wav','-t',String(end/24),dest+'/ljud.wav'])
process.argv=[process.execPath,__filename,'prov','--balans','--wide']
const {setup}=require('../../v6/atelje/render.cjs')
const edit=require('../arbetskopia/lager.cjs')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',args:['--enable-gpu','--enable-accelerated-2d-canvas','--disable-renderer-backgrounding']})
 try{
 const p=await setup(b,{studio:html=>edit(html,root),async install(page){
   await page.addScriptTag({path:path.resolve(__dirname,'../arbetskopia/dorren.js')})
 }})
 for(let i=0;i<end;i+=5){
   const data=await p.evaluate(batch=>batch.map(([n,d])=>{window.dub=d;return pic(n)}),frames.slice(i,i+5))
   data.forEach((s,j)=>fs.writeFileSync(dest+'/'+(i+j)+'.jpg',Buffer.from(s,'base64')))
 }
 }finally{await b.close()}
 execFileSync('ffmpeg',['-v','error','-y','-framerate','24','-i',dest+'/%d.jpg','-i',dest+'/ljud.wav','-frames:v',String(end),'-vf','scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','3','-preset','veryfast','-crf','15','-c:a','aac','-b:a','192k','-movflags','+faststart',__dirname+'/Socialliberal-v9.mp4'])
})().catch(err=>{console.error(err);process.exitCode=1})
