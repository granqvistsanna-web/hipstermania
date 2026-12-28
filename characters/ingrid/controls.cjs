const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync('dist/index.html','utf8');
const parts={}, els={},events={},files=[];
let t=0,frame,clock;
function el(id){
 return {id,dataset:{},style:{setProperty(){}},children:[],appendChild(e){this.children.push(e)},classList:{toggle(){return false},contains(){return false}},click(){if(this.onclick)this.onclick();else files.push(this.download)},setAttribute(k,v){this[k]=v},getScreenCTM(){return {a:1,d:1,e:0,f:0}},getBoundingClientRect(){return {x:0,y:0,width:400,height:200}},setPointerCapture(){},hasPointerCapture(){return true},remove(){},querySelector(key){return parts[key]??=el(key)}};
}
for(const match of html.matchAll(/ id="([\w-]+)"[^>]*>/g))els[match[1]]=el(match[1]);
els.ingrid=el('ingrid');
for(const id of ['lids','open','tilt'])Object.assign(els[id],{min:id==='tilt'?-23:0,max:id==='tilt'?23:100});
const context={document:{querySelectorAll:()=>[],getElementById:k=>els[k],createElement:()=>el(),body:el('body'),addEventListener:(k,fn)=>events[k]=fn},URL,Blob,matchMedia:()=>({matches:false}),performance:{now:()=>t},clearTimeout(){clock=null},setTimeout(fn){clock=fn},requestAnimationFrame(fn){frame=fn},cancelAnimationFrame(){frame=null}};
vm.createContext(context);
for(const script of html.matchAll(/<script>([\s\S]*?)<\/script>/g))vm.runInContext(script[1],context);
const state=()=>vm.runInContext("({...pose})",context);
assert.equal(els.faces.children.length,6);
for(const b of els.faces.children)b.click();
assert.equal(state().mouth,'o');
els.center.click();assert.equal(state().x,0);
els.pad.onpointerdown({button:0,clientX:12,clientY:188});assert.equal(state().x,-1);assert.equal(state().y,1);
els.portrait.onpointermove({clientX:500,clientY:100});assert.equal(state().x,1);assert.equal(state().y,-1);
els.blink.click();frame(t+=170);assert(parts['[data-part="left"]'].innerHTML.includes('ry="0"'));frame(t+=270);
for(const b of els.mouths.children){b.click();assert.equal(state().mouth,b.dataset.key)}
for(const [id,value] of [['open',77],['lids',42],['tilt',-19]])els[id].oninput({target:{value}});
assert.equal(state().open,.77);assert.equal(state().lids,.42);assert.equal(state().tilt,-19);
els.demo.click();for(let i=0;i<130&&frame;i++)frame(t+=42);
assert.equal(els.tiltVal.textContent,'-19°');
els.export.click();els.save.click();assert.deepEqual(files,['Ingrid.svg','Ingrid-pose.json']);
els.reset.click();assert.equal(state().tilt,0);
console.log('Pass: simulated events, pose selection, movements, mouth shapes, blink, timeline, save, reset');
