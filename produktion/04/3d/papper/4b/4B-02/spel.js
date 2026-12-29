// The event. Local frames 0–158, short edit 475–633.
window.act02=function(i,plan){
 const f=475+i,joints=[]
 const t={f,l:i,d:159,begin:475,kind:'pair',cam:[1.32,138,150],n:1,
          v:movie.voices.find(v=>v.f<=f&&f<v.end),revised:true,noQueue:plan}
 paperStage.direct(out,t,{clock:f,rigid:true,label:'Slotts',finish:true,rim:false,contour:false,depth:true,joints},r=>{
  const {layer,body,back,hold,can,hand,sleeve,track,blink,K,line,expression}=r
  const k=(...keys)=>K(i,keys)
  // Carry the 4B-01 exit pose into the tighter camera. Eyes lead on “på”.
  const a={...expression(t,'E'),role:'E',bag:false,
   x:k(0,210,12,209,34,212.4,52,211,74,212,87,211.5,99,214.3,119,212,141,214,158,213),
   y:k(0,194,12,195,30,193.5,44,195,54,193.4,73,194.5,87,193.6,100,195.2,116,194.2,132,195,141,193.8,158,194.5),
   roll:k(0,-.4,12,-.7,33,1.3,49,.55,73,1,86,.5,100,2.1,120,1,143,1.5,158,1.15),
   angle:k(0,1.4,11,2.4,21,1.1,33,-1.7,47,-.5,64,-1.3,78,-.7,88,-2.1,99,-3.5,116,-1.5,129,-1,142,-2.7,158,-2),
   nod:k(0,.25,9,1,20,-1.2,31,.7,36,1.55,45,.4,57,-.9,68,.2,76,1,88,-1.4,97,1.8,110,.25,124,-.3,132,1.1,140,-1.1,150,.7,158,.4),
   headX:k(0,-1,10,-1.3,32,1.9,49,1.2,75,1.7,88,1.6,100,3.2,122,1.9,143,2.7,158,2.25),
   look:k(0,-.72,14,-.69,18,.91,47,.88,76,.91,97,.96,119,.89,158,.92),
   down:k(0,.27,14,.32,18,-.16,42,-.19,74,-.13,97,-.21,122,-.16,158,-.19),
   yaw:k(0,-.091,4,-.17,16,-.14,31,.72,38,.78,51,.7,75,.76,87,.72,100,.95,117,.81,131,.78,145,.9,158,.84),
   smile:k(0,0,12,-.7,28,0,42,-1,55,0,88,-.55,111,-1,139,-.5),
   brow:k(0,.8,13,.4,26,-1.4,46,-.2,58,1.1,78,.4,87,-.2,98,-2.8,114,-1,130,-.6,140,1,158,.25),
   blink:blink(i,33,99),drag:k(0,-1.3,7,.35,14,0,26,1.3,36,-.45,47,0,72,.25,87,-.3,97,.63,106,-.35,120,0,142,.35,155,-.12)}
  // Ingrid listens without taking the beat. Both blinks follow the reference.
  const b={...expression(t,'I'),role:'I',bag:false,
   x:k(0,445,38,446,71,445.9,114,446.6,158,445.8),
   y:k(0,174.6,23,175.1,54,174,88,175,125,174,158,174.7),
   roll:k(0,-.8,48,-.4,109,-.3,158,-.55),
   angle:k(0,.3,40,.1,69,-.3,107,.5,140,.4,158,.2),
   nod:k(0,-.3,35,.25,60,.5,103,-.2,129,0,158,.26),
   headX:k(0,-1.5,68,-1.1,115,-1,158,-1.3),
   look:k(0,-.93,57,-.89,101,-.95,158,-.9),
   down:k(0,.24,39,.2,94,.22,158,.25),
   yaw:k(0,-.79,73,-.76,115,-.8,158,-.78),
   smile:k(0,-.75,35,-.3,100,-.6,158,-.35),
   brow:k(0,.7,58,.28,94,.25,107,1.1,144,.6),
   blink:blink(i,54,148),drag:k(0,0,45,-.18,68,.24,96,0,118,-.27,141,.13,158,0)}
  // Retain original speech energy. Group short consonants to avoid one-frame
  // flips in the close crop. Mouth closes before p, b and m.
  if(i<5){a.form='e';a.amt=[.57,.61,.57,.53,.58][i]}
  if((i>=5&&i<=12)||(i>=24&&i<=41)||(i>=68&&i<=77)||(i>=102&&i<=110)||(i>=147&&i<=156))a.form='e'
  if((i>=20&&i<=22)||(i>=88&&i<=89)||(i>=124&&i<=126)||(i>=138&&i<=140))a.form='o'
  if([18,19,86,87,90,93,115,116,122,123,156,157].includes(i))a.amt=0
  if(i>=42&&i<55)a.amt=0
  // Shape the quiet pickups and the release of the final b into the cut.
  if(i>=20&&i<=22)a.amt=[.25,.44,.55][i-20]
  if(i>=60&&i<=63){a.form='e';a.amt=[.26,.42,.68,.59][i-60]}
  if(i>=102&&i<=109)a.amt=Math.max(a.amt,[.35,.46,.51,.41,.36,.33,.31,.26][i-102])
  if(i===158){a.form='a';a.amt=.39}
  // Keep the drinks low. Carry the rising wrist from the wide underneath
  // the lower frame edge. Unfold fingers once and keep the palm readable.
  const mine=[...track(i,[[0,175,263,-5],[15,174,266,-4],[32,177,260,-5],[52,177,265,-4],[79,176,263,-4],[99,179,267,-3],[124,177,265,-4],[145,178,262,-5],[158,178,263,-4]]),1]
  const hers=[...track(i,[[0,418,268,1],[59,419,269,1.5],[109,419,268,1],[158,418,269,1]]),1,42]
  const [offset,height,angle,spread]=track(i,[
   [-1,86,174,-18,.32],[5,87,149,-22,.34],[27,85,110,-28,.36],[38,85,101,-31,.38],
   [51,83,115,-27,.37],[73,84,89,-30,.4],[83,81,98,-27,.4],[88,82,87,-33,.51],
   [97,84,52,-43,.97],[102,83,55,-39,.96],[117,81,68,-33,.92],[132,80,74,-31,.91],
   [141,83,57,-36,.95],[151,82,61,-34,.94],[158,82,62,-33,.94]])
  if(plan){acting[i]={E:a,I:b,mine,hers,palm:[offset,height,angle,spread]};return}
  layer('I');back(b,-1);body(b)
  layer('E')
  const wx=a.x+offset,wy=a.y+height
  body(a);a.underhand=.78;sleeve(a,1,[wx,wy],-1,false)
  hand(wx,wy,1,angle,spread,'open')
  // Continue the shoulder handle towards the same tote below the bottom edge.
  const roll=a.roll*Math.PI/180
  const sx=a.x-42*Math.cos(roll)-10*Math.sin(roll),sy=a.y-42*Math.sin(roll)+10*Math.cos(roll)
  const tx=a.x-76,ty=a.y+208.35
  const band='M'+(sx-12)+' '+(sy+8)+' C'+(sx+1)+' '+(sy-4)+' '+(sx+14)+' '+(sy-1)+' '+(sx+9)+' '+(sy+22)+
   ' C'+(sx+7)+' '+(sy+48)+' '+(tx+6)+' '+(ty-32)+' '+tx+' '+ty
  layer('bag');line(band,'#8e6549',11,'butt');line(band,'bone',10,'butt')
  layer('I');hold(b,1,hers,-1,'back')
  layer('E');hold(a,-1,mine,1,'back')
  layer('prop');can(...mine.slice(0,3),true,1);can(...hers.slice(0,3),true,-1)
  layer('E');hold(a,-1,mine,1,'front')
  layer('I');hold(b,1,hers,-1,'front')
 })
 return joints
}
