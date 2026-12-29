// Hand drawings for the 24 fps light cut. Wrist at (0,0), +x towards the
// fingers. Mirror the whole wrist frame, never the individual thumb.
window.handRig=(()=>{
 const sat=x=>Math.min(1,Math.max(0,x))
 const crease='#9d3e37c4',shade='#872e363c',light='#ffbd916b'
 function studio({S,R,path,line}){
  // The target is the centre of the pad. Both bones taper towards it.
  // A single curved cut under the finger also separates overlapping pads.
  function digit(j,x,y,k=0,{nail=1,wide=1,edge=1,contact=0}={}){
   const w=[3.95,4.14,3.8,3.28][j]*wide
   const q=x*.53,h=w*.81,t=Math.min(x*.36,h)
   const contour='M-4 0Q-4 '+(-w)+' 0 '+(-w)+'Q'+(q*.6)+' '+(k-w-.24)+' '+q+' '+(k-w)+
    'L'+(x+.5)+' '+(y-h)+'Q'+(x+t+.75)+' '+(y-h*.75)+' '+(x+t)+' '+(y+.36)+
    'Q'+(x+t-.3)+' '+(y+h)+' '+(x-.25)+' '+(y+h)+'L'+q+' '+(k+w-.12)+'Q-4 '+w+' -4 0Z'
   if(contact){S(.4,1.14);path(contour,'#43102942');R()}
   path(contour,'skin')
   path('M'+q+' '+(k+w-1.6)+'L'+(x+1.8)+' '+(y+h-1.3)+'Q'+x+' '+(y+h+.1)+' '+(x-1)+' '+(y+h)+'L'+q+' '+(k+w)+'Z',shade)
   if(edge)line('M1.5 '+(w-.34)+'Q'+(q*.72)+' '+(k+w-.65)+' '+q+' '+(k+w-.35)+'L'+(x-.32)+' '+(y+h-.25),crease,edge*(contact?.61:.84))
   if(nail>0){
    S(x-.45,y-.36,Math.atan2(y-k,x-q)*180/Math.PI,nail*wide,wide)
    path('M-3 -1.25Q-.8 -2.35 1.65 -1.41Q2.46 -.17 1.63 1.12L-2.2 1.36Z',light)
    R()
   }
  }
  // Wrist axis and palm axis may disagree at an exchange. Join the heel
  // with a short rounded bridge, including when the cuff faces the camera.
  function heel(angle=0){
   S(0,0,angle)
   path('M-7 -8.7L2 -9.3Q10 -7 10 0Q10 10 1 9L-7 8Z','skin')
   path('M-7 4L-1 8 -7 8Z',shade)
   R()
  }
  function free(span,pose='open',view='back',axis=0,trail=0){
   const rest=1-ease(.06,.68,span)
   const palm=view==='palm',flat=pose==='flat',count=pose==='four'
   const fixed=pose==='two'?2:pose==='index'?1:0
   const close=fixed||pose==='thumb'||pose==='fist'
   heel(axis)
   S(0,0,0,1,view==='side'?.75:1)
   path('M-3 -7Q3 -9 9 -13L18 -14Q25 -13 26 -6L24 9Q19 15 11 13L-3 8Z','skin')
   path('M-3 7Q5 10 16 11L17 13Q11 15 -3 8Z',shade)
   if(!palm&&!count&&!close){
    S(6,-6,-28-37*span-18*rest)
    path('M-4 -1Q2 -6 9 -5L17 -4Q22 -2 19 2L11 3 6 6 1 6Z','skin')
    line('M9 3L13 2',crease,.78);R()
   }
   for(let j=3;j>=0;j--){
    const u=j<fixed?1:close?.02:sat((span-trail*j)*(1-.095*j*(1-span)))
    const fan=flat?[-5,-1,2,7]:fixed===2?[-6,5,0,1]:[-17,-3,9,23]
    const len=[20,22,19,14.4][j]*(.39+.61*u)
    const curl=(1-u)*[3.1,2.7,1.9,1.2][j]
    S([18,20,19,16][j],-10+6.84*j,fan[j]*u+[5,0,-4,-9][j]*(1-u))
    digit(j,len,curl*.6+.55*j*u,-.7-.23*(1-u),{nail:palm?0:.46+.46*u,edge:j===3?0:1-.77*u})
    R()
   }
   if(count||close||palm){
    const high=pose==='thumb'
    S(6,-6,high?-57:count?34:close?23:-18-46*span)
    path('M-5 5Q-4 -4 5 -6L12 -5 19 -3Q23 -2 21 2Q20 5 15 4L9 3 3 7Z','skin')
    line('M3 -5L11 -5 18 -3Q22 -2 21 2Q20 5 15 4L9 3',crease,.94)
    if(!palm)path('M15 -2L20 -.8 20 2 15 1Z',light)
    R()
   }
   if(!palm&&!count&&!close){
    line('M6 -7Q9 -10 13 -9M9 7l4 1','#af493c70',.94)
   }
   if(palm)line('M10 -6Q16 -3 14 5M18 -6L20 -.4','#ac423986',.88)
   R()
  }
  function grip(p,dir,rotation,frame,back){
   const emma=p.role==='E',side=dir===1?0:2
   const pulse=(a,b,c,d,lag=0)=>ease(a,b,frame-lag)-ease(c,d,frame-lag)
   const flick=emma?pulse(725,733,738,748)+pulse(1358,1365,1368,1379)+pulse(1481,1487,1491,1498)+pulse(2898,2912,2932,2950)+pulse(4500,4506,4510,4521,side):0
   const tense=emma?pulse(1414,1421,1441,1459)+pulse(1530,1541,1565,1587)+pulse(2987,2997,3021,3052)+pulse(4200,4206,4221,4233,side)+pulse(4494,4502,4525,4534,side)+pulse(4690,4698,4713,4729,side)+pulse(4911,4918,4934,4954,side):pulse(1552,1565,1581,1595)+pulse(3730,3733,3739,3745)
   const load=sat((p.squeeze??p.pressure??.2)+.62*tense)
   const spread=sat(p.spread??0)
   if(back){
    heel(rotation)
    S(1,-5,-12-15*spread)
    path('M-4 5Q0 -8 10 -11L'+(22+4*spread)+' '+(-13-3*flick)+'Q30 -11 24 -5L14 -3 7 6Z','skin')
    line('M4 -4Q7 -8 14 -8','#a640374f',1)
    R();return
   }
   const little=sat((p.littleFinger||0)+.65*flick)
   const drop=emma?-1.8:1.55
   heel(rotation)
   path('M-5 -7Q1 -10 6 -13L14 -15 20 -11 18 11 13 14Q6 13 -4 8Z','skin')
   path('M-4 6Q4 10 12 10L15 14Q6 14 -4 8Z',shade)
   for(let j=3;j>=0;j--){
    const open=1-ease(.06*j,.76+.08*j,1-spread)
    const length=[20,22.2,19.5,15.2][j]+(emma?0:1)-[1.4,2.2,2.65,1.25][j]*load+open*(3-j*.27)
    const y=[-10.9,-3.23,4.05,10.76][j]+drop*.35
    const lift=j===0?flick:0
    const bend=-[1.04,1.28,.94,.46][j]-.48*load+open*1.52
    const fan=[-13,-4,6,16][j]*open+drop+[ -3,-1,1,4 ][j]*(1-load)-lift*15+(j===3?11*little:0)
    S([12.7,13.2,12.4,11.8][j],y,fan)
    digit(j,length-(j===3?2.45*little:0),[.55,.13,-.04,-.73][j]+(emma?0:.9)+load*(.75-j*.36)+lift*1.5,bend-lift*1.8,
     {nail:(.91-.17*load)*(j===3?.81:1),wide:1.04+.045*load,edge:j<3?1.12:.35,contact:true})
    if(j<3)line('M'+(length*.51-1)+' '+(bend-1.4)+'l.8 2.2','#ac483b61',.74)
    R()
   }
   line('M4 -6Q7 -9 10 -9','#ac463b66',.88)
  }
  // Knuckle plane faces out. The thumb crosses the bent fingers for
  // a knock, but stays upright in the guard's gesture towards the exit.
  function fist(open,hit,high=false,axis=0){
   heel(axis)
   path('M-6 -8Q0 -11 6 -14L18 -15Q24 -14 27 -9L27 8Q20 16 11 15L-6 9Z','skin')
   for(let j=3;j>=0;j--){
    const ext=open*[17,19,15,10][j]
    const end=[28.4,30.4,27.7,23.4][j]+ext-hit*[.38,.05,.67,.95][j]
    S(10,-10.65+7.13*j,open*[-11,-3,6,14][j])
    digit(j,end-10,.6-j*.31,-.68-.45*hit,{wide:1.1,nail:open*.7,edge:j<3?1.2:0})
    line('M'+(end-15)+' -1l1.5 2','#ab443b75',.73)
    R()
   }
   if(high){
    path('M3 -9L8 -18 13 -25Q19 -34 22 -31Q26 -29 22 -22L19 -15 20 -10Z','skin')
    line('M7 -9Q11 -15 19 -12M14 -23l4 2',crease,1)
   }else{
    S(4,-9,-60*open+4*hit)
    path('M-3 3Q0 -10 8 -11L13 -10 22 -2Q25 2 21 5Q19 6 16 4L9 -1 4 2Z','skin')
    line('M4 1L9 -1 16 4Q20 7 22 3M11 -9l-2 2',crease,.96)
    path('M16 -.6L19 -3 22 0Q23 3 19 3Z',light)
    R()
   }
  }
  return {digit,free,grip,heel,fist}
 }
 function lighter({shape,pen,cheek},s){
  pen('M-5 22l8 -2M-5 26l7 -1.5M-5 30l5 -.8',cheek,.87)
  shape('M-5 '+(7+5*s)+'l3 -1 1 2 -3 1Z','#ffb18e')
 }
 function shield({shape,pen,cheek},cup){
  shape('M-13 0Q-6 -5 -5 -13L-1 -15Q1 -7 -8 1Z','#a33a343b')
  pen('M-11 -3Q-6 -6 -7 '+(-8-3*cup),cheek,.96)
 }
 function smoker({shape,pen,cheek},relax){
  pen('M-12 9Q-11 5 -7 4M-5 6l7 1M-6 10l6 1',cheek,.84)
  shape('M'+(-1-2*relax)+' -5l4 .6 -.4 2.2 -4 -.6Z','#ffb18e')
  shape('M-1 1l4 1 -.4 2 -4 -.6Z','#ffae8a')
 }
 return {enabled:true,studio,lighter,shield,smoker}
})()
