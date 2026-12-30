const fs=require('node:fs'),path=require('node:path'),{chromium}=require('playwright'),{spawn}=require('child_process'),http=require('http')
process.chdir(__dirname)
const d=process.env.D,edit=require('./klipp.json'),speech=require('./mun.json')
const base=['mesh','lager','spel','rum','figur','poser','scener','insatser','film'].map(n=>fs.readFileSync('../helfilm-v3/'+n+'.js','utf8')).join('\n')
const v2=id=>fs.readFileSync('../helfilm-v2/'+id+'.js','utf8')
// Den senare TikTok-versionen av Toalettkön har en rörlig urklippning bakom hakan.
const tiktok=fs.readFileSync('../../04/v11/tiktok/acting.js','utf8')
const bob=tiktok.slice(tiktok.indexOf('function bob('),tiktok.indexOf('function hose(')).replace(/log.push.+/,'')
if(!bob.includes('new Path2D'))throw Error('Saknar nacklinjen i v11/tiktok/acting.js')
const rig=require('../helfilm-v2/rigg.cjs').replace(/const bob=pth\('M214 559[^\n]+/,'const bob=cut11.bob(p,v)')
if(!rig.includes('cut11.bob(p,v)'))throw Error('Huvudriggen har ändrats')
const headSource=['const cut11={bob:'+bob+'}',rig,v2('rum').split('function grain(')[0],v2('regi'),v2('kontakt').split('function strokeFinger')[0],
  v2('dialog').split('function discuss(){')[1].split('body(e,true,0)')[0].replace('const indignation=', 'function positions(){const indignation=')+'return [e,i]}',
  fs.readFileSync('huvud.js','utf8')].join('\n')
const motion07=base.replace('take=B(69,81)','take=B(65,72)')
 .replace('const ax=mix(671','const leave=B(72,79);const ax=122*leave+mix(671')
 .replace('ay=mix(310','ay=107*leave+mix(310')
 .replace('const ca=mix(31,turn,lift)','const ca=-176*B(73,78)+mix(31,turn,lift)')
 .replace('spin(19,0,ca*degree)','spin(19-19*leave,0,ca*degree)')
 .replace('relax=B(67,82)','relax=B(65,79)').replace('160*relax','217*relax')
 .replace('7:[419,402,41]','7:[420,421,40]').replace('7:[192,198,416,65,425,746]','7:[204,199,416,61,443,751]')
const filmBase=motion07
 .replace('M383 484L398 351L511 300L584 477Z','M382 482L393 350L527 265L595 480Z')
 .replace('383,300,211,185','380,263,224,226')
 .replace('47*lid+67*B(313,334)*ease(312,335,x)','39*lid')
 .replace('361+146*(1-u)*(1-tuck)-13*v-12*tuck','361+146*(1-u)*(1-tuck)-13*v-28*tuck')
 .replace('X-52*release,Y+195*release','X-34*release,Y+204*release')
 .replace('M617 307L682 299L709 387L644 427Z','M591 274L704 286L713 406L626 424Z')

 .replace('614,297,100,134','590,267,128,165')
 +'\n;const meshFace=face,meshPlay=playHands,meshLayer=layer;\n'
const lib=filmBase+'\n;const duo=(()=>{const mouths=speech;\n'+headSource+'\n})();\n'+fs.readFileSync('hybrid.js','utf8')+'\n'+fs.readFileSync('troja.js','utf8')+'\n'+fs.readFileSync('match.js','utf8')
const [mode,...args]=process.argv.slice(2)
const versionDir=({ja:'nytt-slut',johan:'slut-johan'})[process.env.SLUT]
const revised=Boolean(versionDir)
const plan=revised?require('./'+versionDir+'/plan.json'):null
const units=revised?plan.units:[]
const extension=revised?'\nconst revision='+JSON.stringify(plan)+';\n'+fs.readFileSync(versionDir+'/regi.js','utf8'):''
async function run(){
 const b=await chromium.launch({args:['--disable-gpu']})
 let sink,previous
 const server=http.createServer((req,res)=>{
  if(req.url=='/'){res.end('<!doctype html>');return}
  const index=Number(req.url.slice(1))
  if(req.method!=='POST'||!Number.isInteger(index)){res.writeHead(404);res.end();return}
  if(mode==='still')req.pipe(fs.createWriteStream(path.join(d,index+'.jpg'))).on('finish',()=>res.end('ok'))
  else{
   if(index!==previous+1)throw Error('Fel ruta '+index)
   previous=index;req.pipe(sink,{end:false});req.on('end',()=>res.end('ok'))
  }
 })
 try{
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
 const p=await b.newPage()
 p.on('pageerror',console.error)
 await p.goto('http://127.0.0.1:'+server.address().port)
 await p.addScriptTag({content:'const edit='+JSON.stringify(edit)+',speech='+JSON.stringify(speech)+';\n'+lib+extension})
 await p.evaluate(()=>duo.load())
 const ids=args.map(Number)
 const src=n=>'data:image/png;base64,'+fs.readFileSync('../bildmanus/rutor/'+String(n).padStart(2,'0')+'.png').toString('base64')
 const pass=revised?(mode==='still'?ids.map(i=>[units.find(v=>v[1]<=i&&v[2]>i)[0],i,i+1]):units.filter(u=>!ids.length||ids.includes(u[0]))):mode==='still'?ids.map(i=>[edit.cuts.findIndex(f=>f>i),i,i+1]):(ids.length?ids:edit.names.map((_,i)=>i+1)).map(n=>[n,edit.cuts[n-1],edit.cuts[n]])
 let current=0
 for(const [label,a,end] of pass){
  const n=revised?units.find(v=>v[0]===label)[3]:label
  if(current!==n){
   await p.evaluate(async ({url,n,more})=>{photo.src=url;await photo.decode();await setup(n,more)},{url:src(n),n,more:Object.fromEntries(({2:[17],16:[10],18:[8],20:[],21:[],22:[]}[n]||[]).map(k=>[k,src(k)]))})
   current=n
  }
  let done
  if(mode==='film'){
   const enc=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','14','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',path.join(d,'film'+label+'.mp4')],{stdio:['pipe','ignore','inherit']})
   sink=enc.stdin;previous=a-1;done=new Promise(ok=>enc.on('exit',ok))
  }
  const stats=await p.evaluate(async({a,end})=>{
   const out=[]
   for(let i=a;i<end;i++){
    c.reset();frame(i);out.push(metrics)
    const body=await new Promise(r=>output.toBlob(r,'image/jpeg',.98))
    if(await (await fetch('/'+i,{method:'POST',body})).text()!=='ok')throw Error('Bildruta '+i)
   }
   return out
  },{a,end})
  if(done){sink.end();if(await done)throw Error(n);fs.writeFileSync(path.join(d,'data'+label+'.json'),JSON.stringify(stats));console.log(label,end-a,new Date().toISOString())}
 }
 }finally{server.close();await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
