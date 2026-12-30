// Allt görs i en egen process. Behåll 002:s kamera, riggar och ljudklocka som bas.
const fs=require('node:fs'),path=require('node:path')
Object.assign(process.env,{FLOW:'1',EMMA:'ny',KONTAKT:'ja',SKARP:'ja',PORTRATT:'ja'})
const folder=process.env.D=path.resolve(process.env.D)
const track=fs.readFileSync(path.join(folder,'tracks.json'),'utf8')
const script=name=>fs.readFileSync(__dirname+'/'+name+'.js','utf8')
const previous=require('../tiktok/format.cjs')
require.cache[require.resolve('../tiktok/format.cjs')].exports=(code,extra)=>{
 const original=previous(code,extra)
 code=original.code.replace('res.end(frames(req.url.slice(6)))',`{
    const id=req.url.slice(6)
    if(!/^[A-Za-z0-9-]+$/.test(id))throw Error(id)
    fs.createReadStream(path.join(d,id+'.rgba')).pipe(res)
   }`)
 function vertical(raw){
  let s=original.vertical(raw)
  function change(from,to){
   const next=s.replace(from,to)
   if(s===next)throw Error('Kontrollera 002-källan '+from)
   s=next
  }
  // Kontur och färg före uppskalningen. Håll samma ockra även i motbild.
  change(/const gold=\(k==='F07'.+/, `const gold=(k==='F06'||k==='F07'||k==='F03'||k==='F01'||k.startsWith('Ingrid'))&&v<235?
    clamp((d[i+1]-d[i+2]-33)/32)*clamp((d[i]-154)/48):0`)
  change('rim)+gold*15','rim)+gold*(k===mobile?23:10)')
  change('rim)+gold*29','rim)+gold*(k===mobile?49:37)')
  change('const rim=edge*(emma?.74:.6)','const rim=edge*(emma?.27:.24)')
  change("const amber=emma?",`if((emma||k==='F11'||k==='F02'||k==='F01'||k===resting)&&v>(wide?80:157)&&d[i]>120&&d[i]-d[i+1]>21&&d[i+1]-d[i+2]>35){
    const high=clamp((d[i+1]-d[i+2]-33)/32)
    d[i+1]=mix(d[i+1],d[i]*.615,high);d[i+2]=mix(d[i+2],d[i]*.49,high)
  }
  const amber=emma?`)
  // Spill mellan fingrarna i F11. Behåll pappret och filtret utanför hudområdet.
  change('const amber=emma?',`if(k==='F08'&&j>32&&u<151&&v>150&&v<280&&d[i]>111){
    const R=d[i],G=d[i+1],B=d[i+2],weight=clamp((G-R*.55+3)/32)
    d[i+1]=mix(G,R*.55,weight);d[i+2]=mix(B,R*.42,weight)
  }
  if(k==='F11'&&u>115&&u<335&&v>76&&v<235&&d[i+2]<135){
    const R=d[i],G=d[i+1],B=d[i+2],mixing=clamp((G-R*.50+6)/17)*clamp((191-R)/44)
    d[i+1]=mix(G,R*.41,mixing)
    d[i+2]=mix(B,R*.36,mixing)
  }
  const amber=emma?`)
  change('spill*14','spill*4')
  change('spill*10','spill*3')
  change('alpha-127)*3.25','alpha-127)*4.65')
  change('const scale=e?1.245:1.17\n const angle','const scale=(e?1.245:1.17)*measure.tracks[k][j][3]\n const angle')
  change('m.lipXY=duo.draw(p,ax,ay,angle,scale)',`direct002(p,m.id,k,j)
 m.lipXY=duo.draw(p,ax,ay,angle,scale)
 if(!e)fringe002(k,j)`)
  change("line('M203 182L228 160','#f2dfc8',4.2)", "line('M197 181L204 181L228 160','#f2dfc8',4.3)")
  change('}else lockFlow(fx,fy,rot)','}else fringe002(k,j)')
  change("line('M'+(u+1)+' '+(v+1)+'L'+(X-1)+' '+(Y+2),'#ebdfd4',4.2)",`line('M'+mix(u+1,197,contact)+' '+mix(v+1,181,contact)+'L'+(u+2)+' '+(v+1)+'L'+(X-1)+' '+(Y+2),'#e8d7c6',4.4)`)
  change('const fx=e?187:150+50*turn,fy=e?137:139','const [fx,fy,roll,zoom]=measure.tracks[k][j]')
  change('const scale=e?1.245:1.17,a=e?-6:3*profile','const scale=(e?1.245:1.17)*zoom,a=roll+(e?-6:3*profile);direct002(p,id,k,j)')
  change('const lip=duo.draw(p,-u,-v,a,scale)\n restore()', 'const lip=duo.draw(p,-u,-v,a,scale)\n restore();if(!e)fringe002(k,j)')
  change(/  lockFlow\(fx,fy,0\)[\s\S]*?emberV\(93,197,.21,4\)/,`  line('M151 184L132 185','#db9d56',4.3)
  emberV(94,196,.12,4)`)
  change('Math.round(29*at(858,899)+18*at(899,918))','Math.round(36*at(864,916))')
  change(/  const h=1-blink\s+line\('M117 58[\s\S]*?(?=  profile36\(136,101)/,'  drawJohanEyes(false,blink)\n')
  change(/  line\('M422 47[\s\S]*?(?=  profile36\(437,89)/,'  drawJohanEyes(true,0)\n')
  change('save(188+dip*2,106+7*dip,18+10*dip)','const [bx,by,ba,bs]=measure.tracks.F09[j];save(bx,by,18+ba,bs)')
  change('oval(x,2,5,3.8,\'#fff0cf\');oval(x+1.4,3.2,2.1,2.7,\'#291620\')', "oval(x+1.6,3,1.8,2.55,'#291620')")
  change("t<727?285:254","t<714?285:254")
  change("if(k==='F03'){\n  line('M151", "if(k===resting)emberV(cigs[k][j].tip-1,cigs[k][j].ty+1,.12,4.4);if(k==='F03'){\n  line('M151")
  // Håll kvar hela handleden i dörröppningen, sänk rörelsen under Ingrids haka.
  change('edge-190*ease(.62,1,open)','edge-194*ease(.62,1,open)')
  change('202+55*reach,233+20*reach','202+46*reach,233+25*reach')
  change('6*reach)','9*reach)')
  change('take(2962,3007,15,58)','take(2964,3007,15,46)')
  change('const reach=at(2968,3003)','const reach=at(2964,3000)')
  change("late?5:Math.round(85", "late?85:Math.round(85")
  change("late?-.8:.84", "late?.78:.84")
  change("take(2476,2506,0,85)","take(2474,2511,4,82)")
  change("const t=metrics.index-2988,j=Math.min(95,Math.round(t*2.08))","const t=metrics.index-2988,j=Math.round(track(t,0,1,11,18,24,43,38,64,46,74))")
  change('c.drawImage(cell(mobile,1),-426,-1040,1512,2688)',"drawPaper(cell(mobile,1),-426,-1040,1512,2688);box(0,-300,816,1200,'#0b17295d')")
  change('const hole=N===16?B(2393,2425)', 'const hole=N===16?0')
  change('  wipeWindow(i)','  wiped002(i);wipeWindow(i)')
  change("Math.round(ease(1402,1482,F)*94)", "Math.round(94*clamp((clock002-1474)/69))")
  change('save(421,N===11?257:270,0,1.36)','save(415,N===11?248:251,0,1.285)')
  change("if(off>0)box(0,0,140,223,'rgba(24,22,32,'+off+')')", "if(off>0)box(-1,-1,142,226,'rgba(24,22,32,'+off+')')")
  change("save();clip('M350 195L369 147L411 161V255H343L311 195Z')\n drawPaper(hand,0,0);restore()", "if(off>0)thumb002(hand)")
  change("if(t>=3341)box","finish002(t);if(t>=3341)box")
  change('const q=speech[N===2?10000+metrics.index:N===6?20000+metrics.index:F]', 'const q=speech[N===2?(p.id==="I"?clock002-36:10000+metrics.index):N===6?20000+metrics.index:F]')
  return s+'\nconst measure='+track+';\n'+script('johan')+'\n'+script('regi')
 }
 if(process.env.DIALOG_002==='v3')return require('../dialog-v3/format.cjs')({code,extra,vertical})
 return {code,extra,vertical}
}
require('../../ljud/emma-002/synk.cjs')
