 function finspel(p,n){
  const emma=p.role==='E'
  const ramp=(a,b)=>ease(a,b,n),beat=(a,b,c,d)=>ramp(a,b)-ramp(c,d)
  const blink=f=>{p.blink=Math.max(p.blink,beat(f-2,f,f+1,f+4))}
  const aim=(x,y,k)=>{p.look+=(x-p.look)*k;p.down+=(y-p.down)*k}
  const smile=k=>{p.smile=(p.smile||0)+k}
  // Tröjan. Ögonen hittar kragen först. Ingrid lyfter blicken innan hakan.
  if(!emma&&n>=468&&n<=516){
   const check=beat(479,489,499,511)
   aim(-.36,1.88,beat(475,479,497,501))
   p.angle=-.5-7.5*check+1.3*beat(504,511,511,516)
   p.nod+=4.3*check;p.headX-=3*check
   p.brow+=4*beat(481,486,493,505)
   smile(3.1*beat(491,498,501,514))
   blink(503)
  }
  // Ett tyst svar under pausen efter citatet.
  if(n>=1033&&n<1100){
   if(emma){
    const wait=beat(1041,1054,1064,1089)
    p.nod-=2.2*wait;p.angle-=2.5*wait;p.brow+=4*wait
    p.headX+=1.8*beat(1062,1075,1077,1098)
   }else{
    const avoid=beat(1048,1051,1062,1066)
    aim(-.26,1.28,avoid)
    p.angle-=4.2*beat(1051,1060,1064,1078)
    p.nod+=2.6*beat(1050,1059,1062,1074)
    smile(-3*beat(1064,1072,1078,1097))
   }
  }
  // En snabb blick på Emma innan Ingrid följer med till skärmen.
  if(!emma&&n>=1868&&n<1930){
   aim(-.96,.28,beat(1874,1877,1890,1894))
   const up=beat(1876,1883,1889,1902)
   p.angle+=5.2*up;p.nod-=2.5*up;p.brow+=3*up
  }
  if(!emma&&n>=3152&&n<=3178){
   aim(-.91,.37,ramp(3157,3161))
   const turn=ramp(3159,3172)
   p.yaw=.88-1.74*turn;p.headX=3*p.yaw
   p.angle-=4*beat(3159,3165,3166,3175)
   blink(3165)
  }
  if(!emma&&n>=3288&&n<=3308){
   aim(.93,.38,ramp(3291,3295))
   p.yaw=-.73+1.6*ramp(3294,3305);p.headX=3*p.yaw
   p.angle-=3.8*beat(3294,3299,3300,3307)
  }
  // Låt avbrottet fortplanta sig genom nacken efter att steget stannat.
  if(n>=5014&&n<5037){
   const lead=emma?3:0
   const catchUp=beat(5017+lead,5022+lead,5023+lead,5033+lead)
   p.nod-=3*catchUp;p.brow+=3*catchUp
   p.angle-=2.4*catchUp
  }
  // Våra. Ett kort motstånd i handleden innan Ingrid bär hela vikten.
  if(n>=5745&&n<5790){
   const grip=beat(5755,5760,5763,5773)
   p.pressure=.22+.72*grip
   if(emma){
    aim(.68,1.18,beat(5752,5755,5762,5766))
    p.headX+=2.3*grip;p.nod+=1.8*grip
   }else{
    p.nod+=2.8*beat(5759,5765,5766,5773)
    p.brow-=2.3*grip
   }
  }
  if(window.probe){
   const {x,y,yaw,angle,look,down,nod,roll,headX,blink,drag}=p
   window.probe[p.role]={x,y,yaw,angle,look,down,nod,roll,headX,blink,drag}
  }
  Object.assign(p,window.poseData?.[p.role])
 }
