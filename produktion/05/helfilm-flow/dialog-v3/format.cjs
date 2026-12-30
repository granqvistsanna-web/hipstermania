// Återanvänd kameran och figurernas rörelsekurvor. Dialogen har en egen klocka.
const fs=require('node:fs'),path=require('node:path')
const {cuts,subs}=require('./klipp.json')
const mouth=fs.readFileSync(path.join(process.env.D,'mun.json'),'utf8')
const direction=['regi.js','fonster.js','vandning.js'].map(name=>fs.readFileSync(path.join(__dirname,name),'utf8')).join('\n')
const badge=fs.readFileSync(path.join(__dirname,'../../flow-helkropp/montage-04/FI.png')).toString('base64')
module.exports=function({code,extra,vertical}){
 const source=JSON.parse(code.match(/ const portrait=(\[.*\])/)[1])
 const shots=source.map(([k,a,b,n,i])=>[k,cuts[k-1],cuts[k],n,i])
 if(shots.length+1!==cuts.length)throw Error('Fel antal scener')
 code=code.replace(/ const portrait=.*/, ' const portrait='+JSON.stringify(shots))
   .replace('await p.evaluate(()=>duo.load())',`await p.evaluate(async url=>{await duo.load();window.fi04=new Image();fi04.src=url;await fi04.decode()},'data:image/png;base64,${badge}')`)
 function revised(raw){
  let s=vertical(raw)
  function change(from,to){
   if(s.replace(from,to)===s)throw Error('Kontrollera '+from)
   s=s.replace(from,to)
  }
  change(/const shotList=.*;/,'const shotList='+JSON.stringify(shots)+',dialogue002='+JSON.stringify(subs)+';')
  change('clock002=t;part002=part;view002=camera002(t)','now3=t;part002=part;clock002=motion3(part,t);view002=view3(part,t)')
  change('t<714?285:254','clock002<714?285:254')
  change('t<2415?250:258','clock002<2415?250:258')
  change('draw002(start+t-a)','draw002(start+clock002-original3[part-1][1])')
  change('if(t>=3341)box','if(t>=shotList.at(-1)[2]-7)box')
  change('function johanFlow(j,open,mouth,blink){','function johanFlow(j,open,mouth,blink){mouth=lips3.J[now3]')
  change(/ oval\(70,80,19,21,[^\n]+/,' save(70,103,0,1,.85);c.beginPath();c.arc(0,0,20,0,2*Math.PI);c.clip();c.drawImage(fi04,-20,-20,40,40);restore()')
  change("  c.globalAlpha=1-off", "  if(N===11)screenshot3();else{c.globalAlpha=1-off")
  change(" restore()\n // Lägg tillbaka endast", " }restore()\n // Lägg tillbaka endast")
  change("if(off>0)thumb002(hand)","if(N===11)thumb3(hand);else if(off>0)thumb002(hand)")
  change(/ if\(N!==24\)\{\s+glow\(a,b,238,[\s\S]*?(?= box\(l,0,d-l,h,'#20233820')/,
   ' if(N!==24)pendant3(a,b,h>260?1.18:1)\n if(p>0)coleus3(N===6?p-7:p,h-5,h>265?1.27:1)\n')
  change('r=seed(key),time=metrics.index','r=seed(key),time=N===12?now3:metrics.index')
  change('t=(metrics.index+114*r())','t=((N===12?now3:metrics.index)+114*r())')
  // Bara F07 byter profil. Förflytta dragen genom frontläget i stället för att spegla bilden.
  change('take(2474,2511,4,82)','turnFrame3(now3)')
  change('turn=turning?ease(26,67,j):0,dir=turn>.5?-1:1',
    'head3=turning?turnHead3(j):null,turn=turning?(head3[3]+1)/2:0,dir=1')
  change('const [fx,fy,roll,zoom]=measure.tracks[k][j]',
    'const [fx,fy,roll,zoom]=turning?[head3[0],head3[1],head3[2],1]:measure.tracks[k][j]')
  change('a=roll+(e?-6:3*profile);direct002(p,id,k,j)',
    'a=turning?roll:roll+(e?-6:3*profile);direct002(p,id,k,j);if(turning){p.turn3=head3[3];metrics.head3=[j,...head3]}')
  change('c.translate(5,-11)','const yaw3=p.turn3??-1;if(p.turn3==null)c.translate(5,-11)')
  change('const w=near?14.8:11.6','const w=13.2-1.6*side*yaw3')
  change('const ex=near?20.3:-19.7,ey=(near?-.6:.9)', 'const ex=side*20-.3*yaw3,ey=.15+.75*side*yaw3')
  change('const lift=near?1.1+1.5*smile+2.25*intent:-.3+.5*smile+.52*intent',
    'const lift=mix(1.1+1.5*smile+2.25*intent,-.3+.5*smile+.52*intent,(1+side*yaw3)/2)')
  change("line(p.profile<1?'M-2.15", "if(p.turn3!=null)line('M'+2.15*yaw3+' 15.42L'+15.49*yaw3+' 45.78L'+(yaw3+3*(1-Math.abs(yaw3)))+' 43.25','#a73c31',3.04);else line(p.profile<1?'M-2.15")
  change('const u=-.65+look*.48','const u=.65*yaw3+look*.48')
  change(/  glow\(386,108,151,[\s\S]*?(?=  const k=U\(2730)/,'  pendant3(386,107,1.08)\n')
  // Väder fortsätter i 24 b/s genom de längre replikerna.
  change('metrics.index*(10+k*21)','now3*(10+k*21)')
  return s+'\nconst original3='+JSON.stringify(source)+',lips3='+mouth+';\n'+direction
 }
 return {code,extra,vertical:revised}
}
