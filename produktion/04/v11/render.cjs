// V11 keeps the Duo performance clock. Dialogue, visemes and subtitles run on the new clock.
const fs=require('node:fs'),path=require('node:path')
const parent=path.join(__dirname,'../v10/helfilm'),entry=path.join(parent,'render.cjs')
const local=require('node:module').createRequire(entry)
const work=path.resolve(__dirname,'../../../renders/v11')
Object.assign(process.env,{ICA10:'1',TAJT:'1',KONTINUITET:'1',GREPP:'1',SAMSPEL:'1',SAMREGI:'1'})
delete process.env.GPU
const replace=(s,a,b)=>{
 if(!s.includes(a))throw Error('Missing render anchor '+a)
 return s.replace(a,()=>b)
}
let studio=fs.readFileSync(parent+'/studio.cjs','utf8')
studio=studio.slice(0,studio.indexOf('const captions='))+'const captions=require('+JSON.stringify(work+'/text.json')+')\n'+studio.slice(studio.indexOf('const wide='))
studio=studio.replaceAll('window.outputFrame','window.audioFrame')
studio=replace(studio,'mobil.caption(out,frame,sub,u)',
 'if(window.audioFrame>=2543&&window.audioFrame<2604)mobil.text(out,sub,294);else mobil.caption(out,frame,sub,u)')
studio=replace(studio,'preview?432:1080;stage.height=preview?768:1920','preview?432:720;stage.height=preview?768:1280')
const mod={exports:{}}
// Pass the new dialogue clock into the queue mesh without changing earlier films.
const loader=path.resolve(parent,'../../v6/granskning/load-door.cjs')
const queue={exports:{}}
const loaderCode=replace(fs.readFileSync(loader,'utf8'),"read('../../biroller/mesh.js')",
 `read('../../biroller/mesh.js')
 .replace('      face(r,p,line,f)', ${JSON.stringify(`      if(name==='point'&&window.speaker11==='K'){
        const [h,width]=window.mouth11
        if(window.audioFrame<3500){
          const t=(window.audioFrame-3226)/32
          p.lift=-38;p.reach=-4;p.look=.81;p.turn=-.04+.04*Math.sin(t*Math.PI)
          p.nod=2+10*Math.pow(Math.sin(t*Math.PI),2)
        }
        face(r,p,{f,chars:[[0,width<6?'o':'a']],env:[h/8]},f)
      }else face(r,p,line,f)`)})`)
new Function('require','__dirname','module',loaderCode)(require('node:module').createRequire(loader),path.dirname(loader),queue)
new Function('require','__dirname','module',studio)(name=>name===loader?queue.exports:local(name),parent,mod)
const original=local('./duo/rigg.cjs')
const rig={...original,studio(html,root){
 return replace(original.studio(html,root),'window.duoFilm.face(p)',`window.duoFilm.face(p)
  if(window.speaker11 && (p.role==='E'||p.role==='I')){
    p.mouth=p.role===window.speaker11?window.mouth11:[0,6,0,0]
    p.jaw=p.mouth[0]*.22
  }`)
}}
let source=fs.readFileSync(entry,'utf8')
function edit(a,b){source=replace(source,a,b)}
edit("require('./studio.cjs')","studio11")
edit("require('./ica/rigg.cjs')","rig11")
edit("'renders/ica10'","'renders/v11'")
edit('if(newRig)await rig.installShoes(page)','if(newRig)await rig.installShoes(page);await rig.install(page,root)')
edit('if(finish)rig.tail(timeline)','if(finish)rig.tail(timeline);const audio11=require(target+"/tid.json")')
edit('([rows,poses,time])','([rows,poses,time,sound])')
edit('window.takeFrame=n=>{',`window.takeFrame=index=>{
    const [n,speaker,shape]=sound[index]
    window.audioFrame=index;window.speaker11=speaker;window.mouth11=shape`)
edit('[timeline,poses,clock]','[timeline,poses,clock,audio11]')
source=source.replaceAll('=timeline.length','=audio11.length').replaceAll('b>timeline.length','b>audio11.length')
new Function('require','__dirname','__filename','studio11','rig11',source)(local,parent,entry,mod.exports,rig)
