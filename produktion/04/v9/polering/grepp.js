  // Samma handled driver ärmen och en enda kontur från handlov till fingertoppar.
  // Tummen ligger inne i kassen. Vid släpp glider fingrarna bakom sömmen.
  const grips=[-1,1].map(d=>{
   const late=d>0?2.8:0
   const squeeze=beat(f,69+late,80+late,318+late*.5,328+late*.5)
   const tug=beat(f,108+late,124+late,132+late,156+late)
   const relax=beat(f,204+late,219+late,232+late,248+late)
   const pressure=squeeze*(.74+.26*tug-.16*relax)
   const anchor=83+7*spread
   const depth=(d<0?5.4:4.7)*pressure
   return {d,late,squeeze,pressure,anchor,depth}
  })
  // Två lokala veck längs fållen. Behåll väskans gamla form utanför greppet.
  function rim(){
   if(!grips.some(g=>g.pressure))return 'M-89 0Q-10 '+dip+' 89 0'
   let edge='M-89 0'
   for(let j=1;j<=48;j++){
    const t=j/48,x=-89+158*t+20*t*t
    let y=2*t*(1-t)*dip
    for(const g of grips){
     const u=(x-g.d*(g.anchor-19))/17
     y+=g.depth*Math.exp(-u*u)*Math.min(1,(89-Math.abs(x))/10)
    }
    edge+='L'+x+' '+y
   }
   return edge
  }
  const lip=rim()
  function grasp(g,wr,arm){
   const {d,late,squeeze,pressure,depth,anchor}=g
   const dock=beat(f,66+late,76+late,323+late*.55,335)
   const x=d*anchor*width,y=depth-4+(d>0?.6:0)
   wr[0]=mix(wr[0],bx+x*Math.cos(theta)-y*Math.sin(theta),dock)
   wr[1]=mix(wr[1],by+x*Math.sin(theta)+y*Math.cos(theta),dock)
   // En lätt vridning innan fingrarna viker sig. Lillfingret lossnar först.
   const tilt=rot-d*(2+3*pressure+4*(1-dock))
   const lengths=d<0?[13,18.3,20,16.3]:[12.2,17.1,19.5,15.4]
   const tips=lengths.map((h,j)=>{
    const start=69+late+(3-j)*.92,release=319+late*.5+j*1.1
    const curl=beat(f,start,start+6,release,release+5.4)
    return 3+curl*(h-3)-pressure*(j===3?1.1:.6)
   })
   const [little,ring,middle,index]=tips
   const knuckle=-9-1.6*squeeze
   // Genomgående silhuett, med avsmalnande fingrar och gemensam handrygg.
   return ()=>{
    // Räkna tillbaka från den faktiska ärmvinkeln till handens lokala plan.
    const delta=arm.cuff-tilt*Math.PI/180
    const u=-d*Math.cos(delta),v=Math.sin(delta)
    const cuff=h=>[-8*u-h*v,-8*v+h*u].join(' ')
    const contour='M'+cuff(-7)+'Q-4 '+(knuckle+1)+' 10 '+knuckle+
    'Q16 '+(knuckle-2)+' 21 '+knuckle+'Q29 '+knuckle+' 31 -4'+
    'Q33 0 31 '+(index-3)+'Q30 '+(index+2)+' 24 '+(index-1)+
    'L23 '+(middle-3)+'Q22 '+(middle+2)+' 17 '+(middle-.2)+'Q15 '+(middle-1)+' 15 '+(ring-2)+
    'Q13 '+(ring+1)+' 9 '+(ring-.1)+'Q7 '+(ring-.7)+' 7 '+(little-1)+
    'Q2 '+(little+2)+' .4 '+(little-3)+'Q-1 6 '+cuff(7)+'Z'
    S(wr[0],wr[1],tilt,-d,1)
    if(squeeze>.01){
     S(.5,1.3);ctx().globalAlpha*=squeeze;path(contour,'#250d205c');R()
    }
    path(contour,'skin')
    const crease=(x,y,n)=>line('M'+x+' '+y+'Q'+(x+.2)+' '+(y-3)+' '+(x-.75)+' '+(y-n),'#8f3436ac',1.06)
    crease(7,little-1,3+6*squeeze)
    crease(15,ring-2,3+8*squeeze)
    crease(24,index-1,3+7*squeeze)
    if(squeeze>.03){
     S();ctx().globalAlpha*=squeeze
     for(let j=0;j<4;j++){
      const x=[3.5,11,19.2,27.7][j],y=tips[j]-5.4
      S(x,y,j*2-4)
      path('M-2.1 0Q.1 -1.6 2 0L1.7 2.4Q0 3.3 -1.9 2Z','#ffc7a463')
      R()
     }
     line('M3 -4Q7 -6 10 -5M14 -6Q18 -8 21 -6','#ffccaa45',.85)
     R()
    }
    R()
   }
  }
