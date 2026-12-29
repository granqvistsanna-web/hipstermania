const fs=require('node:fs')
function replace(source){
 const edit=(a,b)=>{
  if(!source.includes(a))throw Error('Saknas i riggen '+a.slice(0,55))
  source=source.replace(a,()=>b)
 }
 const block=(a,b,t)=>{
  const i=source.indexOf(a),j=source.indexOf(b,i)
  if(i<0||j<0)throw Error('Saknar block '+a)
  source=source.slice(0,i)+t+'\n'+source.slice(j)
 }
 return {edit,block,result:()=>source}
}
exports.studio=function studio(source,root){
 const {edit,block,result}=replace(source)
 const read=name=>fs.readFileSync(__dirname+'/'+name,'utf8')
 const sheet=fs.readFileSync(root+'/characters/emma/sheets/01-Modell.png','base64')
 edit(';const images={',';const images={modelE:"data:image/png;base64,'+sheet+'",')
 edit(fs.readFileSync(root+'/scenes/film/enkla-hander.js','utf8'),read('hander.js'))
 edit('const ingridPNG=(()=>{',read('figurer.js')+'\n;const ingridPNG=(()=>{')
 edit('ingridPNG.prepare(actors)','ingridPNG.prepare(actors);duo.prepare(actors)')
 edit('const unit=.232','const unit=.237')
 block(' function emmaHead(p){',' function noseTip(b){',`
 function emmaHead(p){
  const dir=p.yaw<0?-1:1,turn=Math.min(1,Math.abs(p.yaw))
  if(p.yaw>-.23&&p.yaw<.16){
   S(p.yaw*21,0)
   duo.front(c,p)
   lips(p,8,-11+.24*(p.jaw||0),.68,-2)
   R();return
  }
  S(dir*(turn-1)*9,0,0,dir,1)
  duo.portrait(c,p,dir)
  S(122*duo.unit,-52*duo.unit+.24*(p.jaw||0),0,dir,1)
  lips(p,0,0,.68,-4*dir)
  R();R()
 }`)
 block("  path('M-74 238L-76 74","const neck=P('M-13 22", "  duo.torso(c,e,p,mat);")
 edit("texture('knit','#841e2c',actors.emmaImg,[582,827,130,126],.78,44)","texture('knit','#841e2c',actors.originalE,[592,818,121,186],.53,7)")
 edit('actors.originalI,[777,911,68,109],1.02,114','actors.originalI,[798,988,56,198],.58,8')
 block('  // A cut edge on the inside','  // A reaching sleeve',`
  bone(s,elbow,23,22,cloth,len=>{
   S(0,0,0,d,1)
   path('M-21 25L-15 '+(len*.77)+' -21 '+len+'Z',fold)
   R()
  })`)
 block("   S(-d*1.6,1);line(edge","   if(!back||free){",`
   S(-d*1.2,1);line(edge,e?'#360d1c7d':'#15294166',2.2);R()
   path(edge,cloth)`)
 edit("    else O(11,2-rib/2,2.4,2.4,'bone')","")
 edit("    else O(0,1,17.8,3.8,fold)","    else O(0,1,17.8,2,fold)")
 block("    path('M-5 -9L10 -15Q20 -17","    R()\n   }\n  }else{\n   hold(a,-1,mine",`
    path('M-7 -8Q-4 -14 12 -14Q25 -14 24 -5Q30 -1 25 4Q25 12 11 11L-7 7Z','skin')
    line('M24 -5L12 -5M25 4L13 4','#983c37c4',1.18)`)
 // Group the phone fingers as one silhouette while leaving the thumb
 // and the two-finger gag on their original tracks.
 edit("    path('M'+root(9)+'Q9 -11 17 -13L26 -10 26 10Q18 14 12 12L'+root(-9)+'Z','skin')",`
    if(!mime){
     S(0,0,0,.96-.11*letGo,1)
     path('M'+root(9)+'Q9 -11 16 -12Q41 -16 37 -5Q43 -1 36 4Q37 12 25 13Q14 15 '+root(-9)+'Z','skin')
     line('M37 -5L23 -4M36 4L23 4','#953b37c4',1.2)
     R();R();return
    }
    path('M'+root(9)+'Q9 -11 17 -13L26 -10 26 10Q18 14 12 12L'+root(-9)+'Z','skin')`)
 edit(' return {pulse,prep,',' return {gig,pulse,prep,')
 edit('const duo=(()=>{',read('motbild.js')+'\n;'+read('vinklar.js')+'\n;const duo=(()=>{')
 edit('layer("bg");wall(f);layer("V");guard(p,point,step)',
  'options.motbild=true;layer("bg");motbild(c,window.filmFrame);layer("V");guard(p,point,step)')
 edit('    options.lighting?.layer(c,pass,output.getTransform());atelje.light(c,pass,output.getTransform(),options)',
  '    if(pass!=="bg"||!options.motbild){options.lighting?.layer(c,pass,output.getTransform());atelje.light(c,pass,output.getTransform(),options)}')
 edit('  else wall(t.f)\n  act({hands',`
  else if(vinklar.shot(window.filmFrame)){
   options.motbild=true
   c.save();c.resetTransform();c.scale(c.canvas.width/640,c.canvas.height/360)
   vinklar.draw(c,window.filmFrame,vinklar.shot(window.filmFrame));c.restore()
  }else wall(t.f)
  act({hands`)
 edit("   gesture(a,1,[a.x+74-17*together,372-126*together,-68,.65*together],'flat')",
      "   gesture(a,1,[a.x+74-17*together,372-126*together,-68,.65*together],'whisper')")
 const cast=['Kepsen','Baskern','Glasogonen','Mustaschen','Vakten'].map((name,i)=>{
  const data=fs.readFileSync(root+'/characters/biroller/sheets/0'+(i+1)+'-'+name+'.png','base64')
  return name[0]+':"data:image/png;base64,'+data+'",'
 })
 edit(';const images={',';const images={'+cast.join(''))
 edit('const duo=(()=>{',read('roller.js')+'\n;const duo=(()=>{')
 edit('duo.prepare(actors)','duo.prepare(actors);roller.prepare(actors)')
 block("  path('M-93 156L-82 20"," // Screen left, Ingrid's right arm.",`
  roller.reader(r.ctx(),f,card,tilt,blink(page,31,104),scroll,scan);R()
 }`)
 block(' function waiting(c,f,phone=false,rear=null){',' return {gig,pulse,prep,',`
 function waiting(c,f,phone=false,rear=null){roller.waiting(c,f,rear)}`)
 block(' function extra(c,f,x,y,s){',' function wash(c,f,x,loop=false){',`
 function extra(c,f,x,y,s){roller.extra(c,f,x,y,s)}`)
 block('  S(433+39*(1-inFrame)',' function search(r){',`
  const m=voice?poses[voice.n-1][f-voice.f]:quiet
  roller.beret(r.ctx(),f,inFrame,offer,blink(f,3213,3328,3376),m)
 }`)
 block(' function guard(p,point,step){',' function watch(t){',`
 function guard(p,point,step){
  options.polish?.perform(p)
  roller.guard(c,p,point,step)
 }`)
 block('    if(options.polish){\n     // Emma left the tote',' function doorAction(t){',`
    roller.back(c,i);R()
   }
  }
 }`)
 return result()
}
exports.pub=function pub(source){
 const {edit,block,result}=replace(source)
 edit('revision.print(r,sag,.45,.12)','openingRig.print(r,sag,.45,.12)')
 edit('const y=(e?182:179)','const y=(e?191:170)')
 edit('305+f*1.13-418*s:e?218:214','305+f*1.13-(e?403:433)*s:e?231:199')
 block(' function fingers(r,d,angle,spread=0){',' function grip(r,d){',`
 function fingers(r,d,angle,spread=0){
  S(0,0,angle,d,1);r.hands.free(.55+spread*.3,'flat');R()
 }`)
 block(' function pads(r,d,x){',' function arm(r,p,d,wr,draw',`
 function pads(r,d,x){
  S(x+27*d,263,0,-d,1)
  r.path('M-3 -10Q4 -15 17 -13Q26 -13 23 -5Q28 -1 24 3Q26 10 17 10Q3 12 -3 7Z','skin')
  pen('M23 -5L12 -4M24 3L12 3','#953b37ce',1.15);R()
 }`)
 block('  // Stagger the knuckles',' function walk(r,f,e){',`
  r.path('M-16 -2Q-10 -14 3 -13Q13 -14 10 -5Q15 0 10 4Q12 13 3 14Q-9 19 -16 10Z','skin')
  pen('M10 -5L0 -4M10 4L-1 4','#963b37cf',1.05);R()
 }
 function dismiss(r,axis,lift,f){
  S(0,0,axis+90-6+lift*28)
  r.hands.free(.15+.85*r.beat(f,111,120,124,136),'wave','palm')
  R()
 }`)
 return result()
}
