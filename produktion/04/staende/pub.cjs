// Behåll källans munformer, gångcykel och skåpbil. Flytta bord, fönster
// och skådespelare i samma koordinatsystem innan lager läggs ihop.
module.exports = (source,lift=false) => {
 function change(old,now){
  if(!source.includes(old))throw Error('Kontrollera Sejdeln: '+old)
  source=source.replaceAll(old,now)
 }
 change('window.sejdeln=','window.pubFilm=')
 change('revision.print(', 'openingRig.print(')
 change('185,455','245,395')
 change('?185:455','?245:395')
 change('x=e?148:492','x=e?208:432')
 change('320-224*d','320-164*d')
 change('320-72*d','320-12*d')
 change('(e?184:448)','(e?215:425)')
 change('const z=1.56-.0024*(f-street)','const z=1.84-.0015*(f-street)')
 change('-97+(f-street)*.19','-289+(f-street)*.08')
 change("box(0,0,640,360,'#16153041')","box(0,-320,640,760,'#16153041')")
 change('ctx.fillRect(0,0,1920,1080)','ctx.fillRect(0,0,stage.width,stage.height)')
 if(lift){
  // Låt byxorna fortsätta nedanför jackan i den närmare gångbilden.
  change('  if(wide){\n   for(const d of [-1,1]){',`  if(!wide){
   r.path('M-71 189H70L75 305H12L0 225 -13 305H-73Z',e?'#302337':'#172239')
  }
  if(wide){
   for(const d of [-1,1]){`)
 }
 const start=source.indexOf(' return f=>{')
 const act=source.indexOf('  const joints=[]',start)
 const end=source.indexOf('  c=out;S(0,0,0,3)',act)
 if(start<0||act<0||end<0)throw Error('Scenkoden för 4G har ändrats')
 return source.slice(0,start)+`
 function portraitRoom(f){
  // Fönstret får fri sikt över axlarna. Fortsätt panelen bakom soffan
  // och låt bordsskivan gå ända till bildens nederkant.
  box(65,-300,510,960,grad(0,-300,0,400,'#1c1120','#70292c','#32101e'))
  for(let x=112;x<540;x+=20){
   box(x,-300,1.8,490,'#251321')
   box(x+2,-300,.8,490,'#dd885333')
  }
  for(const y of [-187,-153]){
   box(100,y,440,9,'#210f1b');box(100,y+2,440,1.3,'#9b5744')
  }
  glow(320,-120,177,89,'#ffb04157')
  S(0,window.lyft?-137:-180);room(f);R()
  S(0,window.lyft?43:0)
  box(65,38,510,226,grad(0,38,0,264,'#a04a36','#62202c','#421222'))
  box(65,39,510,3,'#db8452')
  for(let row=0;row<6;row++)for(let j=0;j<10;j++){
   const x=122+50*j+25*(row%2),y=54+row*38
   pen('M'+(x-25)+' '+(y+19)+'l25 -19 25 19','#451725',1.8)
   pen('M'+(x-24)+' '+(y+20)+'l24 -18 24 18','#e6864f52',1)
   ovalAt(x,y,4.6,4,'#48162a');ovalAt(x+1,y+1,2.7,2.3,'#a94e37')
  }
  R()
  box(65,349,510,300,grad(0,349,0,455,'#4e2023','#28121e'))
  for(let y of [360,399,451]){
   box(95,y,450,2,'#241421')
   box(95,y+2,450,.9,'#b36340')
  }
  glow(320,371,19,65,'#ef8b3333')
 }
 return (f,caption)=>{
  c=out
  const w=stage.width,h=stage.height
  const interior=f>=pub,wide=f<street
  if(f>=black){box(0,0,w,h,'#000');return}
  const cam=[1,320,180]
  const overview=interior&&f<188
  // Lämna plats för hela kassen vid höften i gångbilden.
  const width=window.lyft?(wide?194:interior?(overview?456:392):440):(wide?202:interior?410:386)
  const bottom=window.lyft?(wide?390:interior?(overview?598:545):510):(wide?359:interior?491:399)
  const zoom=w/width
  const ox=w/2-(wide?338:window.lyft&&!interior?311:320)*zoom,oy=h-bottom*zoom
  S(ox,oy,0,zoom)
  if(interior)portraitRoom(f)
  else{
   box(0,-320,640,850,'#221b2c')
   exterior(f)
   if(window.lyft&&wide){
    box(0,359,640,40,grad(0,359,0,399,'#322332','#1c1729'))
    pen('M165 366L512 350M170 370L512 354','#a3725860',1.3)
    glow(335,361,98,19,'#ffb04e1f')
   }
   if(wide)for(const e of [true,false]){
    const {x,y,s}=root(f,e)
    glow(x-4,318+f*1.13,104*s,34,'#16142a83')
    for(const d of [-1,1]){
     const {footX,footY,lift}=foot(f,e,d,x,y,s)
     S(x+footX*s,y+(footY+19*lift)*s)
     c.globalAlpha=1-.7*lift
     ovalAt(0,0,48*s,9*s,'#161529a9')
     glow(0,0,78*s,17*s,'#100d26c9');R()
    }
   }
  }
  R()
  S(ox,oy,0,zoom*640/w,zoom*360/h)
 `+source.slice(act,end)+`
  c=out;R()
  S(0,0,0,w/360)
  const vignette=c.createRadialGradient(180,281,117,180,281,398)
  vignette.addColorStop(0,'#1b092000');vignette.addColorStop(1,'#180b228c')
  box(0,0,360,640,vignette)
  c.globalAlpha=interior?.85:.58
  c.translate(360,0);c.rotate(Math.PI/2)
  c.drawImage(paper,0,0,640,360);R()
  mobil.text(out,caption,window.lyft?(interior?1460:609):(interior?771:696))
 }
})()`
}
