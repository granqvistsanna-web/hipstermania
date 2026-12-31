const fs=require('node:fs')
const faces=require('../originaltempo/ansikten/rigg.cjs')
const light=require('../arbetskopia/ljus/ljus.cjs')
const direction=require('../regi/regi.cjs')
function edit(source,from,to){
 if(!source.includes(from))throw Error('Saknas i riggen '+from)
 return source.replace(from,()=>to)
}
const read=file=>fs.readFileSync(__dirname+'/'+file,'utf8')
function studio(html,root){
 let s=direction.studio(faces(html,root))
 const set=(a,b)=>{s=edit(s,a,b)}
 set(' function body(p){',read('spel.js')+'\n function body(p){')
 set('options.polish?.perform(p)\n  S(p.x,p.y,p.roll)','options.polish?.perform(p)\n  finspel(p,window.regi)\n  S(p.x,p.y,p.roll)')
 function block(start,end,file){
  const i=s.indexOf(start),j=s.indexOf(end,i+1)
  if(i<0||j<0)throw Error('Saknar lager '+start)
  s=s.slice(0,i)+read(file)+s.slice(j)
 }
 block("  path('M-65 220L-70 123","  box(-86,-151",'mobil.js')
 block("  for(let i=0;i<3;i++){\n   S(92,4+26*i","  R()\n })\n}",'tryck.js')
 if(process.env.TIDIGARE_GREPP!=='1'){
  set(read('../arbetskopia/ko.js'),read('kogester.js'))
  set("  const lip='M-89 0Q-10 '+dip+' 89 0'",read('grepp.js'))
  set('    sleeve(a,d,wr,-d)\n    const reachIn',`    if(f>=67&&f<334){
      const g=grips[d<0?0:1]
      const arm={...a,insert:true}
      const draw=grasp(g,wr,arm)
      sleeve(arm,d,wr,-d)
      if(f>=70+g.late&&f<327+g.late*.5)g.draw=draw
      else draw()
      continue
     }
     sleeve(a,d,wr,-d)
     const reachIn`)
  block("  if(f>70&&f<329){","  reader(f,r,t.establishing", 'fingrar.js')
 }
 // Hakan rör sig i takt med den redan inspelade käken.
 set("+' 235 '+(-82+8*v)", "+' '+(235+5*p.jaw)+' '+(-82+8*v)")
 set("+' 690Q'+(mx+73)", "+' '+(690+6*p.jaw)+'Q'+(mx+73)")
 // Separera riggens tid från replikens. Behåll klippens heltalsgränser.
 set('k=a+(f-start)*(b-a)/(cuts[idx+1][0]-start)',`const next=cuts[idx+1][0]
  const at=Math.max(start,Math.min(next-.001,window.inbetween??f))
  k=a+(at-start)*(b-a)/(next-start)`)
 set('k=x+(y-x)*(f-t)/(u-t)','k=x+(y-x)*(Math.max(t,Math.min(u,at))-t)/(u-t)')
 // Låt örhängena pendla kring hålet i örat. Rotera slingorna runt knuten.
 set('c.translate(knot,227)','c.translate(knot,227);c.rotate((p.tuft||0)*.014)')
 set('c.ellipse(xx,yy,11,22,-.1,-1.7,3.8)',`const theta=(p.ring||0)*s*(xx===3?1:.78)-.1
     c.ellipse(xx-19*Math.sin(theta),yy+19*(Math.cos(theta)-1),11,22,theta,-1.7,3.8)`)
 set('const lock=fringe+26-65*u-24*b','const lock=fringe+26-65*u-24*b+(p.tuft||0)*1.7')
 // Reducera rycket där den släppta handen tidigare bytte teckning i bild.
 set('320-63*release,232+94*release,6*release,1-release,60',`320-66*release,232+117*release-12*Math.sin(release*Math.PI),-12*release,1-release,60`)
 set('const right=[x+148*(1-reach),y+93*(1-reach),a,l(79,87),25+17*release]',`const right=[x+148*(1-reach),y+93*(1-reach)-19*Math.sin(Math.PI*reach),a,l(79,87),25+17*release]`)
 set('[93,320,232,0],[103,375,243,-4],[114,411,258,-3]', '[93,320,232,0],[104,377,249,-6],[113,411,261,-2],[119,411,258,-3]')
 set("if(u<109){layer('E');hold(e,1,left,-1,'back')}","if(u<114){layer('E');hold(e,1,left,-1,'back')}")
 set("if(u<109){layer('E');hold(e,1,left,-1,'front')}","if(u<114){layer('E');hold(e,1,left,-1,'front')}")
 if(process.env.DUMP)fs.writeFileSync(root+'/renders/polish9/studio.txt',s.replace(/[a-zA-Z0-9+/=]{200,}/g,''))
 return s
}
function door(){
 let s=direction.door(light.door())
 // Två steg, en långsam laddning och ett avbrutet utfall. Undvik upprepade
 // teckningar under knäböjen. Fötter, höfter och händer delar tid.
 s=edit(s,'  if(wide)return runUp(r)',`  if(wide){
   const n=window.regi
   if(n>=4945&&n<=5017)u=r.track(n,[[4945,397],[4960,411],[4973,424],[4990,430],[4995,434],[5003,441],[5010,450],[5017,459]])[0]
   return runUp(r)
  }`)
 s=edit(s,'S();r.ctx().clip','p.fullHeight=true;S();r.ctx().clip')
 return edit(s,'body(p);R()','body(p);R();p.afterCoat?.()')
}
module.exports={studio,door,filter:light.filter}
