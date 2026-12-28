'use strict';
const $=id=>document.getElementById(id);
const icons={reset:'M3 11a9 9 0 1 1 2.4 7M3 4v7h7',download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',play:'M6 4v16l13-8Z',stop:'M5 5h14v14H5Z',eye:'M1.5 12q10.5-16 21 0-10.5 16-21 0ZM15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',target:'M19 12a7 7 0 1 1-14 0 7 7 0 1 1 14 0M12 2v5m0 10v5M2 12h5m10 0h5',blink:'M2 9Q12 21 22 9M6 13l-2 3m8-1v4m6-6 2 3',mouth:'M2 10q8-5 10-2 2-3 10 2-10 16-20 0Zm1 1h18',tilt:'M2 20h20M6 16l-3-9 12-4 3 9Z M18 4q4 2 4 7m-2-2 2 2 1-3',expand:'M4 9V4h5m6 0h5v5M4 15v5h5m6 0h5v-5',collapse:'M9 4v5H4m16 0h-5V4M4 15h5v5m6 0v-5h5',hand:'M7 12V5a1.5 1.5 0 0 1 3 0v5-7a1.5 1.5 0 0 1 3 0v7-5a1.5 1.5 0 0 1 3 0v6-3a1.5 1.5 0 0 1 3 0v7q0 7-6 7H9q-3 0-7-10 1.5-3 5 1Z',code:'M8 6l-6 6 6 6m8-12 6 6-6 6M14 4l-4 16'};
const icon=k=>'<svg width="20" height="20" aria-hidden="true" viewBox="0 0 24 24" fill="'+(['play','stop'].includes(k)?'currentColor':'none')+'" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="'+icons[k]+'"/></svg>';
document.querySelectorAll('i[data-icon]').forEach(el=>el.innerHTML=icon(el.dataset.icon));
const initialOpen={flat:0,smile:0,sad:0,talk:.77,o:.6,teeth:.48};
let pose={...Ingrid.base}, active='Neutral', demoStart=null, blinkStart=null, raf=0, timer;
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
$('auto').checked=!reduced;
$('portrait').innerHTML=Ingrid.svg(pose);
const face=$('ingrid');face.setAttribute('preserveAspectRatio','xMidYMax meet');
function button(container,key,label,html,act){
 const b=document.createElement('button');b.title=label;b.setAttribute('aria-label',label);
 b.dataset.key=key;b.innerHTML=html;b.onclick=act;$(container).appendChild(b);
}
Object.entries(Ingrid.presets).forEach(([name,p],i)=>{
 const miniature=Ingrid.svg(p,'mini'+i,false).replace('0 0 540 500','90 12 390 443').replace('role="img"','aria-hidden="true" preserveAspectRatio="xMidYMax meet"');
 button('faces',name,name,'<div class="thumb">'+miniature+'</div><span>'+name+'</span>',()=>{
   stop();active=name;pose={...p};sync(pose);auto();
 });
});
Object.entries(Ingrid.names).forEach(([key,name])=>{
 button('mouths',key,name,'<svg aria-hidden="true" viewBox="-25 -20 50 42">'+Ingrid.mouth(key,initialOpen[key])+'</svg>',()=>change({mouth:key,open:initialOpen[key]}));
});
function sync(p){
 Ingrid.paint(face,p);
 const pad=$('pad');
 $('dot').style.left='calc('+((p.x+1)*50)+'% - '+p.x*12+'px)';
 $('dot').style.top='calc('+((p.y+1)*50)+'% - '+p.y*12+'px)';
 pad.setAttribute('aria-description','X '+Math.round(p.x*100)+', Y '+Math.round(p.y*100));
 for(const k of ['lids','open','tilt']){
   const slider=$(k), v=Math.round(p[k]*(k==='tilt'?1:100));
   slider.value=String(v);
   slider.style.setProperty('--v',(v-slider.min)/(slider.max-slider.min)*100+'%');
   $(k+'Val').textContent=(k==='tilt'&&v>0?'+':'')+v+(k==='tilt'?'°':' %');
 }
 $('shape').textContent=Ingrid.names[p.mouth];
 for(const group of ['faces','mouths'])for(const b of $(group).children)b.setAttribute('aria-pressed',String(b.dataset.key===(group==='faces'?active:p.mouth)));
}
function change(values){
 stop();active=null;pose=Ingrid.normalize({...pose,...values});sync(pose);auto();
}
function auto(){
 clearTimeout(timer);
 if($('auto').checked&&demoStart===null&&pose.lids<1)timer=setTimeout(blink,4800);
}
function stop(){
 if(demoStart!==null){demoStart=null;$('demo').innerHTML='<i>'+icon('play')+'</i>Spela test';}
 blinkStart=null;cancelAnimationFrame(raf);
}
function blink(){
 stop();clearTimeout(timer);blinkStart=performance.now();sync(pose);raf=requestAnimationFrame(tick);
}
function tick(t){
 if(demoStart!==null){
   const elapsed=Math.max(0,(t-demoStart)/1000);
   if(elapsed>=IngridTake.duration){stop();sync(pose);auto();return}
   sync(IngridTake.at(elapsed));
 }else if(blinkStart!==null){
   const u=Math.max(0,t-blinkStart);
   if(u>=420){blinkStart=null;Ingrid.paint(face,pose);auto();return}
   const closed=Math.min(1,u/123,(420-u)/180);
   Ingrid.paint(face,{...pose,lids:pose.lids+(1-pose.lids)*closed});
 }else return;
 raf=requestAnimationFrame(tick);
}
$('blink').onclick=blink;
$('auto').onchange=()=>{stop();sync(pose);auto()};
$('demo').onclick=()=>{
 if(demoStart!==null){stop();sync(pose);auto();return}
 stop();clearTimeout(timer);$('follow').checked=false;demoStart=performance.now();
 $('demo').innerHTML='<i>'+icon('stop')+'</i>Stoppa';raf=requestAnimationFrame(tick);
};
$('zero').onclick=()=>change({tilt:0});
$('center').onclick=()=>{ $('follow').checked=false;change({x:0,y:0}) };
$('reset').onclick=()=>{
 stop();active='Neutral';pose={...Ingrid.base};$('auto').checked=!reduced;$('follow').checked=false;sync(pose);auto();
};
for(const k of ['lids','open','tilt'])$(k).oninput=e=>change({[k]:Number(e.target.value)/(k==='tilt'?1:100)});
function gaze(e,el){
 const b=el.getBoundingClientRect(),pad=el===$('pad');
 const point=face.getScreenCTM();
 const cx=pad?b.x+b.width/2:point.e+262*point.a,cy=pad?b.y+b.height/2:point.f+237*point.d;
 const w=pad?b.width/2-12:b.width*.42, h=pad?b.height/2-12:b.height*.44;
 const x=Math.min(1,Math.max(-1,(e.clientX-cx)/w)),y=Math.min(1,Math.max(-1,(e.clientY-cy)/h));
 if(pad)$('follow').checked=false;
 if(demoStart!==null){stop();auto()}
 active=null;pose={...pose,x,y};
 sync(pose);
}
for (const el of [$('portrait'),$('pad')]){
 el.onpointerdown=e=>{if(e.button!==0)return;el.setPointerCapture(e.pointerId);gaze(e,el)};
 el.onpointermove=e=>{if(el.hasPointerCapture(e.pointerId))gaze(e,el)};
}
document.addEventListener('pointermove',e=>{
 if($('follow').checked&&e.target===$('portrait')&&e.pointerType!=='touch'&&!e.buttons&&demoStart===null)gaze(e,$('portrait'));
});
$('follow').onchange=()=>{stop();sync(pose);auto()};
$('expand').onclick=()=>{
 const full=$('canvas').classList.toggle('full');
 document.body.classList.toggle('expanded',full);
 $('expand').innerHTML='<i>'+icon(full?'collapse':'expand')+'</i>';
 $('expand').title=full?'Återgå till reglagen':'Förstora vyn';
 $('expand').setAttribute('aria-label',$('expand').title);
 document.querySelectorAll('header,.expressions,aside,footer').forEach(el=>el.inert=full);
};
document.addEventListener('keydown',e=>{
 if(e.ctrlKey||e.altKey||e.metaKey)return;
 const key=e.key.toLowerCase();
 if(key==='escape'&&$('canvas').classList.contains('full'))$('expand').click();
 if(key==='b'&&!e.repeat)blink();
 if(key==='r')$('reset').click();
 if(e.target.type==='range'||!key.startsWith('arrow'))return;
 const [x,y]=({arrowleft:[-1,0],arrowright:[1,0],arrowup:[0,-1],arrowdown:[0,1]})[key];
 e.preventDefault();$('follow').checked=false;change({x:pose.x+.1*x,y:pose.y+.1*y});
});
function download(text,type,filename){
 const url=URL.createObjectURL(new Blob([text],{type})),a=document.createElement('a');
 a.href=url;a.download=filename;document.body.appendChild(a);a.click();a.remove();
 setTimeout(()=>URL.revokeObjectURL(url),20000);
}
function selected(){return demoStart===null?pose:IngridTake.at((performance.now()-demoStart)/1000)}
$('export').onclick=()=>download(Ingrid.svg(selected()),'image/svg+xml','Ingrid.svg');
$('save').onclick=()=>download(JSON.stringify(selected(),null,2),'application/json','Ingrid-pose.json');
sync(pose);auto();
