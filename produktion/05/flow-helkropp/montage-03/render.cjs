// Separat liggande version. Läs 002:s rigg och tidslinje utan att skriva i originalprojektet.
const fs=require('node:fs'),path=require('node:path'),{createRequire}=require('node:module')
const base=path.resolve(__dirname,'../../helfilm-flow'),sync=path.resolve(base,'../ljud/emma-002')
const read=file=>fs.readFileSync(file,'utf8')
function runModule(code,dir){new Function('require','__dirname','extend',code)(createRequire(dir+'/render.cjs'),dir,extend)}
Object.assign(process.env,{FLOW:'1',EMMA:'ny',KONTAKT:'ja',SKARP:'ja',PORTRATT:'nej',SKIFT:'nej'})
const syncCode=read(sync+'/synk.cjs').split("require(flow?'../../helfilm-flow/render.cjs'")[0]
runModule(syncCode,sync)
const passes=[[4,396,468,4,360],[7,936,1015,7,840],[9,1176,1368,9,1080],[11,1464,1667,11,1368],[13,1772,1990,13,1608],
 [16,2547,2636,16,2383],[17,2636,2708,17,2472],[19,2768,2864,19,2604],[20,2864,2936,20,2700],[21,2936,2968,21,2772],
 [22,2968,3040,22,2804],[23,3040,3172,21,2876],[24,3172,3194,22,3008],[25,3194,3228,20,2700]]
function change(s,find,replace){let v=s.replace(find,replace);if(s===v)throw Error('Saknar '+find);return v}
function extend(code,extra){
 code=change(code,/ const pass=revised\?[^\n]+/, ` const timeline=${JSON.stringify(passes)}
 const pass=mode==='still'?ids.map(i=>[timeline.find(([,a,b])=>i>=a&&i<b)[0],i,i+1]):timeline.filter(([label])=>!ids.length||ids.includes(label))`)
 code=change(code,'const n=revised?units.find(v=>v[0]===label)[3]:label','const n=timeline.find(t=>t[0]===label)[3]')
 code=change(code,'const end=label===22&&mode==="film"?2876:stop','const end=stop')
 code=change(code,'c.reset();frame(i);','c.reset();newFrame(i);')
 code=change(code,'+lib+extension+extra})','+vertical(lib+extension+extra)})')
 const camera=read(base+'/tiktok/kamera.js')
 const kitchen=camera.slice(camera.indexOf('function kitchen002()'),camera.indexOf('// Två repliker'))
 const ext='\nconst newPasses='+JSON.stringify(passes)+';\n'+kitchen+read(__dirname+'/gard.js')+read(__dirname+'/scener.js')
 function vertical(s){
  s=change(s,/  mesh\('jo',19,21[\s\S]*?glow\(337,310-5\*k,62,[^\n]+/,'  kitchen002()')
  s=change(s,"k==='F11'||k==='F06'","k==='F11'||k==='F06'||k==='F04'||k==='F09'")
  s=change(s,"k.startsWith('Emma')||k==='F10'","k.startsWith('Emma')||k==='F10'||k==='F05'")
  s=change(s,'bytes.byteLength!==96*360*640*4',"bytes.byteLength!==(k==='F03'?79:96)*360*640*4")
  s=change(s,"if(k==='F10'&&j>=32)","if(false)")
  s=change(s,"if(e)emmaBody(k,j,img,fx,fy,0)","if(k==='F10')drawPaper(img,10,0);else if(e)emmaBody(k,j,img,fx,fy,0)")
  s=change(s,"if(j<30)drawPaper","if(j<37)drawPaper")
  s=change(s,"if(j>=56){","if(j>=37){")
  s=change(s,'grip?take(893,911,56,75):take(852,889,0,29)','grip?take(901,918,37,62):Math.round(36*clamp((i-879)/22))')
  s=s.replaceAll('N===7&&i>=893','N===7&&i>=901').replace('const grip=i>=893','const grip=i>=901')
  s=change(s,/  limb\('a',362,418,[^\n]+/,'  metrics.gesture=true')
  s=change(s,'if(e&&refineEmma){p.contact=contact;', "if(k==='F05')drawPaper(cell(k,j),0,0);else if(e&&refineEmma){p.contact=contact;")
  s=change(s,/ const h=1-blink\s+line\('M117 58[\s\S]*?(?= profile36\(136,101)/,' drawJohanEyes(false,blink)\n')
  s=change(s,/ if\(N===9\)limb\('other',0,440,-8\+17\*U\(1101,1140,1203,1240\),0,1.1\)\n}/,' if(N===9)emmaBakifran()\n}')
  return s+ext.replace(/  line\('M422 47[\s\S]*?(?=  profile36\(437,89)/,'  drawJohanEyes(true,0)\n')
   .replace(/  oval\(x,2,5,3.8,[^\n]+/,'  oval(x+1.6,3,1.8,2.55,"#291620")')
 }
 return {code,extra,vertical}
}
let source=read(base+'/render.cjs')
source=change(source,"process.env.PORTRATT==='ja'&&['F04'","['F03','F04'")
source=change(source,"if(process.env.PORTRATT==='ja'){","{")
source=change(source,"require('./tiktok/format.cjs')(code,extra)","extend(code,extra)")
runModule(source,base)
