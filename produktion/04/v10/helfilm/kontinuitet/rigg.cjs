// Endast den stående kontinuitetskopian. Behåll källans dialog och regi.
const base=require('../rigg.cjs')
function studio(html,root){
 let s=base.studio(html,root)
 function set(a,b){
  if(!s.includes(a))throw Error('Saknas i V10: '+a)
  s=s.replace(a,()=>b)
 }
 // Porträttkameran använder samma perspektiv för fond och figurer.
 // Motbilderna mot konsertsalen har sin egen vägg utan WC-skylt.
 set('mobil.wall(c,options.clock)','mobil.wall(c,options.clock,options.motbild)')
 const start=s.indexOf('  if(t.establishing)corridor.widePlate(')
 const end=s.indexOf('  act({hands',start)
 if(start<0||end<0)throw Error('Saknar korridoren')
 s=s.slice(0,start)+`
  if(kontinuitet.las(opt.clock)){
   // Grannlåset blir grönt. Samma beslag och tidskurva som i översikten.
   corridor.widePlate(c,t.f,false,false,opt.clock)
   layer(null);R();return
  }
  options.establishing=false
  wall(t.f)
`+s.slice(end)
 set('c.drawImage(actors.bg,0,0,640,options.bagInsert?430:360)',`
  c.drawImage(actors.bg,0,0,640,360)
  // Fortsätt dörrbladet utanför fondens kant i bilden av handtaget.
  if(f>=3397&&f<3440)c.drawImage(actors.bg,1702,0,42,1080,639.9,0,14,360)`)
 // Håret närmar sig karmen i lyssningsbilden. Burkar och armar följer bålen.
 set('close?431+9*lean:after?270:269','close?445+18*lean:after?270:269')
 // Märket efter dörren följer kinden även ut på gatan och till Sejdeln.
 set('if(e)emmaHead(head);else ingridHead(head)',
     'if(e)emmaHead({...head,dust:window.filmFrame>=3936});else ingridHead(head)')
 return s
}
function door(){
 // Samma tre personer i kön. Ställ killarna närmare varandra så att
 // båda ansiktena och deras reaktioner ryms i den stående bilden.
 const src=base.door()
 const before='jeans(advice?3787+u-78:4148+u-581)'
 if(!src.includes(before))throw Error('Saknar motbild av kön')
 return src.replace(before,`jeans(advice?3787+u-78:4148+u-581,
      name=>name==='agree'||name==='hide'?[255,.91]:[493,.91])`).replace('return [130,.92]','return [185,.82]')
}
module.exports={...base,studio,door}
