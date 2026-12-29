// Use the source cels, intro, dialogue and light controls from the reviewed cut.
// In particular, do not pick up in-progress character sheets or a new street set.
const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
const root=path.resolve(__dirname,'../../../..')
const source=file=>'scenes/film/'+file+'.js'
const original=file=>execFileSync('git',['show','1c10340:'+file],{cwd:root,encoding:'utf8',maxBuffer:50e6})
const read=file=>fs.readFileSync(path.join(root,source(file)),'utf8')
let html=original('produktion/04/fortsattning/polish/Ljusstudio.html')
function replace(old,now){
 if(html.indexOf(old)<0||html.indexOf(old)!==html.lastIndexOf(old))throw Error('Kontrollera källan '+old.slice(0,32))
 html=html.replace(old,()=>now)
}
for(const name of ['ensemble','4a','fortsattning','polish']){
 replace(original(source(name)),(name==='ensemble'?read('hands')+'\n;':'')+read(name))
}
function street(before,after){
 replace(before,'if(handRig.enabled)'+after+';else '+before)
}
street('pen(\'M-4 22l7 -2M-4 26l6 -1.5\',cheek,1)',"handRig.lighter({shape,pen,cheek},strike)")
street('pen(\'M-11 -3l3 -4\',cheek,.85)',"handRig.shield({shape,pen,cheek},cup)")
street('pen(\'M-12 8L-7 4\',cheek,1)',"handRig.smoker({shape,pen,cheek},relax)")
replace('<title>Toalettkön · Riggstudio</title>','<title>Toalettkön · Handstudio</title>')
replace('Toalettkön · Ljusstudio','Toalettkön · Handstudio')
replace('Manus 5   /   Ljusstudio','Manus 5   /   Handstudio')
replace('<div id="light-panel">',`<div id="light-panel">
<h2>Händer</h2>
<div class="row" role="group" aria-label="Handversion">
<button id="old-hands" aria-pressed="false">Före</button>
<button id="new-hands" aria-pressed="true">Efter</button>
</div>`)
replace('function setupLights(){',`function setupLights(){
 for(const [id,on] of [['old-hands',false],['new-hands',true]]){
  $(id).onclick=()=>{
   handRig.enabled=on
   ensemble.useHands(on)
   $('old-hands').setAttribute('aria-pressed',String(!on))
   $('new-hands').setAttribute('aria-pressed',String(on))
   paint(f)
  }
 }`)
fs.writeFileSync(path.join(__dirname,'Handstudio.html'),html)
