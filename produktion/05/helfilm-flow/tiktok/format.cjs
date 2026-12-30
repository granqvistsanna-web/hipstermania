// Återanvänd samma tagningar och ljudklocka som i 002. Åtkomst via render.cjs.
const fs=require('node:fs')
const read=file=>fs.readFileSync(__dirname+'/'+file,'utf8')
const edit=JSON.parse(read('../../ljud/emma-002/klipp.json'))
const starts=[0,72,168,360,432,576,850,919,1080,1272,1368,1503,1608,1826,2044,2352,2472,2544,2604,2700,2772,2804,2876,3008,2700,2988,3035]
const cuts=[...edit.cuts]
cuts[6]=946
cuts[14]=2208
cuts.splice(22,0,3040,3172,3194)
const scenes=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,21,22,20,23,24]
const shots=starts.map((start,j)=>[j+1,cuts[j],cuts[j+1],scenes[j],start])
const tip=read('../../../04/v11/tiktok/camera.js')
let text=tip.slice(tip.indexOf('function letter('),tip.indexOf(' cut11.finish='))
text=text.replace('function letter','function text002').replace("cut11.log.push(['text',audioFrame,size,x-w/2,y-h/2,x+w/2,y+h/2,lines])","metrics.text=[size,x-w/2,y-h/2,x+w/2,y+h/2,lines]")
const subs=edit.subs.map(([a,b,s])=>[a,b,s.replace(/\s+/g,' ')])
module.exports=function portrait(code,extra){
 code=code.replace(/ const pass=revised\?[^\n]+/, ` const portrait=${JSON.stringify(shots)}
 const pass=mode==='still'?ids.map(i=>{const [label]=portrait.find(([,a,b])=>i>=a&&i<b);return [label,i,i+1]}):portrait.filter(([label])=>!ids.length||ids.includes(label))`)
 .replace('const n=revised?units.find(v=>v[0]===label)[3]:label','const n=portrait[label-1][3]')
 .replace('const end=label===22&&mode==="film"?2876:stop','const end=stop')
 .replace('+lib+extension+extra})','+vertical(lib+extension+extra)})')
 .replace('c.reset();frame(i);','c.reset();portraitFrame(i);')
 const suffix='\nconst shotList='+JSON.stringify(shots)+',dialogue002='+JSON.stringify(subs)+';\n'+text+'\n'+read('kamera.js')
 function vertical(source){
  return source
   .replaceAll("c.setTransform(Z,0,0,Z,0,0);box(-1,-1,W+2,H+2,'#121b27')","startPortrait()")
   .replace(/if\(N===7&&i>=893\)\{c.translate[^\n]+/,'')
   .replaceAll('c.drawImage(clean,0,0,W,H)','stagePortrait(clean)')
   .replace('c.drawImage(panel,0,0,W,H)','stagePortrait(panel)')
   .replaceAll("c.drawImage(noise,0,0,W,H)","grainPortrait()")
   .replace("const grip=i>=893","const grip=false")
   .replace("take(852,889,0,29)","Math.round(29*at(858,899)+18*at(899,918))")
   .replace('const e=id===\'E\',p=duoPose', "if(!includeActor(id))return;const e=id==='E',p=duoPose")
   .replace("if(role[N][m.id])playFlow(m)","if(role[N][m.id]){if(includeActor(m.id))playFlow(m)}")
   .replace("if(N===9)limb('other',0,440,-8+17*U(1101,1140,1203,1240),0,1.1)","")
   .replace("if(j<30)drawPaper(img,0,161,87,75,0,161,87,75)","")
   .replace("if(!e&&refined)lockFlow(fx,fy,rot)","")
   .replace("  clip('M0 176H102L110 202L115 218L141 244H0Z')","  clip('M0 0H0V0Z')")
   .replace("  motion('back',137","  if(false)motion('back',137")
   .replace("for(let l of [true,false]){\n   const k=l?1:-1,r=U(l?5:1","for(let l of []){\n   const k=l?1:-1,r=U(l?5:1")
   .replace(/  mesh\('jo',19,21[\s\S]*?glow\(337,310-5\*k,62,[^\n]+/,'  kitchen002()')
   .replace("k==='F11'||k==='F06'","k==='F11'||k==='F06'||k==='F04'||k==='F09'")
   .replace("k.startsWith('Emma')||k==='F10'","k.startsWith('Emma')||k==='F10'||k==='F05'")
   .replace("if(k==='F10'&&j>=32)","if(false)")
   .replace("  limb('a',362,418,-36+23*(1-u)-7*v,100*(1-u)-8*v,15*(1-u))","")
   .replace("box(edge,0,gap,H,grad(edge,0","box(edge,-340,gap,1240,grad(edge,0")
   .replace("c.rect(left,0,edge+gap-left,H)","c.rect(left,-340,edge+gap-left,1240)")
   .replace("c.drawImage(ironV,0,0,W,H)","portraitRail(y);c.drawImage(ironV,0,0,W,H)")
   +suffix
 }
 return {code,extra,vertical}
}
