// Använd Dela oförändrad. Lägg vår regi sist i webbläsaren och mappa från
// färdig film till ursprungsrutan. Stillbildsprover anropas med omtagets nummer.
const fs=require('node:fs'),path=require('node:path')
const {createRequire}=require('node:module')
const d=path.resolve(process.env.D)
const entry=require.resolve('../dela/render.cjs')
const still=process.argv[2]==='still'
const settings=require('../../../character-look.json')
const look=process.env.CHARACTER_LOOK||settings.default
if(!Object.hasOwn(settings.suffix,look))throw Error('Okänd figurstil '+look)
const data=JSON.parse(fs.readFileSync(path.join(d,'tempo.json'),'utf8'))
for(const part of data.parts)if(part[0]===10)part[1]=11
const recipe=fs.readFileSync(entry,'utf8')
function replace(s,a,b){
 if(!s.includes(a))throw Error('Kontrollera Dela vid '+a)
 return s.replace(a,()=>b)
}
const lib=['tagning.js','hallen.js','elvan.js','vagn315.js','instagram.js','regn.js','lankar.js','leder.js','regi.js','kontur.js','omtag.js','knackning.js','balkong.js','paket.js','overlamning.js','tidslinje.js']
const handBild=fs.readFileSync(path.join(__dirname,'knackning','Emma.png'),'base64')
if(look!=='paper')lib.push('figurton.js')
if(process.env.SMS_2012==='1')lib.push('sms-2012/skarm.js')
const script='\nconst handPngT="data:image/png;base64,'+handBild+'";\nconst tempoKlipp='+JSON.stringify({...data,still,look})+';\n'+lib.map(name=>fs.readFileSync(path.join(__dirname,name),'utf8')).join('\n')
let core=replace(recipe,' if(process.env.OMSLAG){',' scripts+=nyRegi\n if(process.env.OMSLAG){')
const folder=look==='paper'?"'lager'":"['IgOrd','IgMeny','Elvan'].includes(key)?'lager':'figurer'"
core=replace(core,'let s=baseServer(code)',`let s=replace(baseServer(code),"path.join(d,'flow',key,ix)","path.join(d,${folder},key,ix)")`)
core=replace(core,' scripts+=nyRegi',String.raw`
 // Låt ordgränserna styra radbrytningen men använd en enda textfärg.
 scripts=replace(scripts,'const gold=ease(start-2,start+1,i)','')
 scripts=replace(scripts,' avatarDela(124,20,10)',' metrics.smsKontakt="Basisten"')
 const accent=scripts.slice(scripts.indexOf('  const pos=l.indexOf(mark)'),scripts.indexOf('\n }\n restore()\n metrics.text='))
 if(!accent.includes('c.globalAlpha=gold')||accent.length>750)throw Error('Kontrollera textfärgen')
 scripts=replace(scripts,accent,'')
 scripts=replace(scripts,'Math.min(95,delFrame-1847)','Math.min(95,24+.699*(delFrame<1847?delFrame-1821:delFrame-1847))')
 scripts=replace(scripts,'drawPaper(hand,0,0)\n save();c.transform(.99','if(photo)fotoHandT(hand,delFrame);else drawPaper(hand,0,0)\n save();c.transform(.99')
 scripts=replace(scripts,'thumb3(hand)\n restore()\n metrics.phone','if(photo)fotoTummeT(hand,delFrame);else thumb3(hand)\n restore()\n metrics.phone')
 // Tummen och zoomen visar trycken på Instagram. Ta bort ringarna på glaset.
 scripts=replace(scripts,/  \/\/ Dubbeltrycket[^\n]*\n  for\(const a of \[1865,1873,1907,1914\]\)\{[\s\S]*?\n  \}\n/,'')
 scripts=replace(scripts,' if(delFrame>=1163&&delFrame<1207)nioDela(delFrame)','')
 // Efter pausklippet följs ruta 325 direkt av Ingrid på 329.
 // Behåll asken tills motbilden tar över.
 scripts=replace(scripts,'if(t>=281&&t<325)antalDela(2,t-281)','if(t>=281&&t<329)antalDela(2,t-281)')
 scripts=replace(scripts,'portraitFrame(i<90?i-40:t)', 'portraitFrame(i>=1807&&i<1821?1731:i<90?i-40:t)')
 scripts=replace(scripts,'metrics.text=[size,','metrics.textfarg="#fff7e7";metrics.text=[size,')
 const gammalLed=scripts.slice(scripts.indexOf('function bodyDela(k,j,img){'),scripts.indexOf('// 002:s nya ljud är'))
 if(!gammalLed.includes('const armMask')||gammalLed.length>3500)throw Error('Kontrollera ledmaskerna')
 scripts=replace(scripts,gammalLed,'function bodyDela(k,j,img){helKroppT(k,j,img)}\n')
 scripts=replace(scripts,'if(part002===7)fingertoppDela(delFrame)','if(nyIngridT())fingertoppDela(delFrame)')
 scripts=replace(scripts,'if(part002===8&&t>1364&&t<1383){','if(!nyIngridT()&&part002===8&&t>1364&&t<1383){')
 // Byt bara asken och greppet i Dela. Behåll fodret, de räknade
 // cigaretterna, handleden och den stickade mudden från samma rörelse.
 const framsida=scripts.slice(scripts.indexOf(' // Styva sidor,'),scripts.indexOf(' // Ribbstickad mudd'))
 if(!framsida.includes('Fyra fingrar')||framsida.length>2800)throw Error('Kontrollera greppet i Dela')
 scripts=replace(scripts,framsida,' askFramT(n,lid,st,large)\n')
 scripts=replace(scripts,'const lid=clamp(open),ct=', 'const lid=lockTidT(n,large,open),ct=')
 const rygg=scripts.slice(scripts.indexOf(' if(lid<.97){'),scripts.indexOf(' save(-13,-32)'))
 if(!rygg.includes('53*st')||rygg.length>200)throw Error('Kontrollera askens bakkant')
 scripts=replace(scripts,rygg,'')
 scripts=replace(scripts,'if(ct<.4){','if(lid>.04){')
 scripts=replace(scripts,'Math.min(1,.5-.7*ct),0,-37*st','gT(.04,.64,lid)*(1+.11*st),0,0')
 // Slutets tvåbild kommer från en enda obruten Flow-tagning av Emma.
 scripts=replace(scripts,"  flowActor('E',leaning,0,264,238,1.08,0,.81)\n  offerDela(age)","  sistaEmmaT(age)")
 scripts+=nyRegi`)
