// Vems? • t.f follows the short edit. Every acting key is local to this shot.
window.act01=function(i,plan){
 const f=380+i, joints=[]
 const t={f,l:i,d:95,begin:380,kind:'pair',cam:[1,320,180],n:0,
          v:movie.voices.find(v=>v.f<=f&&f<v.end),revised:true,noQueue:plan}
 paperStage.direct(out,t,{clock:f,rigid:true,label:'Slotts',finish:true,rim:false,contour:false,depth:true,joints},r=>{
  const {layer,body,back,hold,can,hand,sleeve,track,blink,K,line,expression}=r
  const k=(...keys)=>K(i,keys)
  // 4A / 496. Release the smile first. The eyes come back before the head.
  const a={...expression(t,'E'),role:'E',bag:false,
   x:k(0,225.945,15,212,24,210,47,213,74,212,94,210),
   y:k(0,193.59,11,195,25,193,44,194,61,195,79,193,94,194),
   roll:k(0,1.345,13,-.6,32,.4,45,1.6,71,1,94,-.4),
   angle:k(0,.751,12,2.4,22,-.9,34,-1.2,45,-3.3,55,-2,75,-2.2,94,1.4),
   nod:k(0,.05,12,1.9,22,-.3,34,0,45,1.6,51,0,78,-.6,87,.9,94,.25),
   headX:k(0,2.04,13,-1,26,.1,44,3.2,69,2.8,94,-1),
   look:k(0,.925,4,.9,7,-.11,15,-.11,18,.96,48,.94,77,.92,81,-.65,94,-.72),
   down:k(0,.067,4,.08,7,.9,15,.9,18,-.17,42,-.19,76,-.15,81,.32,94,.27),
   yaw:k(0,.755,14,.48,31,.54,44,.96,53,.9,81,.89,97,-.19),
   smile:k(0,5.668,7,0,51,-.5,77,-.7,83,0),
   brow:k(0,-1,16,1.4,31,1,44,-2,57,-1,75,-1.2,88,.8),
   blink:blink(i,5,74),drag:k(0,.76,9,-.85,18,.45,29,0,42,.95,49,-.35,57,0,80,0,92,-1.3)}
  // Hold through the end of Emma's question. Chin up just on the vowel.
  const b={...expression(t,'I'),role:'I',bag:false,
   x:k(0,443.461,14,446,55,446,65,444,84,445),
   y:k(0,175.31,13,174.8,37,175.2,55,174.7,62,174,79,175,94,174.6),
   roll:k(0,-.319,16,-.6,55,-.6,64,-1.1,82,-.8),
   angle:k(0,-.2,18,-.5,55,-.5,62,1.7,72,.5,94,.3),
   nod:k(0,.036,17,.4,55,.4,61,-3,66,-2.4,77,-.25,94,-.3),
   headX:k(0,-1.956,17,-1,55,-1,64,-2.6,79,-1.5),
   look:k(0,-.881,33,-.91,55,-.9,58,-.99,76,-.93),
   down:k(0,.253,16,.22,56,.22,62,.32,79,.24),
   yaw:k(0,-.6912,18,-.72,56,-.72,63,-.88,77,-.79),
   smile:k(0,3.232,9,2,23,0,53,-.5,60,0,75,-.75),
   brow:k(0,-1.885,22,-1.2,54,-1,60,2.6,75,1,94,.7),
   blink:blink(i,27),drag:k(0,.064,14,0,55,0,61,1.5,67,-.86,73,.36,80,0)}
  // Hold small round vowels over their brief consonant transitions.
  if(i>=6&&i<=8)a.form='o'
  if(i>=17&&i<=19)a.form='o'
  if(i>=62&&i<=65)b.amt=0
  if(i>=66&&i<=69){b.form='e';b.amt=Math.min(b.amt,.38)}
  if(i>=92){a.form='e';a.amt=Math.max(a.amt,[.29,.52,.57][i-92])}
  // Rim positions and grip depths. Neither can changes hands.
  const mine=[...track(i,[[0,223.126,233.02,1.119],[6,201,253,-3],[15,179,265,-5],[25,174,251,-7],[36,177,258,-4],[50,176,267,-3],[78,177,268,-4],[94,175,263,-5]]),1]
  const hers=[...track(i,[[0,401.917,245.923,2.488],[7,412,257,4],[17,418,268,1],[54,419,269,1],[63,417,266,2],[77,418,268,1],[94,418,268,1]]),1,42]
  const [offset,height,angle,spread]=track(i,[[0,93,201,-8,.14],[9,90,201,-8,.14],[15,80,157,-18,.25],[23,84,80,-36,.84],[26,85,75,-38,.88],[33,84,88,-34,.75],[41,81,124,-29,.54],[52,91,201,-9,.14],[81,91,201,-9,.14],[94,86,174,-18,.32],[102,92,117,-28,.54]])
  if(plan){acting[i]={E:a,I:b,mine,hers};return}
  layer('I');back(b,-1);body(b)
  layer('E')
  const wx=a.x+offset,wy=a.y+height
  body(a);a.underhand=.78;sleeve(a,1,[wx,wy],-1,false)
  hand(wx,wy,1,angle,spread,'flat')
  // Continue the shoulder handle towards the same tote below the bottom edge.
  const roll=a.roll*Math.PI/180
  const sx=a.x-42*Math.cos(roll)-10*Math.sin(roll),sy=a.y-42*Math.sin(roll)+10*Math.cos(roll)
  const tx=a.x-127.65,ty=a.y+208.35
  const band='M'+(sx-12)+' '+(sy+8)+' C'+(sx+1)+' '+(sy-4)+' '+(sx+14)+' '+(sy-1)+' '+(sx+12)+' '+(sy+22)+
   ' C'+(sx+10)+' '+(sy+48)+' '+(tx+6)+' '+(ty-32)+' '+tx+' '+ty
  layer('bag');line(band,'#8e6549',11,'butt');line(band,'bone',10,'butt')
  layer('I');hold(b,1,hers,-1,'back')
  layer('E');hold(a,-1,mine,1,'back')
  layer('prop');can(...mine.slice(0,3),true,1);can(...hers.slice(0,3),true,-1)
  layer('E');hold(a,-1,mine,1,'front')
  layer('I');hold(b,1,hers,-1,'front')
 })
 return joints
}
