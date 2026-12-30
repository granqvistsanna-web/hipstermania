const fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process')
const hybrid=path.resolve(__dirname,'../helfilm-hybrid')
const tracks=require('./huvudspar.json')
const data=Object.fromEntries(Object.keys(tracks).map(k=>[k,require('./frilagt/'+k+'.json')]))
function frames(k){
 if(!Object.hasOwn(tracks,k))throw Error(k)
 return execFileSync('ffmpeg',['-v','error','-i',path.join(__dirname,'frilagt',k+'.mov'),'-f','rawvideo','-pix_fmt','rgba','-'],{maxBuffer:100e6})
}
// Behåll hybridriggens minspel. Hoppa över dess skalle, hud, öron och hår.
const {emmaFlow,emmaLenses}=require('./emma.cjs')
const emma=process.env.EMMA==='ny'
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
if(['alla','par'].includes(process.env.NASA)){
 extra+='\nconst nosePair='+(process.env.NASA==='par')+';'
 extra+='\n'+fs.readFileSync(__dirname+'/nasor.js','utf8')
 code=code.replace('c.reset();frame(i);out.push(metrics)','noseTest(i);out.push(metrics)').replace('r=>output.toBlob','r=>noseBoard.toBlob')
}else if(process.env.NASA){
 if(!/^(?:[A-F]|B[+])$/.test(process.env.NASA))throw Error('Ange A–F, B+, par eller alla')
 extra+='\nglobalThis.noseChoice='+JSON.stringify(process.env.NASA)
}
new Function('require','__dirname','features','frames','extra','head',code)(require('node:module').createRequire(hybrid+'/render.cjs'),hybrid,features,frames,extra,head)