if(!still){
 core=replace(core,'const units=clips.map','const units=partier.map')
}else{
 // Använd rätt scenpaket även för provrutorna före det nya dörrklippet.
 core=replace(core,'const units=clips.map','const units=clips.map(([id,n,a,b])=>[id,id===10?11:n,id===18?'+data.order[data.dorr[1]]+':a,id===17?'+data.order[data.dorr[1]]+':b]).map')
}
core=replace(core,' if(process.env.DUMP_FINAL)fs.',String.raw`
 change('async function renderHD(i){','async function renderHD(i){\n await lasKnackT(i)')
 change("drawPaper(cell('F11',j),-4,-2,824,463.5)", "if(tempoKlipp.svar?.oppning)overlamningT(t);else drawPaper(cell('F11',j),-4,-2,824,463.5)")
 change('gest(now3,3019,14,82)','vandningT()')
 // Näsbryggan sitter bakom bågarna på samma roterande plan. Skär bort
 // de raka resterna av originalets brygga i de två runda utsnitten.
 change('c.drawImage(actors.originalE,630,323,15,20,-11,-14,22,28)','')
 change('for(const side of [-1,1]){\n    c.save();c.translate(108*side,0)', 'bryggaT(c,actors.originalE)\n   for(const side of [-1,1]){\n    c.save();c.translate(108*side,0)')
 change('c.arc(0,0,104,0,Math.PI*2);c.clip()', 'c.arc(0,0,side<0?103:99,0,Math.PI*2);c.clip()')
 // När även exemplet med Emma använder den fristående figuren följer glöden
 // hennes handled på exakt samma sätt som i tagningarna med båda.
 change('if(k===resting){armDela();emberV(cigs[k]','if(k===resting||k===smoking){armDela();emberV(cigs[k]')
 change('if(e){p.contact=1;emmaBody(k,j,cell(k,j)','if(e){p.contact=1;metrics.hals=[k,j,0];emmaBody(k,j,cell(k,j)')
 // F02 finns i två bilder. Den tidiga askningen behåller sin egen klocka.
 change('const t=F-(drop?', 'const t=(drop?fimpTidT():F)-(drop?')
 change('mix(left?290:502,389,reach)','mix(left?290:502,drop?(left?400+7*kT(0,2.1,2.4,6,t):383):389,reach)')
 change("c.rect(316,285,133,130);c.clip('evenodd')","burkKantT()")
 change(' if(drop)restore()\n}\n\n// Skärp papperskanter',' if(drop){burkSlappT();restore()}\n}\n\n// Skärp papperskanter')
 // Mät mungipan efter huvudets alla transformationer, i samma anrop som
 // tecknar läpparna. Låt det fria mungipshörnet öppna sig kring filtret.
 change(' S(u,v,-3-1.6*soft)',' S(u+(p.hallerCigg?(w-6.6)*.78:0),v,-3-1.6*soft)')
 change(' const t=-h*.39,b=h*.84',' if(p.hallerCigg)p.grepp=c.getTransform().translate(-w,L)\n const t=-h*.39,b=h*.84')
 change("  line('M151 184L132 185','#db9d56',4.3)\n  emberV(94,196,.12,4)",'  citatCiggT(p)')
 change("const frameID=k==='F03'&&j>=37?j+17:j","const frameID=k==='F03'&&j>=37&&!nyIngridT()?j+17:j")
 change("activeFrames[k]=k==='F03'&&j>=37?j+17:j","activeFrames[k]=k==='F03'&&j>=37&&!nyIngridT()?j+17:j")
 change(' draw002(start+clock002-original3[part-1][1])',' if(nyIngridT())spelOmtagT(start+clock002-original3[part-1][1]);else draw002(start+clock002-original3[part-1][1])')
 if(polishCharacters){
  change('&&v<234?', '&&v<234?harGuldT(k,u,v,d[i],d[i+1],d[i+2])*')
  change(' ctx.putImageData(new ImageData(d,width,height),0,0)', ' poleraT(d,width,emma,k)\n ctx.putImageData(new ImageData(d,width,height),0,0)')
 }
 if(process.env.DUMP_FINAL)fs.`)
if(process.env.FAST){
 // Enbart provkopior. För slutfilmen renderas varje scen i 1080 x 1920.
 core=replace(core,'return s\n}\nhd.portrait',String.raw`
 if(modeTestFilm) s=replace(s,"'-crf','15'","'-crf','16'")
 return s
}
hd.portrait`)
}
// Samma katalog och require-vägar som vid ett originalbygge av Dela.
const run=new Function('require','__dirname','partier','nyRegi','modeTestFilm','polishCharacters',core)
run(createRequire(entry),path.dirname(entry),data.parts,script,!still,look==='polished')
