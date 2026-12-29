// Alternate drawings for Toalettkön. The outside edge carries the pose.
// Keep a single palm silhouette through the whole turn, including release.
window.handRig=(()=>{
 function studio({S,R,path,line}){
  const fold='#a84439cc'
  const skin=d=>path(d,'skin')
  const cut=d=>line(d,fold,1.08)
  const sat=u=>Math.min(1,Math.max(0,u))
  function heel(axis=0){
   S(0,0,axis)
   skin('M-7 -7.5L1 -8Q9 -8 9 0Q9 8 1 8L-7 7.5Z')
   R()
  }
  // The thumb is on the far side of the cylinder. The front shape has
  // two short incisions. Their ends follow the outside curve at all times.
  function grip(p,dir,rotation,frame,back){
   const open=sat(p.spread||0),e=p.role==='E'
   const n=frame-(dir<0?2:0)
   const pulse=(a,b,c,d)=>ease(a,b,n)-ease(c,d,n)
   const nervous=e?pulse(1476,1487,1494,1503)+pulse(4496,4505,4514,4527)+pulse(4690,4698,4713,4729):0
   const force=sat((p.squeeze??p.pressure??.15)+.6*nervous)
   heel(rotation)
   if(back){
    S(0,0,-12*open)
    skin('M-3 -5Q0 -13 8 -16L18 -20C24 -22 27 -16 22 -13L12 -7 8 5 -2 6Z')
    R();return
   }
   const tilt=(e?-3:2.5)-3*nervous
   S(0,0,tilt,1-.045*force,1-.05*open)
   const a=32+7*open,b=35+6*open,c=28+6*open-(p.littleFinger||0)
   const y=-13.6-5*open-1.6*nervous,z=13+4*open
   skin('M-4 -6Q2 -9 8 -12Q14 -15 '+(a-4)+' '+y+
    'C'+(a+2)+' '+y+' '+(a+4)+' '+(-9-4*open)+' '+a+' '+(-5-4*open)+
    'L'+(a-10*open)+' -5L'+(b-3)+' -5C'+(b+2)+' -4 '+(b+2)+' 2 '+(b-2)+' 4'+
    'L'+(b-2-10*open)+' 4L'+(b-2)+' '+(4+4*open)+
    'Q'+(c+4)+' '+z+' '+(c-3)+' '+z+
    'Q10 14 3 10L-4 7Z')
   cut('M'+(a-10*open)+' -5q-5 -.8 -10 .1M'+(b-2-10*open)+' 4q-5 -.7 -9 0')
   R()
  }
  // Isolated tips on the bag, four-count, phone and supporting palm.
  // Leave the contact in its authored local coordinates, without nail planes.
  function digit(j,x,y,k=0,{wide=1,edge=1}={}){
   const w=[3.9,4.1,3.98,3.52][j]*wide
   line('M-1 0Q'+(x*.56)+' '+(k*.55)+' '+x+' '+y,'skin',w*2)
   if(edge>.45&&j<3&&x>6)line('M'+(x*.58)+' '+(w-.35+k*.22+y*.38)+'L'+x+' '+(w-.35+y),fold,.92)
  }
  function free(span,pose='open',view='back',axis=0,trail=0){
   const s=sat(span-trail),point=pose==='index',flat=pose==='flat'
   heel(axis)
   if(point){
    skin('M-4 -7Q3 -13 15 -13L43 -14C49 -14 49 -6 43 -6L25 -5Q30 -1 27 4Q26 13 16 13Q7 13 -4 7Z')
    cut('M26 -5L18 -5M26 5L20 5')
    return
   }
   S(0,0,0,1,flat?.83:1)
   const a=25+13*s,b=28+13*s,c=24+10*s
   const y=-12-5*s,z=12+4*s
   skin('M-4 -7Q5 -10 11 -12L'+(a-5)+' '+y+
    'Q'+(a+3)+' '+(y-.7)+' '+a+' '+(y+7)+'L'+(a-8*s)+' -5'+
    'L'+(b-4)+' -5C'+(b+3)+' -5 '+(b+3)+' 3 '+(b-2)+' 4L'+(b-5-7*s)+' 4'+
    'L'+c+' '+(z-8)+'Q'+(c+5)+' '+(z-.5)+' '+(c-3)+' '+z+'Q12 15 -4 7Z')
   cut('M'+(a-8*s)+' -5l-6 .1M'+(b-5-7*s)+' 4l-6 .2')
   if(!flat){
    S(5,-6,-50-24*s)
    skin('M-5 1Q-2 -5 5 -5L15 -4Q21 0 16 4L6 5 1 8Z')
    if(view==='palm')cut('M4 5Q0 6 0 10')
    R()
   }
   R()
  }
  function fist(open,hit,high=false,axis=0){
   heel(axis)
   const a=30+13*open,b=34+15*open,c=28+12*open
   skin('M-4 -7Q2 -13 15 -14L'+(a-6)+' -14Q'+(a+3)+' -14 '+a+' -5'+
    'C'+(b+1)+' -4 '+(b+1)+' 2 '+(b-1)+' 4Q'+(c+5)+' 13 '+(c-3)+' 14Q9 15 -4 7Z')
   cut('M'+(b-1)+' 4l-9 .1M'+a+' -5l-6 .1')
   if(high){
    skin('M4 -9L10 -20 17 -29C20 -33 25 -31 24 -26L19 -15 20 -10Z')
   }else{
    S(3,-7,4*hit-59*open)
    skin('M-3 4Q-2 -8 7 -10Q11 -11 15 -7L20 -2Q22 4 16 4L9 1 5 3Z')
    cut('M5 3L9 1 16 4Q20 5 21 1')
   }
   R()
  }
  function thumb(close,push){
   S(0,0,0,1+.03*push,1)
   const y=-9-5*close
   skin('M5 3Q10 -7 16 '+(y+1)+'L30 '+(y-4)+'C37 '+(y-6)+' 39 '+(y+2)+' 32 '+(y+5)+'L21 '+(y+8)+'Q14 2 5 3Z')
   cut('M15 0Q19 '+(y+8)+' 26 '+(y+6.6))
   R()
  }
  function balm(load){
   S(-19,3,-2,1-.04*load,1)
   skin('M-8 -3Q-3 -10 5 -10H20Q27 -10 25 -3Q29 0 26 4Q27 11 19 11L3 12Q-6 10 -8 -3Z')
   cut('M25 -3H16M26 4H18')
   R()
  }
  function bag(curl){
   S(0,-5,0,1,.28+.72*curl)
   skin('M-2 -3Q11 -7 24 -2L24 9Q23 15 17 14Q13 19 7 15Q0 16 -1 10Z')
   cut('M7 15V9M17 14V8')
   R()
  }
  return {digit,free,heel,grip,fist,thumb,balm,bag,simple:true}
 }
 return {studio}
})()
