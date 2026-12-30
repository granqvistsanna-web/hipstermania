const fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process')
const hybrid=path.resolve(__dirname,'../helfilm-hybrid')
const tracks=require('./huvudspar.json')
const sharp=process.env.SKARP==='ja'
const kontakt=process.env.KONTAKT==='ja'
if(kontakt){
 tracks.F01=Array.from({length:96},()=>[150,139,0])
 tracks.F02=tracks.F11=[]
 if(sharp)for(const k of ['F03','F06','F07','F08','F10'])tracks[k]=[]
}
const data=Object.fromEntries(Object.keys(tracks).map(k=>[k,require('./frilagt/'+k+'.json')]))
function frames(k){
 if(process.env.PORTRATT==='ja'&&['F04','F05','F06','F09','F10'].includes(k)){
  const dir=path.resolve(__dirname,'../flow-helkropp/prov/alfa-omgang-02')
  const film=fs.readdirSync(dir).find(f=>f.startsWith(k+'-')&&f.endsWith('.mov'))
  return execFileSync('ffmpeg',['-v','error','-i',path.join(dir,film),'-f','rawvideo','-pix_fmt','rgba','-'],{maxBuffer:100e6})
 }
 if(!Object.hasOwn(tracks,k))throw Error(k)
 return execFileSync('ffmpeg',['-v','error','-i',path.join(__dirname,'frilagt',k+'.mov'),'-f','rawvideo','-pix_fmt','rgba','-'],{maxBuffer:100e6})
}
// Behåll hybridriggens minspel. Hoppa över dess skalle, hud, öron och hår.
const {emmaFlow,emmaLenses}=require('./emma.cjs')
const emma=kontakt||process.env.EMMA==='ny'
function features(src){
 if(emma)src=emmaLenses(src)
 function between(first,last){
  const a=src.indexOf(first),b=src.indexOf(last,a+first.length)
  if(a<0||b<0)throw Error('Kontrollera huvudriggen '+first)
  src=src.slice(0,a)+'if(!p.flow){'+src.slice(a,b)+'}\n'+src.slice(b)
 }
 between('c.save();c.translate(20*v','c.save();c.translate(mid,348)')
 between('const hair=pth(\'M418','const lx=432')
 between('c.fillStyle=gold\n   const lock','c.restore()\n  }')
 return src.replace('const gust=', 'var gust=').replace('shade(c,jaw,red','if(!p.flow)shade(c,jaw,red')
  .replace('shade(c,jaw,apricot','if(!p.flow)shade(c,jaw,apricot')
  .replace('shade(c,circle,red','if(p.flow){c.fillStyle="#e58368";c.fill(circle)}else shade(c,circle,red')
}
const ingrid=process.env.INGRID==='original'?'':fs.readFileSync(__dirname+'/ingrid.js','utf8')
function head(src){
 if(!ingrid&&!emma)return src
 const marker='draw(p,x,y,a,scale){'
 if(!src.includes(marker))throw Error('Kontrollera huvud.js')
 const test=(emma?'if(p.flow&&p.e)return emmaFlow(p,x,y,a,scale)\n':'')+(ingrid?'if(p.flow&&!p.e)return ingridFlow(p,x,y,a,scale)\n':'')
 return ingrid+'\n'+(emma?emmaFlow.toString():'')+'\n'+src.replace(marker,marker+'\n'+test)
}
let code=fs.readFileSync(hybrid+'/render.cjs','utf8')
 .replace("fs.readFileSync('huvud.js','utf8')","head(fs.readFileSync('huvud.js','utf8'))")
 .replace(',rig,v2(', ',features(rig),v2(')
 .replace('+lib+extension})','+lib+extension+extra})')
 .replace('const index=Number(req.url.slice(1))',"if(req.url.startsWith('/flow/')){res.end(frames(req.url.slice(6)));return}\n  const index=Number(req.url.slice(1))")
 .replace('   current=n','   await p.evaluate(n=>loadClips(n),n);current=n')
let extra='\n;const headsFlow='+JSON.stringify(tracks)+',cigs='+JSON.stringify(data)+';\n'+fs.readFileSync(__dirname+'/har.js','utf8')+'\nconst refined='+Boolean(ingrid)+';\n'+fs.readFileSync(__dirname+'/scen.js','utf8')
extra+='\nconst refineEmma='+emma+';\n'+fs.readFileSync(__dirname+'/emma-har.js','utf8')
if(kontakt){
 extra+='\n'+fs.readFileSync(__dirname+'/kontakt.js','utf8')
 // Bara de första 31 rutorna i 16 ändras. Resten är ryggbilden.
 if(sharp){
  const cut=require(hybrid+'/klipp.json').cuts
  if(process.env.SKIFT==='ja')cut.splice(20,3,2876,3008,3030)
  else{
   cut[21]=2804
   code=code.replace('const [label,a,end] of pass){','const [label,a,stop] of pass){const end=label===22&&mode==="film"?2876:stop;')
  }
 }else code=code.replace('const [label,a,end] of pass){','const [label,a,stop] of pass){const end=label===16&&mode==="film"?a+31:stop;')
}
if(sharp){
 extra+='\n'+fs.readFileSync(__dirname+'/skarpa.js','utf8')
 if(kontakt){
  const dialog=fs.readFileSync(hybrid+'/slut-johan/regi.js','utf8')
  extra+='\n'+dialog.slice(dialog.indexOf('const answerKeys'),dialog.indexOf('const drawScene36'))+
    dialog.slice(dialog.indexOf('function profile36'),dialog.indexOf('face=function('))+'\n'+fs.readFileSync(__dirname+'/nytagningar.js','utf8')
 }
}else extra+='\nfunction drawPaper(...args){c.drawImage(...args)}'
if(['alla','par'].includes(process.env.NASA)){
 extra+='\nconst nosePair='+(process.env.NASA==='par')+';'
 extra+='\n'+fs.readFileSync(__dirname+'/nasor.js','utf8')
 code=code.replace('c.reset();frame(i);out.push(metrics)','noseTest(i);out.push(metrics)').replace('r=>output.toBlob','r=>noseBoard.toBlob')
}else if(process.env.NASA){
 if(!/^(?:[A-F]|B[+])$/.test(process.env.NASA))throw Error('Ange A–F, B+, par eller alla')
 extra+='\nglobalThis.noseChoice='+JSON.stringify(process.env.NASA)
}
let vertical
if(process.env.PORTRATT==='ja'){
 const result=require('./tiktok/format.cjs')(code,extra)
 code=result.code;extra=result.extra;vertical=result.vertical
}
new Function('require','__dirname','features','frames','extra','head','vertical',code)(require('node:module').createRequire(hybrid+'/render.cjs'),hybrid,features,frames,extra,head,vertical)
