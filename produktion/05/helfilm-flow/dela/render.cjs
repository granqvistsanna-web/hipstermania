// Använd samma huvudrigg, alfa, källklocka och 720p-läsare som omtaget.
// Endast denna process får nya klipp, minspel, ljus och text.
const fs=require('node:fs'), path=require('node:path')
const hd=require('../oppning/hd.cjs')
const cache=path.resolve(process.env.D)
const {clips}=JSON.parse(fs.readFileSync(path.join(cache,'klipp.json')))
const read=file=>fs.readFileSync(path.join(__dirname,file),'utf8')
function replace(s,pattern,repl){
 const next=s.replace(pattern,()=>repl)
 if(next===s)throw Error('Kontrollera gränssnittet till omtaget: '+pattern)
 return next
}
const baseServer=hd.server,basePortrait=hd.portrait
hd.server=function(code){
 let s=baseServer(code)
 const units=clips.map(([id,n,a,b])=>[id,a,b,n])
 s=replace(s,/ const pass=mode==='still'.*/, " const units002="+JSON.stringify(units)+"\n"+`
 const pass=mode==='still'?ids.map(i=>{
   const row=units002.find(([,a,b])=>i>=a&&i<b)
   if(!row)throw Error('Ingen sådan bild '+i)
   return [row[0],i,i+1]
 }):units002.filter(([id])=>!ids.length||ids.includes(id))`)
 s=replace(s,'const n=portrait[label-1][3]','const n=portrait[units002.find(u=>u[0]===label)[3]-1][3]')
 s=replace(s,"'-f','image2pipe'", "'-threads','2','-filter_threads','2','-f','image2pipe'")
 s=replace(s,"'veryfast','-crf','14'","'fast','-crf','15','-g','48','-force_key_frames','expr:eq(mod(n,24),0)'")
 s=replace(s,'p.on(\'pageerror\',console.error)',"const errors=[];p.on('pageerror',e=>errors.push(String(e)));p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})")
 s=replace(s,"if(done){sink.end()", "if(errors.length)throw Error(errors.join('\\n'));if(done){sink.end()")
 if(process.env.FAST){
  const w=Number(process.env.FAST)
  if(![270,360,540,720].includes(w))throw Error('FAST=270, 360, 540, 720')
  s=replace(s,'const body=await new Promise(r=>output.toBlob',
   'const mini=surface('+w+','+w*16/9+');const ctx=mini.getContext("2d");ctx.imageSmoothingQuality="high";ctx.drawImage(output,0,0,mini.width,mini.height);const body=await new Promise(r=>mini.toBlob')
 }
 let scripts='const takeData='+fs.readFileSync(path.join(cache,'v5.json'),'utf8')+';\n'+['regi.js','docka.js','insatser.js','jacka.js','spel.js','text.js'].map(read).join('\n')
 if(process.env.OMSLAG){
  if(process.argv[2]!=='still')throw Error('Omslaget ska bara göras som stillbild')
  // Använd seriens emaljskylt och handritade alfabet från 001.
  let sign=read('../../../04/v11/tiktok/cover.js')
  sign=replace(sign,'TOALETTKÖN','BALKONGEN')
  sign=replace(sign,"key=>letters[key]","key=>skyltDela[key]||letters[key]")
  scripts+='\n'+read('omslag.js')+'\n'+sign
 }
 s=replace(s,"+vertical(lib+extension+extra)})","+vertical(lib+extension+extra)+"+JSON.stringify('\n'+scripts)+"})")
 return s
}
hd.portrait=function(code){
 let s=basePortrait(code)
 const change=(from,to)=>{s=replace(s,from,to)}
 change('if(cue)text002(c,cue[2])','// Textning efter alla kamerarörelser.')
 change("save(x+4.4*Math.tanh(dx/12),y+3.1*Math.tanh(dy/7),1.6*Math.tanh(a/6),s)",
   "enterPose(m.id,k,x+3.6*Math.tanh(dx/12),y+2.6*Math.tanh(dy/7),1.25*Math.tanh(a/6),s)")
 change("save(x,y,tilt,s);c.translate(e?-155:-178,e?-201:-208)", "enterPose(id,k,x,y,tilt,s);c.translate(e?-155:-178,e?-201:-208)")
 change("const height=1-.16*soft-.1*down","const height=(1-.16*soft-.1*down)*(1+(p.eyes||0))")
 change("S(ex,ey-.82*smile,side*brow","S(ex,ey-.82*smile-3.1*(p.eyes||0),side*brow")
 change("const lid=-10+down*13", "const lid=-10-24*(p.eyes||0)+down*13")


 change('portraitFrame(i);metrics.sources','delaFrame(i);metrics.sources')
 change(/ if\(e&&refineEmma\)\{p.contact=contact;emmaBody\(k,j,cell[\s\S]*?(?= const scale=\(e\?1.245:1.17\)\*measure)/,
   ' if(e)p.contact=contact;bodyDela(k,j,cell(k,j))\n')
 change(/ if\(e\)emmaBody\(k,j,img,fx,fy,0\)[\s\S]*?(?= const scale=\(e\?1.245:1.17\)\*zoom)/,
   ' bodyDela(k,j,img)\n')
 change('if(!e)fringe002(k,j)\n \n metrics[m.id]', 'if(!e)fringe002(k,j);restore()\n metrics[m.id]')
 change('restore();if(!e)fringe002(k,j)\n metrics[id]', 'restore();if(!e)fringe002(k,j);restore()\n metrics[id]')
 change('if(k===pack)heldCig();if(k===smoking||k===resting){', 'if(k===pack)heldCig();if(k===smoking||k===resting){armDela()')
 change('emberV(cig.tip-1,cig.ty+1,.13+.83*contact,4.4)', 'emberV(cig.tip-1,cig.ty+1,.13+.83*contact,4.4);restore()')
 change('if(k===resting)emberV(cigs[k][j].tip-1,cigs[k][j].ty+1,.12,4.4)', 'if(k===resting){armDela();emberV(cigs[k][j].tip-1,cigs[k][j].ty+1,.12,4.4);restore()}')
 change('save(203,299,lean)', 'save(203,299,lean+poseDela.arm*.55)')
 change("function fringe002(k,j){overlay002(cell(k,j),96,96,164,101)}","function fringe002(k,j){overlay002(cell(k,j),96,96,150,101)}")
 change('metrics[id]=[...lip,a,...mouth,k,j]', 'metrics[id]=[...lip,a,...p.mouth,k,j]')
 // Oregelbunden kant på det avtorkade glaset. Lampan får rätt ton när
 // han tar fram mobilen och när han blir ensam i bilden.
 change("c.beginPath();c.ellipse(408,228,198,181,-.36,0,Math.PI*2);c.clip()", "c.clip(glasytaDela())")
 change('pendant3(386,107,1.08)','pendant3(camKeys[2],107,1.08)')
 change("save(alone?403:321,202,0,alone?1.06:.93)","bassDela(alone)")
 change('drawPaper(img,0,0,299,360,0,0,299,360)','if(alone)jackaDela(img);else drawPaper(img,0,0,299,360,0,0,299,360)')
 change(/ for\(const x of \[-10,13\]\)\{\s+oval\(x\+1\.6,3,1\.8,2\.55,'#291620'\)[\s\S]*?\n \}/," blickDela(alone)")
 change("glow(205,166-10*dip,55,'#aad9ff55');restore()", "mobilLjusDela(alone,dip);restore()")
 // F06 slutar i höjd med räcket. Bara sista raden av tyget fortsätter nedåt.
 change('drawPaper(sheet,0,347,640,12,44,449,767,260)','drawPaper(sheet,0,358,640,2,44,463.6,767,450)')
 // Äldre kameramärken ligger mitt i de längre replikerna. Flytta
 // bildbytet till klippet, låt Emma stå kvar under sammanhängande tal.
 change('role[6].E[1]=clock002<714?285:254','role[6].E[1]=t<1040?285:254')
 change('role[15].E[1]=clock002<2415?250:258','role[15].E[1]=250+8*ease(2808,2838,t)')
 change('L211 446L205 505L224 555','L207 440L204 462L198 515L219 555')
 // Emma tvekar när hon hör att han ska gå. Spara själva kontakten
 // mellan händerna tills vi ser överlämningen i F11.
 change('const reach=at(2964,3000)', 'const reach=late?ansatsDela(now3):0')
 change('late?gest(now3,3555,15,46)', 'late?metrics.ansats[0]')
 change('blink(late?2940:2792),9*reach)', 'blink(late?2940:2792),24*reach)')
 change('const rise=32*amount','const rise=amount*(32+4.4*beat(3577,3582,3584,3595))')
 // Röken och regnet följer filmklockan när en ny replik fyller ut tagningen.
 s=s.replaceAll('13*t-F*.118','13*t-delFrame*.118')
 change('gata(now3,0,-330,l-20,1020,1)','gata(delFrame,0,-330,l-20,1020,1)')
 change('const [k,x,y,s]=role[N][m.id],j=', 'const [k,x,y,s]=role[N][m.id],j='+'(k===smoking&&pickup?pickup.cel:null)??(')
 change('Math.round(takeFlow(k,i))\n const [dx','Math.round(takeFlow(k,i)))\n const [dx')
 if(process.env.OMSLAG)change('p.down=e?1.39:1.2;p.look=e?.8:-.79','p.down=e?-.23:.4;p.look=e?.84:-.82;p.eyes=e?.13:.2;p.blink=0;p.smile=e?1.6:2.6;p.intent=.9')
 if(process.env.DUMP_FINAL)fs.writeFileSync(path.join(cache,'rig.js'),s)
 return s
}
require('../oppning/render.cjs')
