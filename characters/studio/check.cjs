const assert=require('node:assert/strict')
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs/promises')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({viewport:{width:1366,height:840}})
  p.setDefaultTimeout(5000)
  const errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
  await p.goto(pathToFileURL(__dirname+'/Karaktarsstudio.html').href)
  await p.waitForFunction(()=>document.querySelector('#message').textContent==='')
  assert.equal(await p.locator('.pane:visible').count(),2)
  const result=await p.evaluate(()=>{
   let min=100,count=0
   for(const role of ['E','I'])for(let id=0;id<8;id++){
    const st=fresh(role,id)
    for(let i=0;i<=96;i++)for(const a of sample(st,i,true).arms){
     const dist=(x,y)=>Math.hypot(x[0]-y[0],x[1]-y[1])
     if(!(dist(a.wr,a.elbow)<=91.001&&dist(a.s,a.elbow)<=96.001))throw Error(role+' '+id+' '+i)
     min=Math.min(min,dist(a.wr,a.elbow));count++
    }
    for(const f of [0,19,27,48,70,91,96])for(const improved of [false,true]){
     const ctx=surface(360,440).getContext('2d')
     paint(ctx,360,440,sample(st,f,improved),true)
     if(!ctx.getImageData(180,282,1,1).data[3])throw Error('Tom ruta '+f)
    }
   }
   return {count,min}
  })
  console.log(result);assert(result.min>29)
  const click=selector=>p.locator(selector).click()
  const read=()=>p.evaluate(()=>snapshot())
  const figure=async()=>p.locator('#after canvas').evaluate(el=>el.toDataURL())
  const original=await figure()
  await click('#prev');await click('#next');assert.equal(await figure(),original)
  await click('#play');await p.waitForTimeout(360);await click('#play')
  assert.notEqual(await p.inputValue('#time'),'48')
  await click('[data-role=E]');await click('[data-id="2"]')
  const move=async(key,x,y)=>{
   const [u,v]=await p.locator('#after canvas').evaluate((el,key)=>{
    const {pose,ox,oy,z}=el.mapping,rect=el.getBoundingClientRect()
    const [x,y]=pose.arms[1][key];return [rect.x+ox+x*z,rect.y+oy+y*z]
   },key)
   await p.mouse.move(u,v);await p.mouse.down();await p.mouse.move(u+x,v+y,{steps:5});await p.mouse.up()
  }
  const start=await read()
  await move('wr',-32,40)
  const posed=await read();assert.notEqual(posed,start)
  await click('#undo');assert.equal(await read(),start)
  await click('#redo');assert.equal(await read(),posed)
  await click('#rig');await move('elbow',-12,-6);await move('s',3,-7)
  const a=JSON.parse(await read()).state.arms[1]
  assert(a.ex&&a.sy)
  await p.selectOption('#hand','phone')
  await click('[data-tab=face]');await p.locator('#v-angle').press('ArrowRight')
  await click('[data-tab=body]');await p.locator('#v-roll').press('ArrowRight')
  const save=async id=>{
   const [dl]=await Promise.all([p.waitForEvent('download'),click(id)])
   return fs.readFile(await dl.path())
  }
  const json=await save('#save'),saved=await read()
  const png=await save('#png');assert.equal(png.readUInt32BE(16),2240)
  await click('#reset');assert.notEqual(saved,await read())
  await p.setInputFiles('#file',{name:'pose.json',mimeType:'application/json',buffer:json})
  await p.waitForFunction(()=>document.querySelector('#message').textContent==='Posen är öppnad')
  assert.equal(await read(),saved)
  for(const mode of ['after','before','both']){
   await click('[data-view='+mode+']')
   assert.equal(await p.locator('.pane:visible').count(),mode==='both'?2:1)
  }
  await click('[data-view=pair]')
  assert(await p.isChecked('#full'))
  const pair=await p.evaluate(()=>panes.map(({mapping:{pose,z,oy}})=>({
   role:pose.p.role,after:pose.after,floor:oy+(soleY(pose.p.role)-hipShift(pose.p)[1])*z
  })))
  assert.deepEqual(pair.map(a=>a.role),['E','I'])
  assert(pair.every(a=>a.after)&&Math.abs(pair[0].floor-pair[1].floor)<1)
  await click('[data-role=I]')
  await click('[data-id="7"]')
  assert.deepEqual(await p.evaluate(()=>panes.map(el=>el.mapping.pose.p.id)),[2,7])
  const duo=await save('#png')
  assert.equal(duo.readUInt32BE(16),2240)
  assert.equal(duo.readUInt32BE(20),1920)
  await click('[data-view=both]')
  assert(await p.isChecked('#full'))
  await click('#full')
  await click('[data-tab=arms]')
  for(const width of [1440,1100,900,768,390,360,320]){
   await p.setViewportSize({width,height:800})
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Bredd '+width)
  }
  assert.deepEqual(errors,[]);console.log('OK: båda riggar, uppspelning, dragning, ångra, export, import och skärmbredder.')
 }finally{await b.close()}
})().catch(err=>{console.error(err.message.slice(0,320),err.stack.split('\n').slice(-2));process.exitCode=1})
