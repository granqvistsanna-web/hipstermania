const $=q=>document.querySelector(q), all=q=>[...document.querySelectorAll(q)]
const names={E:'Emma',I:'Ingrid'},canvases=all('.stage canvas')
let models={E:model('E',2),I:model('I',1)},role='E',side=1,mode='pair'
let frame=48,playing=false,ready=false,drag=null,animation
const active=()=>models[role].arms[side]
const pressed=(el,on)=>el.setAttribute('aria-pressed',String(on))
const params=[['round','Rundning',0,100],['stretch','Tillåten töjning',0,60],
 ['compress','Kompression',0,100],['taper','Avsmalning',0,45]]
$('#params').innerHTML=params.map(([key,title,lo,hi])=>
 '<label>'+title+'<output for="'+key+'"></output><input type="range" id="'+key+'" min="'+lo+'" max="'+hi+'"></label>').join('')
function refresh(){
 all('[data-mode]').forEach(b=>pressed(b,b.dataset.mode===mode))
 all('[data-role]').forEach(b=>pressed(b,b.dataset.role===role))
 all('[data-side]').forEach(b=>pressed(b,+b.dataset.side===side))
 all('[data-id]').forEach(b=>pressed(b,+b.dataset.id===models[role].id))
 for(const [key] of params){
  $('#'+key).value=active()[key]
  $('output[for='+key+']').value=active()[key]+' %'
 }
 $('#direction').value=active().direction
 $('#anchor span').textContent=active().pin?'Släpp hand':'Lås hand'
 pressed($('#anchor'),!!active().pin)
 $('output[for=dip]').value=$('#dip').value+' px'
 for(const [i,el] of all('.stage button').entries()){
  const who=i?'I':'E'
  el.textContent=mode==='pair'?names[who]:i?'Rubberhose':'Original'
  el.disabled=mode==='compare'
  pressed(el,mode==='pair'&&role===who)
 }
 render()
}
function guides(ctx,pose,z,selected){
 ctx.save()
 function mark(point,r,fill){
  ctx.beginPath();ctx.arc(...point,r/z,0,Math.PI*2);ctx.fillStyle=fill;ctx.fill()
  ctx.lineWidth=1.6/z;ctx.strokeStyle='#fffcde';ctx.stroke()
 }
 function chain(pts,joint,color){
  ctx.beginPath();ctx.moveTo(...pts[0])
  for(const p of pts.slice(1))ctx.lineTo(...p)
  ctx.strokeStyle='#fffcde';ctx.lineWidth=1.7/z;ctx.stroke()
  mark(pts[0],4,color);mark(joint,4,color);mark(pts.at(-1),7,color)
 }
 if(pose.legs){
  ctx.save();ctx.translate(-pose.origin[0],-pose.origin[1])
  for(const h of pose.legs)chain(h.points,h.joint,'#28463d')
  ctx.restore()
 }
 pose.arms.forEach((a,k)=>{
  const ctrl=models[pose.p.role].arms[k]
  chain(a.hose?.points||[a.s,a.elbow,a.wr],a.elbow,selected&&k===side?'#b53925':'#28463d')
  if(ctrl.pin)mark(subXY(ctrl.pin,pose.origin),3,'#ea6424')
 })
 ctx.restore()
}
function paint(ctx,w,h,pose,full,overlay,selected,span=405){
 const top=full?205:196,bottom=full?548:289
 const z=Math.min(w/span,h/(top+bottom)),ox=w/2,oy=(h-(top+bottom)*z)/2+(top+(full?512-soleY(pose.p.role):0))*z
 ctx.save();ctx.translate(ox,oy);ctx.scale(z,z);ctx.translate(...pose.origin)
 drawFigure(ctx,pose,full)
 if(overlay)guides(ctx,pose,z,selected)
 ctx.restore()
 return {ox,oy,z,pose}
}
function scene(i){
 const who=mode==='pair'?(i?'I':'E'):role
 return rigPose(models[who],frame,mode==='pair'||i===1,+$('#dip').value)
}
function render(){
 if(!ready)return
 let span=405
 for(const m of Object.values(models)){
  if(mode==='compare'&&role!==m.role)continue
  if(m.id===4)span=Math.max(span,520)
  for(const a of m.arms)if(a.pin)span=Math.max(span,2*(Math.abs(a.pin[0])+70))
 }
 for(const [i,el] of canvases.entries()){
  const {width:w,height:h}=el.getBoundingClientRect(),scale=Math.min(devicePixelRatio||1,2)
  const W=Math.round(w*scale),H=Math.round(h*scale)
  if(el.width!==W||el.height!==H){el.width=W;el.height=H}
  const ctx=el.getContext('2d')
  ctx.setTransform(W/w,0,0,H/h,0,0);ctx.clearRect(0,0,w,h)
  const pose=scene(i),selected=pose.p.role===role
  el.mapping=paint(ctx,w,h,pose,$('#whole').checked,$('#show').checked,selected,drag?.span||span)
  el.mapping.span=drag?.span||span
  if(selected&&pose.arms[side].hose){
   const a=pose.arms[side],warn=a.miss>.01
   $('#reach').classList.toggle('warn',warn)
   $('#reach').value=warn?'Saknar '+Math.ceil(a.miss)+' px':Math.round(a.hose.arc)+' / 187 px'
  }
 }
 $('#frame').value=frame;$('#count').value=String(frame).padStart(2,'0')+' / 95'
}
function thumbs(){
 if(!ready)return
 all('#poses canvas').forEach((el,i)=>{
  const ctx=el.getContext('2d')
  ctx.clearRect(0,0,el.width,el.height)
  paint(ctx,el.width,el.height,rigPose(model(role,i),48,true),false,false,false,470)
 })
}
function select(who,k=side){
 const changed=role!==who
 role=who;side=k
 if(changed)thumbs()
 refresh()
}
function pause(){
 playing=false;cancelAnimationFrame(animation)
 $('#play').setAttribute('aria-label','Spela')
 $('#play').innerHTML='<svg viewBox="0 0 24 24"><path d="M6 3L21 12L6 21Z"/></svg>'
}
function play(){
 if(playing)return pause()
 playing=true
 $('#play').innerHTML='<svg viewBox="0 0 24 24"><path d="M5 4H10V20H5ZM14 4H19V20H14Z"/></svg>'
 $('#play').setAttribute('aria-label','Pausa')
 let last=performance.now(),fraction=0
 function tick(now){
  fraction+=Math.max(0,now-last)*.024*Number($('#speed').value);last=now
  if(fraction>=1){frame=(frame+Math.floor(fraction))%96;fraction%=1;render()}
  animation=requestAnimationFrame(tick)
 }
 animation=requestAnimationFrame(tick)
}
function seek(f){pause();frame=(f+96)%96;render()}
$('#play').onclick=play;$('#prev').onclick=()=>seek(frame-1);$('#next').onclick=()=>seek(frame+1)
$('#frame').oninput=e=>seek(+e.target.value)
document.onkeydown=e=>{
 if(e.target.matches('button,input,select'))return
 if(e.code==='Space'){e.preventDefault();play()}
 if(['ArrowRight','ArrowLeft'].includes(e.key))seek(frame+(e.key==='ArrowRight'?1:-1))
}
all('[data-mode]').forEach(b=>b.onclick=()=>{mode=b.dataset.mode;refresh()})
all('[data-role]').forEach(b=>b.onclick=()=>select(b.dataset.role))
all('[data-side]').forEach(b=>b.onclick=()=>select(role,+b.dataset.side))
all('.stage button').forEach((b,i)=>b.onclick=()=>select(i?'I':'E'))
$('#poses').innerHTML=presets.map(([label],i)=>'<button data-id="'+i+'"><canvas width="225" height="210"></canvas>'+label+'</button>').join('')
all('[data-id]').forEach(b=>b.onclick=()=>{
 pause();frame=48
 models[role].id=+b.dataset.id
 side=models[role].id===6?0:1
 refresh()
})
for(const [key] of params)$('#'+key).oninput=e=>{active()[key]=+e.target.value;refresh()}
$('#direction').onchange=e=>{active().direction=+e.target.value;refresh()}
$('#show').onchange=render;$('#whole').onchange=render
$('#dip').oninput=()=>{$('#whole').checked=true;refresh()}
$('#reset').onclick=()=>{
 pause();frame=48;models[role]=model(role,models[role].id);$('#dip').value=0;refresh()
}
$('#anchor').onclick=()=>{
 const pose=rigPose(models[role],frame,true,+$('#dip').value)
 active().pin=active().pin?null:addXY(pose.arms[side].wr,pose.origin)
 refresh()
}
function local(el,e){
 const r=el.getBoundingClientRect(),{z,ox,oy}=el.mapping
 return [(e.clientX-r.left-ox)/z,(e.clientY-r.top-oy)/z]
}
function hit(el,e){
 const {pose,z}=el.mapping,point=local(el,e)
 return pose.arms.map((a,k)=>{
  const wr=addXY(a.wr,pose.origin)
  const offset=['phone','can'].includes(a.hand)?[-20*a.d,-8]:localPoint([0,-19],a.angle)
  const distance=Math.min(...[wr,addXY(wr,offset)].map(p=>Math.hypot(...subXY(point,p))))
  return {wr,k,distance}
 }).sort((a,b)=>a.distance-b.distance).find(v=>v.distance<Math.max(31,16/z))
}
for(const el of canvases){
 el.onpointerdown=e=>{
  if(!ready||drag||e.button!==0)return
  const picked=hit(el,e),{pose,span}=el.mapping
  if(!picked){select(pose.p.role);return}
  pause();select(pose.p.role,picked.k)
  drag={el,id:e.pointerId,offset:subXY(picked.wr,local(el,e)),span}
  el.setPointerCapture(e.pointerId)
 }
 el.onpointermove=e=>{
  if(!ready)return
  if(!drag){el.style.cursor=hit(el,e)?'grab':'default';return}
  if(drag.id!==e.pointerId||drag.el!==el)return
  const [x,y]=addXY(local(el,e),drag.offset)
  active().pin=[clamp(x,-340,340),clamp(y,-130,$('#whole').checked?325:230)]
  el.style.cursor='grabbing';refresh()
 }
 el.onlostpointercapture=()=>{if(drag?.el===el){drag=null;el.style.cursor='grab';render()}}
}
$('#png').onclick=()=>{
 pause()
 const out=surface(2240,1350),ctx=out.getContext('2d')
 ctx.fillStyle='#c9d8ca';ctx.fillRect(0,0,out.width,out.height)
 for(const [i,el] of canvases.entries()){
  ctx.save();ctx.translate(i*1120,0)
  paint(ctx,1120,1350,scene(i),$('#whole').checked,false,false,el.mapping.span)
  ctx.restore()
 }
 const a=document.createElement('a')
 a.href=out.toDataURL();a.download='Rubberhose-'+frame+'.png';a.click()
}
pause()
new ResizeObserver(render).observe($('.stage'))
materials().then(()=>{ready=true;$('#message').value='';thumbs();refresh()})
 .catch(err=>{$('#message').value='Kunde inte läsa in figurerna.';console.error(err)})
