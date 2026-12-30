// Handens lokala ram följer burken. Handleden följer sömmen på ärmen.
// Lägg tummen bakom plåten, sedan handen med fyra olika långa fingrar framför.
;(()=>{
 const sat=x=>Math.min(1,Math.max(0,x))
 const mix=(a,b,t)=>a+(b-a)*t
 cut11.grasp=(p,d,theta,back,{S,R,path,line,heel})=>{
  const skin=d=>path(d,'skin')
  const score=d=>line(d,'#8e3438ab',1.06)
  const open=sat(1-(p.grasp11??1)), easeOut=open*open*(3-2*open)
  const press=sat(p.pressure??p.squeeze??.16)
  const hip=p.role==='I'&&audioFrame<404
  const spread=sat((p.spread||0)*.6+easeOut)
  const cuff=((theta+360+180*(d<0)+180)%360)-180
  if(back){
   heel(cuff)
   S(0,0,-13*spread-(hip?26:0))
   skin('M-7 -6Q0 -11 5 -14Q11 -20 17 -20C23 -21 24 -14 18 -12L12 -8 6 6 -5 7Z')
   R()
   return
  }
  S(0,0,hip?3:p.role==='E'?-1:1,1-.045*press+.13*spread,1+.03*press+.095*spread)
  // Handen mjuknar från lillfingret när den har lämnat plåten.
  const drop=(p.releaseFingers||0)*ease(4824,4832,audioFrame)
  const t=hip?.5:spread*(1-.82*drop)
  const i=32+3.1*t,m=35+4.4*t,r=33+2.6*t-2*drop,l=28+1.7*t-4*drop
  const h=-14.3-2*t
  const outline='M-7 -7Q-1 -8 6 -12Q11 -14 15 '+(h+.4)+
    'L'+(i-3)+' '+h+'C'+(i+2.4)+' '+h+' '+(i+3)+' -9 '+i+' -6.9'+
    'C'+(m+2.3)+' -6.7 '+(m+2.3)+' -1.5 '+m+' .7'+
    'C'+(r+4.2)+' 3 '+(r+3.2)+' 7 '+r+' 7.9'+
    'Q'+(l+6)+' 13.3 '+(l-1)+' 14.1L15 14Q6 13 -7 7Z'
  S(.18,1.3);path(outline,'#36172949');R()
  skin(outline)
  path('M-5 5Q6 11 14 11L30 11.6Q31 14 23 14L14 14Q5 13 -5 7Z','#912b3518')
  score('M'+i+' -6.9Q25 -7.7 16 -6.2M'+m+' .7Q26 -.3 16 1.2M'+r+' 7.9Q25 6.7 17 7.7')
  R()
 }
})()
