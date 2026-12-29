const $=q=>document.querySelector(q),all=q=>[...document.querySelectorAll(q)]
const icons={
 folder:'M2 19V5h8l2 3h10v11Z M3 11h18',save:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
 reset:'M4 10a8 8 0 1 1 1 7M4 4v6h6',undo:'M9 5l-6 6 6 6M3 11h11q7 0 7 8',redo:'M15 5l6 6-6 6m6-6H10q-7 0-7 8',
 split:'M3 4h18v16H3ZM12 4v16',image:'M3 4h18v16H3ZM4 17l6-6 5 5 3-3 3 3M16 8h1v1h-1Z',
 play:'M7 4L20 12 7 20Z',pause:'M6 4h3v16H6ZM15 4h3v16h-3Z',prev:'M5 5v14M19 5L8 12l11 7Z',next:'M19 5v14M5 5l11 7-11 7Z',
 joints:'M6 14l4-7m4-1 5 10M6 17a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0M14 5a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0M22 18a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0'
}
function svg(key){return '<svg aria-hidden="true" viewBox="0 0 24 24" fill="'+(['play','pause'].includes(key)?'currentColor':'none')+'" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8"><path d="'+icons[key]+'"/></svg>'}
all('[data-icon]').forEach(el=>el.insertAdjacentHTML('afterbegin',svg(el.dataset.icon)))
const fields={
 arms:[['x','Hand i sidled',-320,320],['y','Hand i höjdled',-320,320],['angle','Handled',-180,180,'°'],['ex','Armbåge i sidled',-175,175],['ey','Armbåge i höjdled',-175,175],['sy','Axellyft',-16,16],['sx','Axel i sidled',-15,15]],
 face:[['yaw','Vrid huvudet',-150,150],['angle','Luta huvudet',-30,30,'°'],['look','Blick i sidled',-180,180],['down','Blick i höjdled',-80,80],['blink','Blunda',0,100,'%'],['brow','Ögonbryn',-20,20,'°'],['mouth','Öppna munnen',0,10],['smile','Leende',-10,10]],
 body:[['roll','Luta överkroppen',-14,14,'°'],['nod','Huvudhöjd',-9,9]]
}
const neutral=entries=>Object.fromEntries(entries.map(([id])=>[id,0]))
function fresh(role,id=1){return {role,id,body:neutral([...fields.face,...fields.body]),arms:[0,1].map(()=>({...neutral(fields.arms),hand:''}))}}
const characters={E:fresh('E'),I:fresh('I')},past=[],future=[]
let startPlay=true,state=characters.I,frame=48,side=1,tab='arms',view='both',bones=false,playing=false,drag=null,ready=false,timeout,editStart
const stage=$('#stage'),panes=all('.pane canvas'),time=$('#time')
const full=$('#full')
const nameOf=r=>r==='E'?'Emma':'Ingrid'
function say(txt){clearTimeout(timeout);$('#message').textContent=txt;timeout=setTimeout(()=>$('#message').textContent='',2900)}
function pressed(el,value){el.setAttribute('aria-pressed',String(value))}
function snapshot(){return JSON.stringify({state,frame,side})}
function record(prev){
 if(!prev||prev===snapshot())return
 past.push(prev);if(past.length>80)past.shift();future.length=0;buttons()
}
function restore(data){
 pause();startPlay=false;const obj=JSON.parse(data)
 state=characters[obj.state.role]=obj.state;frame=obj.frame;side=obj.side
 refresh()
}
function buttons(){
 const pair=view==='pair'
 $('.heading h2').textContent=pair?'Justera '+nameOf(state.role):'Justera pose'
 for(const [k,canvas] of panes.entries()){
  const role=k?'I':'E',title=pair?nameOf(role):k?'Efter':'Före'
  canvas.previousElementSibling.textContent=title
  canvas.parentNode.classList.toggle('active',pair&&role===state.role)
  canvas.setAttribute('aria-label',pair?title+' – förbättrad rigg':nameOf(state.role)+' – '+title)
 }
 $('#undo').disabled=!past.length;$('#redo').disabled=!future.length
 all('[data-view]').forEach(el=>pressed(el,el.dataset.view===view))
 all('[data-role]').forEach(el=>pressed(el,el.dataset.role===state.role))
 all('[data-tab]').forEach(el=>pressed(el,el.dataset.tab===tab))
 all('[data-id]').forEach(el=>pressed(el,+el.dataset.id===state.id))
 pressed($('#rig'),bones)
 $('#current').textContent=presets[state.id][0]+(JSON.stringify(state)!==JSON.stringify(fresh(state.role,state.id))?' · justerad':'')
}
function historyStep(from,to){if(!from.length)return;to.push(snapshot());restore(from.pop())}
function range(el){el.style.setProperty('--at',100*(el.value-el.min)/(el.max-el.min)+'%')}
function target(){return tab==='arms'?state.arms[side]:state.body}
function updateSliders(){
 for(const [key,,, ,suffix=''] of fields[tab]){
  const el=$('#v-'+key)
  el.value=target()[key];range(el);el.parentNode.querySelector('output').textContent=el.value+suffix
 }
}
function controls(){
 let content=''
 if(tab==='arms'){
  content='<div class="segments" role="group" aria-label="Arm i bilden"><button data-side="0">Vänster i bild</button><button data-side="1">Höger i bild</button></div>'+
   '<label class="row">Handpose<select id="hand"><option value="">Från posen</option>'+Object.entries(handsList).map(([v,s])=>'<option value="'+v+'">'+s+'</option>').join('')+'</select></label>'+
   '<p>Dra händerna i bilden. Med Visa rigg kan du också dra axlar och armbågar i Efter.</p>'
 }else if(tab==='face')content='<p>Finjustera uttrycket i båda vyerna. Leendet syns bäst med stängd mun.</p>'
 else content='<p>Ändra kroppens lutning och huvudets läge. Händerna behåller sina mål så långt armarna når.</p>'
 for(const [k,text,min,max] of fields[tab]){
  content+='<label class="control"><span class="row">'+text+'<output for="v-'+k+'"></output></span><input type="range" id="v-'+k+'" aria-label="'+text+'" min="'+min+'" max="'+max+'"></label>'
 }
 if(tab==='body'&&state.role==='E')content+='<label class="framing"><input id="jacket" type="checkbox">Grön jacka med pin i Efter</label>'
 $('#panel').innerHTML=content
 if($('#jacket')){
  $('#jacket').checked=!!state.body.jacket
  $('#jacket').onchange=ev=>{
   const prev=snapshot()
   if(ev.target.checked)state.body.jacket=true
   else delete state.body.jacket
   record(prev);thumbnails();render()
  }
 }
 if(tab==='arms'){
  $('#hand option').textContent=handsList[presets[state.id][side+1][5]]+' (grundpose)'
  $('#hand').value=target().hand
  $('#hand').onchange=ev=>{pause();const old=snapshot();target().hand=ev.target.value;record(old);render()}
  all('[data-side]').forEach(el=>{pressed(el,+el.dataset.side===side);el.onclick=()=>{side=+el.dataset.side;controls();render()}})
 }
 for(const [k] of fields[tab]){
  const el=$('#v-'+k)
  el.oninput=()=>{pause();editStart??=snapshot();target()[k]=+el.value;updateSliders();render()}
  el.onchange=()=>{record(editStart);editStart=null}
 }
 updateSliders();buttons()
}
function canvasSize(canvas){
 const {width:w,height:h}=canvas.getBoundingClientRect(),ratio=Math.min(2,window.devicePixelRatio||1)
 if(!w||!h)return null
 const W=Math.round(w*ratio),H=Math.round(h*ratio)
 if(canvas.width!==W||canvas.height!==H){canvas.width=W;canvas.height=H}
 const g=canvas.getContext('2d')
 g.setTransform(W/w,0,0,H/h,0,0);g.clearRect(0,0,w,h)
 return {g,w,h}
}
function guides(g,pose,z){
 g.save();g.lineWidth=1.8/z;g.lineJoin='round'
 pose.arms.forEach(({wr,s,elbow},k)=>{
  g.beginPath();g.moveTo(...s);g.lineTo(...elbow);g.lineTo(...wr);g.strokeStyle='#fff9dccc';g.stroke()
  for(const point of [s,elbow,wr]){
   g.beginPath();g.arc(...point,(point===wr?7:5)/z,0,2*Math.PI)
   g.fillStyle=k===side?'#a53730':'#283e38';g.fill();g.strokeStyle='#fffde9';g.stroke()
  }
 })
 g.restore()
}
// Same lens for both versions. Expanded bounds are calculated once for edited clips.
let lensKey, lens
// Preflight the full clip so a gesture never moves the camera mid-shot.
const extents={}
function fullBounds(role){
 const model=characters[role],key=JSON.stringify(model),last=extents[role]
 if(last&&(drag||last.key===key))return last
 let left=160,right=160
 for(let f=0;f<=96;f+=2)for(const after of [false,true]){
  const {p,arms}=sample(model,f,after),[shift]=hipShift(p)
  for(const a of arms){
   const reach=['soft','fist'].includes(a.hand)?54:72
   left=Math.max(left,reach-a.wr[0]-shift,31-a.elbow[0]-shift)
   right=Math.max(right,reach+a.wr[0]+shift,31+a.elbow[0]+shift)
  }
 }
 return extents[role]={key,left,right,width:left+right}
}
function bounds(pose,mini){
 const id=pose.p.id, e=pose.p.role==='E'
 const width=id===4?416:id===2?396:mini?325:365
 const center=id===4?49:id===2?27:0
 const base={left:center-width/2,right:center+width/2,top:e?145:185,bottom:e?323:id===0||id===2?292:248}
 if(mini)return base
 if(drag&&lens)return lens
 const model=characters[pose.p.role],key=JSON.stringify(model)
 if(key===lensKey)return lens
 lensKey=key;lens=base
 if(key===JSON.stringify(fresh(model.role,model.id)))return lens
 for(let f=0;f<=96;f+=3)for(const after of [false,true]){
  const {arms}=sample(model,f,after)
  for(const a of arms){
   const pad=['can','phone'].includes(a.hand)?67:59
   lens.left=Math.min(lens.left,a.wr[0]-pad,a.elbow[0]-25)
   lens.right=Math.max(lens.right,a.wr[0]+pad,a.elbow[0]+25)
   lens.top=Math.max(lens.top,pad-a.wr[1])
   lens.bottom=Math.max(lens.bottom,a.wr[1]+pad)
  }
 }
 return lens
}
function paint(g,w,h,pose,mini=false,overlay=false){
 const whole=full.checked&&!mini
 let z,ox,oy
 if(whole){
  // Both roles share the same scale and floor, with the torso turning at the waist.
  const {role}=pose.p,[dx,dy]=hipShift(pose.p)
  const pair=view==='pair',margin=pair?Math.min(26,h*.07):0
  const {left,right,width}=fullBounds(role)
  const span=pair?Math.max(width,fullBounds(role==='E'?'I':'E').width):width
  z=Math.min((h-margin)/728,w/span)
  const distance=pair?Math.min(w/2,186*z):w/2
  ox=clamp(pair&&role==='E'?w-distance:distance,left*z,w-right*z)+dx*z
  oy=margin+(h-margin-728*z)/2+(698-soleY(role)+dy)*z
 }else{
  const {left,right,top,bottom}=bounds(pose,mini),height=top+bottom
  z=Math.min(h/height,w/(right-left));ox=w/2-(right+left)*z/2;oy=(h-height*z)*.42+top*z
 }
 g.save();g.translate(ox,oy);g.scale(z,z)
 g.beginPath();g.rect(-ox/z,-oy/z,w/z,h/z);g.clip()
 drawFigure(g,pose,whole)
 if(overlay)guides(g,pose,z)
 g.restore()
 return {ox,oy,z,pose}
}
function scenePose(k){
 if(view==='pair')return sample(k?characters.I:characters.E,frame,true)
 return sample(state,frame,!!k)
}
function render(){
 if(!ready)return
 for(const [k,canvas] of panes.entries()){
  const size=canvasSize(canvas);if(!size)continue
  canvas.mapping=paint(size.g,size.w,size.h,scenePose(k),false,bones)
 }
 time.value=frame;range(time);$('#counter').value=frame+' / 96'
}
function thumbnails(){
 all('#poses canvas').forEach((el,id)=>{
  const size=canvasSize(el);if(!size)return
  const model=fresh(state.role,id)
  model.body.jacket=state.body.jacket
  const p=sample(model,48,true)
  paint(size.g,size.w,size.h,p,true)
 })
}
function avatars(){
 for(const el of all('#actors canvas')){
  const role=el.parentNode.dataset.role,p=sample(fresh(role,0),48,true).p
  const g=el.getContext('2d');g.save()
  g.translate(43,role==='E'?73:82);g.scale(role==='E'?.51:.47,role==='E'?.51:.47)
  c=g;bodyDraw(p,true);g.restore()
 }
}
function refresh(){controls();thumbnails();render()}
function choose(role,id,reset=false){
 pause();const old=snapshot()
 if(id!==undefined){
  const model=fresh(role,id)
  if(!reset&&characters[role].body.jacket)model.body.jacket=true
  state=characters[role]=model;frame=48;startPlay=true;side=id===6?0:1;record(old)
 }else state=characters[role]
 refresh()
}
function changeView(v){
 view=v;$('#before').hidden=view==='after';$('#after').hidden=view==='before'
 if(view==='pair')full.checked=true
 stage.classList.toggle('pair',view==='pair')
 stage.classList.toggle('full-body',full.checked)
 stage.classList.toggle('single',view==='before'||view==='after');buttons();render()
}
full.onchange=()=>{stage.classList.toggle('full-body',full.checked);render()}
all('[data-role]').forEach(el=>el.onclick=()=>choose(el.dataset.role))
all('[data-tab]').forEach(el=>el.onclick=()=>{tab=el.dataset.tab;controls()})
all('[data-view]').forEach(el=>el.onclick=()=>changeView(el.dataset.view))
$('#poses').innerHTML=presets.map(([label],i)=>'<button data-id="'+i+'"><canvas></canvas>'+label+'</button>').join('')
all('[data-id]').forEach(el=>el.onclick=()=>choose(state.role,+el.dataset.id))
$('#rig').onclick=()=>{bones=!bones;buttons();render()}
$('#reset').onclick=()=>choose(state.role,state.id,true)
$('#undo').onclick=()=>historyStep(past,future)
$('#redo').onclick=()=>historyStep(future,past)
let last,elapsed,raf
function pause(){playing=false;cancelAnimationFrame(raf);$('#play').innerHTML=svg('play');$('#play').setAttribute('aria-label','Spela')}
function play(){
 if(playing)return pause()
 playing=true;last=performance.now();elapsed=0
 if(startPlay||frame===96)frame=0
 startPlay=false
 $('#play').innerHTML=svg('pause');$('#play').setAttribute('aria-label','Pausa')
 function tick(t){
  if(!playing)return
  elapsed+=Math.max(0,t-last)*.024*Number($('#speed').value);last=t
  if(elapsed>=1){frame=(frame+Math.floor(elapsed))%96;elapsed%=1;render()}
  raf=requestAnimationFrame(tick)
 }
 render();raf=requestAnimationFrame(tick)
}
function seek(f){startPlay=false;pause();frame=clamp(f,0,96);render()}
$('#play').onclick=play;$('#prev').onclick=()=>seek(frame-1);$('#next').onclick=()=>seek(frame+1)
time.oninput=()=>seek(+time.value)
document.addEventListener('keydown',e=>{
 if(e.target.matches('input,select')||!ready)return
 if(e.code==='Space'&&!e.target.matches('button')){e.preventDefault();play()}
 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();seek(frame+(e.key==='ArrowRight'?1:-1))}
 if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='z'){e.preventDefault();(e.shiftKey?$('#redo'):$('#undo')).click()}
})
function coords(canvas,ev){
 const r=canvas.getBoundingClientRect(),{z,ox,oy}=canvas.mapping
 return [(ev.clientX-r.left-ox)/z,(ev.clientY-r.top-oy)/z]
}
function pick(canvas,ev){
 const [x,y]=coords(canvas,ev),{pose,z}=canvas.mapping
 const hits=[]
 pose.arms.forEach(({wr,angle,d,hand,elbow,s},k)=>{
  const prop=['can','phone'].includes(hand)
  const point=prop?[wr[0]-22*d,wr[1]]:[wr[0]+Math.sin(angle*rad)*20,wr[1]-Math.cos(angle*rad)*20]
  for(const [key,pos,r] of [['hand',wr,21],['hand',point,prop?38:29],['elbow',elbow,17],['shoulder',s,17]]){
   if(key!=='hand'&&(!bones||!pose.after))continue
   const dist=Math.hypot(x-pos[0],y-pos[1])
   if(dist<Math.max(r,13/z))hits.push({key,k,dist})
  }
 })
 return hits.sort((a,b)=>a.dist-b.dist)[0]
}
for(const canvas of panes){
 canvas.onpointerdown=ev=>{
  if(!canvas.mapping||drag||ev.button!==0)return
  if(view==='pair'&&state.role!==canvas.mapping.pose.p.role)choose(canvas.mapping.pose.p.role)
  const hit=pick(canvas,ev);if(!hit)return
  pause();side=hit.k;tab='arms';controls()
  const [x,y]=coords(canvas,ev)
  drag={...hit,el:canvas,pointer:ev.pointerId,x,y,old:snapshot(),start:{...target()}}
  canvas.setPointerCapture(ev.pointerId);canvas.style.cursor='grabbing';render()
 }
 canvas.onpointermove=ev=>{
  if(!canvas.mapping)return
  if(!drag){canvas.style.cursor=pick(canvas,ev)?'grab':'default';return}
  if(drag.el!==canvas||drag.pointer!==ev.pointerId)return
  const [x,y]=coords(canvas,ev),[a,b]=drag.key==='hand'?['x','y']:drag.key==='elbow'?['ex','ey']:['sx','sy']
  for(const [k,v] of [[a,x-drag.x],[b,(y-drag.y)*(b==='sy'?-1:1)]]){
   const [,,min,max]=fields.arms.find(([key])=>key===k)
   target()[k]=clamp(Math.round(drag.start[k]+v),min,max)
  }
  updateSliders();render()
 }
 canvas.onlostpointercapture=()=>{if(drag?.el===canvas){record(drag.old);drag=null;canvas.style.cursor='grab';render()}}
}
function download(blob,ext){
 const a=document.createElement('a'),url=URL.createObjectURL(blob)
 const subject=view==='pair'&&ext==='png'?'Emma-och-Ingrid':nameOf(state.role)+'-'+presets[state.id][0]
 a.download=subject+'-'+frame+'.'+ext
 a.href=url;a.click();setTimeout(()=>URL.revokeObjectURL(url),20000)
}
$('#save').onclick=()=>{pause();download(new Blob([JSON.stringify({version:1,...JSON.parse(snapshot())},null,2)],{type:'application/json'}),'json')}
$('#load').onclick=()=>$('#file').click()
function readPose(text){
 const {version,state:s,side:k,frame:f}=JSON.parse(text)
 if(version!==1||!['E','I'].includes(s.role)||!Number.isInteger(s.id)||!presets[s.id]||![0,1].includes(k)||!Number.isInteger(f)||f<0||f>96)throw Error()
 const result=fresh(s.role,s.id)
 function copy(keys,src,dst){
  for(const [key,,min,max] of keys){
   const n=src[key];if(!Number.isInteger(n)||n<min||n>max)throw Error()
   dst[key]=n
  }
 }
 copy([...fields.face,...fields.body],s.body,result.body)
 if(s.role==='E'&&s.body.jacket===true)result.body.jacket=true
 result.arms.forEach((arm,j)=>{
  copy(fields.arms,s.arms[j],arm)
  const h=s.arms[j].hand
  if(h!==''&&!(typeof h==='string'&&Object.hasOwn(handsList,h)))throw Error()
  arm.hand=h
 })
 return JSON.stringify({state:result,side:k,frame:f})
}
$('#file').onchange=async ev=>{
 const file=ev.target.files[0];if(!file)return
 ev.target.value=''
 try{
  if(file.size>50000)throw Error()
  const data=readPose(await file.text()),prev=snapshot();restore(data);record(prev);say('Posen är öppnad')
 }catch{say('Välj en JSON-fil som sparats i karaktärsstudion.')}
}
$('#png').onclick=()=>{
 pause()
 const pair=view==='pair',list=view==='both'||pair?[0,1]:[view==='after'?1:0]
 const height=full.checked?1920:1240
 const out=surface(1120*list.length,height),g=out.getContext('2d')
 list.forEach((k,i)=>{
  g.save();g.translate(i*1120,0);g.fillStyle='#c5d5c5';g.fillRect(0,0,1120,height)
  if(!pair){
   g.fillStyle='#293d32';g.font='600 35px Helvetica,Arial';g.fillText(k?'Efter':'Före',40,60)
   g.translate(0,60)
  }
  paint(g,1120,height-(pair?0:60),scenePose(k));g.restore()
 })
 if(view==='both'){g.fillStyle='#fffefa';g.fillRect(1119,0,2,height)}
 out.toBlob(blob=>download(blob,'png'))
}
document.querySelector('main').inert=true
materials().then(()=>{
 ready=true;avatars()
 if(location.hash==='#ingrid'){
  characters.I=fresh('I',0);state=characters.I;tab='face'
 }
 if(location.hash==='#mobil'||location.hash==='#jacka'){
  const coat=location.hash==='#jacka'
  characters.E=fresh('E',coat?0:5);characters.I=fresh('I',5);state=characters.E
  state.body.jacket=true
  if(coat)tab='body'
 }
 if(location.hash==='#helfigur'){
  characters.E=fresh('E',0);characters.I=fresh('I',0);state=characters.E
  changeView('pair')
 }
 refresh();$('#message').textContent='';document.querySelector('main').inert=false
 new ResizeObserver(()=>{render();thumbnails()}).observe(stage)
}).catch(err=>{$('#message').textContent='Figurerna kunde inte läsas in. Öppna filen igen.';console.error(err)})
