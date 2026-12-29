// One closed outline per palm. Two folds and three rounded lobes, plus a separate thumb.
// The two alternatives use the same anchors and are available in the study.
window.handRig=(()=>{
 function studio({S,R,path,line},style=2){
  const skin=d=>path(d,'skin')
  const crease=d=>{if(style)line(d,'#983c37c4',1.18)}
  const sat=x=>Math.max(0,Math.min(1,x))
  function heel(axis=0){
   S(0,0,axis)
   skin('M-8 -7Q0 -9 6 -6Q12 0 6 6Q0 9 -8 7Z');R()
  }
  function grip(p,dir,rotation,frame,back){
   heel(rotation)
   const spread=sat(p.spread||0),press=sat(p.pressure??p.squeeze??0)
   if(back){
    skin('M-4 -5Q2 -12 16 -17C23 -18 25 -11 19 -8L9 3 -3 6Z')
    return
   }
   S(0,0,p.role==='E'?-3:2,1+.12*spread-.035*press,1+.08*spread)
   skin(style===2?'M-4 -6Q4 -13 14 -13H29Q37 -13 33 -5Q39 -1 34 4Q36 11 28 12Q8 15 -4 7Z':
     'M-4 -6Q3 -12 13 -12L27 -12Q36 -12 34 -3Q37 11 26 12Q8 14 -4 7Z')
   crease(style===2?'M33 -5L19 -5M34 4L20 4':'M34 -3Q27 -4 19 -3')
   R()
  }
  function free(span,pose='open',view='back',axis=0,trail=0){
   const s=sat(span-trail)
   heel(axis)
   if(style===2&&pose==='index'){
    skin('M-4 -7Q3 -13 14 -13L40 -14C47 -14 48 -6 41 -6L25 -5Q33 -1 27 4Q29 12 19 13Q7 14 -4 7Z')
    crease('M25 -5Q22 -5 16 -4M27 4Q22 3 17 4');return
   }
   if(style===2&&pose==='two'){
    skin('M-4 -7Q3 -12 16 -13L38 -18C45 -20 48 -12 41 -10L24 -5L43 -5C50 -5 49 4 43 4H26Q31 13 19 13Q6 13 -4 7Z')
    crease('M24 -5L18 -4M26 4H17');return
   }
   if(pose==='index'){
    skin('M-4 -7Q3 -12 13 -12L40 -13C47 -13 47 -5 40 -5L24 -4Q31 12 17 12Q4 12 -4 7Z')
    crease('M24 -4L16 -4');return
   }
   if(style===2&&pose==='flat'){
    S(0,0,0,.89+.12*s,.90)
    skin('M-5 -7Q1 -10 14 -12L31 -13C38 -13 39 -8 36 -5C45 -5 44 3 37 4Q39 11 30 12Q12 14 -5 7Z')
    crease('M36 -5L19 -4M37 4L20 4');R();return
   }
   if(style===2&&pose==='wave'){
    // A flick of the thumb leads the dismissal, followed by the fingertips.
    S(0,0,0,.79+.21*s,.86+.18*s)
    S(5,-5,-25-38*s)
    skin('M-3 -1Q2 -6 15 -5C21 -4 21 3 15 4L4 7Z');R()
    const v=6*s
    skin('M-4 -7Q5 -11 17 -12L31 '+(-12-v)+'C38 '+(-13-v)+' 41 '+(-5-v)+' 34 '+(-4-v)+'L24 -4L39 -5C46 -5 46 4 39 4L23 4L33 '+(4+v)+'C39 '+(5+v)+' 36 '+(13+v)+' 30 '+(12+v)+'Q8 12 -4 7Z')
    crease('M24 -4L19 -4M23 4H17');R();return
   }
   S(0,0,0,.87+.13*s,(pose==='flat'||pose==='whisper')?.96:1)
   {
    S(5,-4,(pose==='flat'||pose==='whisper')?-39:-27-29*s)
    skin('M-4 4Q-4 -3 5 -5L15 -6C22 -6 22 2 16 3L6 8Z');R()
   }
   skin(style===2?'M-4 -7Q9 -12 18 -12L31 -13Q39 -13 36 -5Q43 -2 38 3Q40 11 30 12Q10 15 -4 7Z':
    'M-4 -7Q13 -12 29 -12C42 -12 43 7 32 10Q13 16 -4 7Z')
   crease(style===2?'M36 -5L23 -4M38 3L22 4':'M37 -6L23 -5')
   R()
  }
  function fist(open,hit,high=false,axis=0){
   heel(axis)
   S(0,0,0,1+.39*open,1-.045*hit)
   if(style===2){
    // Knuckle at (34,3) is the contact checked by the door track.
    skin('M-5 -7Q4 -14 19 -14L26 -14Q34 -14 31 -6Q34 -5 34 3Q33 5 30 5Q31 14 20 14Q6 14 -5 7Z')
    crease('M31 -6Q26 -7 21 -5M30 5H18')
   }else skin('M-5 -7Q3 -14 19 -14Q32 -15 32 -4L32 5Q30 15 16 13Q5 13 -5 7Z')
   if(high)skin('M3 -9L15 -26Q23 -34 22 -23L18 -10Z')
   else{
    skin('M2 -9Q8 -20 20 -11L24 -6Q25 1 17 -2L8 -5Z')
    if(style!==2)crease('M10 -5L18 -2Q24 0 24 -6')
   }
   R()
  }
  function digit(j,x,y,k=0,{wide=1,edge=1}={}){
   const width=(j===3?3.5:3.98)*wide
   line('M-1 0Q'+x*.56+' '+k*.55+' '+x+' '+y,'skin',width*2)
   if((j===0||style===2&&j===2)&&edge>.45&&x>6)crease('M'+x*.52+' '+(width+y*.4)+'L'+x+' '+(width+y))
  }
  function thumb(close,push){
   S(0,0,-8*close,1+.04*push,1)
   skin('M-3 6Q3 -9 17 -11L28 -13C37 -15 39 -5 31 -4L23 -2Q9 9 -3 6Z')
   crease('M13 2Q18 -1 25 -2');R()
  }
  function balm(load){
   S(-19,3,-2,1-.04*load,1)
   if(style===2){
    skin('M-8 -3Q-6 -11 5 -10H19Q27 -10 24 -4Q30 0 25 4Q26 12 17 11H2Q-8 9 -8 -3Z')
    crease('M24 -4H14M25 4L13 3');R();return
   }
   skin('M-8 -3Q-6 -11 5 -10H18Q29 -10 26 2Q26 12 16 11H2Q-8 9 -8 -3Z')
   crease('M26 -2H15');R()
  }
  function bag(curl){
   S(0,-5,0,1,.28+.72*curl)
   if(style===2){
    skin('M-3 -2Q-4 -9 7 -10L17 -10Q26 -10 26 1L25 8Q24 15 17 13Q11 19 6 14Q-2 15 -3 8Z')
    crease('M6 14L5 5M17 13L16 4');R();return
   }
   skin('M-3 -2Q-4 -9 7 -10L17 -10Q26 -10 26 1L25 7Q24 15 13 15Q-2 16 -3 8Z')
   crease('M11 15V6');R()
  }
  return {digit,free,heel,grip,fist,thumb,balm,bag,simple:true}
 }
 return {studio}
})()
