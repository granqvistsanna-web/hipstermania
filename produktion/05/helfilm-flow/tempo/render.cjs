// Använd Dela oförändrad. Lägg vår regi sist i webbläsaren och mappa från
// färdig film till ursprungsrutan. Stillbildsprover anropas med omtagets nummer.
const fs=require('node:fs'),path=require('node:path')
const {createRequire}=require('node:module')
const d=path.resolve(process.env.D)
const entry=require.resolve('../dela/render.cjs')
const still=process.argv[2]==='still'
const data=JSON.parse(fs.readFileSync(path.join(d,'tempo.json'),'utf8'))
const recipe=fs.readFileSync(entry,'utf8')
function replace(s,a,b){
 if(!s.includes(a))throw Error('Kontrollera Dela vid '+a)
 return s.replace(a,()=>b)
}
const lib=['tagning.js','hallen.js','elvan.js','vagn315.js','instagram.js','regn.js','lankar.js','regi.js','kontur.js','tidslinje.js']
const script='\nconst tempoKlipp='+JSON.stringify({...data,still})+';\n'+lib.map(name=>fs.readFileSync(path.join(__dirname,name),'utf8')).join('\n')
let core=replace(recipe,' if(process.env.OMSLAG){',' scripts+=nyRegi\n if(process.env.OMSLAG){')
core=replace(core,'let s=baseServer(code)',`let s=replace(baseServer(code),"path.join(d,'flow',key,ix)","path.join(d,'lager',key,ix)")`)
core=replace(core,' scripts+=nyRegi',String.raw`
 // Låt ordgränserna styra radbrytningen men använd en enda textfärg.
 scripts=replace(scripts,'const gold=ease(start-2,start+1,i)','')
 const accent=scripts.slice(scripts.indexOf('  const pos=l.indexOf(mark)'),scripts.indexOf('\n }\n restore()\n metrics.text='))
 if(!accent.includes('c.globalAlpha=gold')||accent.length>750)throw Error('Kontrollera textfärgen')
 scripts=replace(scripts,accent,'')
 scripts=replace(scripts,'Math.min(95,delFrame-1847)','Math.min(95,24+.699*(delFrame-1847))')
 scripts=replace(scripts,'drawPaper(hand,0,0)\n save();c.transform(.99','if(photo)fotoHandT(hand,delFrame);else drawPaper(hand,0,0)\n save();c.transform(.99')
 scripts=replace(scripts,'thumb3(hand)\n restore()\n metrics.phone','if(photo)fotoTummeT(hand,delFrame);else thumb3(hand)\n restore()\n metrics.phone')
 scripts=replace(scripts,'c.arc(90,132,3+u*24','c.arc(90,delFrame<1898?192:132,3+u*24')
 scripts=replace(scripts,"i===8?'#ffd07c':'#ffedcd'","'#fff7e7'")
 scripts=replace(scripts,"'#fff2dd7e',3.1","'#fff7e700',3.1")
 scripts=replace(scripts,'metrics.tally=n','metrics.tally=n;metrics.markering="#fff7e7"')
 scripts=replace(scripts,'metrics.text=[size,','metrics.textfarg="#fff7e7";metrics.text=[size,')
 scripts=replace(scripts,'const tiltHead=Math.abs(nod)>=.02',
    'const tiltHead=Math.abs(nod)>=.02;if(e)halsT(k,j,nod,img)')
 scripts=replace(scripts,"if(e)fill('M129 224L135 206L150 188L175 189L171 216L169 223Z',","if(e&&k===leaning&&j>=22)fill('M129 224L135 206L150 188L175 189L171 216L169 223Z',")
 scripts+=nyRegi`)
if(!still){
 core=replace(core,'const units=clips.map','const units=partier.map')
}
core=replace(core,' if(process.env.DUMP_FINAL)fs.',String.raw`
 // När även exemplet med Emma använder den fristående figuren följer glöden
 // hennes handled på exakt samma sätt som i tagningarna med båda.
 change('if(k===resting){armDela();emberV(cigs[k]','if(k===resting||k===smoking){armDela();emberV(cigs[k]')
 change('if(e){p.contact=1;emmaBody(k,j,cell(k,j)','if(e){p.contact=1;halsT(k,j,0,cell(k,j));emmaBody(k,j,cell(k,j)')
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
const run=new Function('require','__dirname','partier','nyRegi','modeTestFilm',core)
run(createRequire(entry),path.dirname(entry),data.parts,script,!still)
