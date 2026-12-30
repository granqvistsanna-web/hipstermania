// Effektversionen läses som källa, inga tidigare filmfiler skrivs över.
const fs=require('node:fs'),path=require('node:path')
const entry=require.resolve('../dialog-v3/format.cjs')
const v3=require(entry)
const opening=fs.readFileSync(path.join(__dirname,'oppning.js'),'utf8')
require.cache[entry].exports=options=>{
 const result=v3(options)
 const hd=require('./hd.cjs')
 result.code=hd.server(result.code)
 const before=result.vertical
 result.vertical=raw=>{
  let s=before(raw)
  function change(from,to){
   const next=s.replace(from,to)
   if(s===next)throw Error('Saknas i riggen '+from)
   s=next
  }
  change("line('M197 181L204 181L228 160','#f2dfc8',4.3)",'straightCig(lip,X,Y,s)')
  change('p.contact=1;emmaBody(k,j,cell(k,j),fx,fy,rot)','p.contact=1;emmaBody(k,j,cell(k,j),fx,fy,rot);cleanCheek(cell(k,j))')
  change('if(k===smoking||k===resting){','if(k===pack)heldCig();if(k===smoking||k===resting){')
  s+='\n'+opening+'\n'+fs.readFileSync(path.join(__dirname,'tempo.js'),'utf8')
  // Skydda luggens gula pigment även över kinden och halsen.
  change("&&v>(wide?80:157)","&&v>(wide?80:((k==='F01'||k===resting)&&u<242?231:157))")
  change('&&v<235?', '&&v<234?')
  change('clamp((d[i+1]-d[i+2]-33)/32)*clamp((d[i]-154)/48)','clamp((d[i+1]-d[i+2]-27)/30)*clamp((d[i]-139)/52)')
  change('gold*(k===mobile?23:10)','gold*(k===mobile?25:16)')
  change('gold*(k===mobile?49:37)','gold*(k===mobile?50:42)')
  change(/  save\(\);c.beginPath\(\);c.rect\(0,0,l-19,440\)[\s\S]*?  restore\(\)/,'  gata(now3,0,-330,l-20,1020,1)')
  change(/ const r=seed\(23\)\n for\(let i=0;i<95;[\s\S]*?(?= canV\(x,y,w\))/, '')
  change('j<780;j++','j<126;j++')
  change("fill('M10 198C-2 188 6 185 10 189C14 184 22 188 10 198Z','#c84c4a')","line('M10 198C-2 188 6 185 10 189C14 184 22 188 10 198Z','#627080',1.45)")
  change('gap=open*161','gap=open*203')
  change('const s=1.36\n  // Dörren','const s=1.86\n  // Dörren')
  change('edge-194*ease(.62,1,open)','edge-275*ease(.62,1,open)')
  change('save(edge+161-240*s,35,0,s)','save(edge+203-240*s,-7,0,s)')
  change('take(2472,2506,0,13)','gest(now3,3021,0,13)')
  change('take(2884,2952,0,83)','gest(now3,3452,0,83)')
  change('turnFrame3(now3)','gest(now3,3019,14,82)')
  change('Math.round(36*at(864,916))','gest(now3,1278,0,36)')
  change('late?take(2964,3007,15,46):take(2772,2803,0,8)','late?gest(now3,3555,15,46):gest(now3,3334,0,8)')
  change('late?58:take(2804,2875,8,15)','late?58:gest(now3,3402,8,15)')
  change("const img=cell('F09',j)","const j=gest(now3,alone?3623:3257,alone?44:0,alone?77:71),img=cell('F09',j)")
  change('const j=alone?44+Math.round(.7*T):','const previousSpeed=alone?44+Math.round(.7*T):')
  change('j=Math.round(takeFlow(k,i))','j=N===12&&k===smoking?gest(now3,1838,21,26)+gest(now3,1906,0,-5)+gest(now3,2009,0,4)+gest(now3,2071,0,-4):Math.round(takeFlow(k,i))')
  change('Math.round(9+Math.max(-9,Math.min(9,t*.74)))','gest(now3,left?1715:1692,0,18)')
  change(/const j=Math.round\(6\+10\*.*$/m,'const j=t<170?gest(t,93,6,16)+gest(t,134,0,-10):gest(t,216,6,15)+gest(t,273,0,-9)')
  change("drawPaper(cell('F08',j),0,0)", "doorActor(cell('F08',j),j)")
  const edit=JSON.parse(fs.readFileSync(path.join(process.env.D,'redigering.json')))
  change('clock002=motion3(part,t)','clock002=motion3(part,part===6&&t<1145?Math.round(t<851?733+(t-733)*67/118:t<1135?t-51:1084+(t-1135)*6.1):t)')
  s+='\ndialogue002.splice(0,dialogue002.length,...'+JSON.stringify(edit.subs)+');lips3.E.splice(733,521,...'+JSON.stringify(edit.mouth)+');'
  // Bild 2 har också en äldre figur i bakgrunden från grundriggen.
  change(/  motion\('pass',.*?;restore\(\)/,'  restore()')
  return hd.portrait(s)
 }
 return result
}
require('../effekter/render.cjs')
