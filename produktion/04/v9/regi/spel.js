function spela(p,n){
 const e=p.role==='E',i=p.role==='I'
 const ramp=(a,b)=>ease(a,b,n),arc=(a,b,c,d)=>ramp(a,b)-ramp(c,d)
 const blink=t=>arc(t-2,t,t+1,t+4)
 if(n>=1880&&n<2035){
  const check=arc(1912,1916,1996,2001),lean=arc(1916,1937,1998,2020)
  const tap=arc(1950,1957,1960,1970)+.7*arc(1978,1983,1986,1996)
  if(e){
   p.look+=check*(.91-.28*tap-p.look)
   p.down+=check*(1.46-.49*tap-p.down)
   p.headX+=8*lean;p.angle+=7*lean-2*tap;p.nod+=3*lean
   p.squint=.28*lean-.19*tap;p.brow-=3*lean
   p.blink=Math.max(blink(1910),blink(2004))
  }else if(i){
   p.look+=lean*(-.54-p.look);p.down+=lean*(1.65-p.down)
   p.angle-=4*lean;p.nod+=2*tap
  }
 }
 if(n>=2164&&n<2242){
  if(i){
   const pull=arc(2174,2183,2186,2192),gag=arc(2192,2198,2201,2208)
   p.headX+=3*pull-2*gag;p.angle+=3*pull-2*gag
   p.nod-=3*pull;p.nod+=2*arc(2196,2201,2202,2206)
   p.blink=Math.max(p.blink,arc(2188,2193,2202,2209))
   p.drag+=4*pull-4*arc(2198,2205,2208,2216)
  }else if(e){
   const shock=arc(2193,2199,2209,2218),recover=arc(2205,2215,2223,2239)
   p.blink=blink(2201);p.look=.96-.46*arc(2213,2216,2220,2224)
   p.down=.13+.87*arc(2190,2196,2206,2213)
   p.angle-=6*shock;p.headX-=9*shock;p.brow+=6*shock-4*recover
   p.squint=.28*recover;p.smile=5*recover;p.lipTilt=-5*recover
   if(n<2218)p.mouth=[2.5*shock,6,0,0]
  }
 }
 if(n>=3334&&n<3520){
  if(e){
   const fear=arc(3335,3346,3433,3464),drop=arc(3340,3351,3390,3415)
   p.blink=blink(3338)+blink(3398)+blink(3470)
   p.down+=drop*(1.12-p.down)-.59*arc(3351,3356,3427,3452)
   p.look=.94-.32*drop;p.headX-=4*fear;p.nod+=5*drop
   p.brow=7*fear;p.squint=.02;p.angle+=6*drop-3*fear
   if(n<3359)p.mouth=[3*fear,5,0,0]
  }else if(i){
   const worry=arc(3406,3420,3497,3519)
   p.look+=worry*(-.92-p.look);p.yaw+=worry*(-.71-p.yaw)
   p.blink=Math.max(p.blink,blink(3410),blink(3470))
   p.down+=.45*worry;p.brow+=7*worry;p.squint=.24*arc(3341,3351,3400,3417)
   p.angle-=6*worry;p.nod+=3*arc(3471,3481,3491,3507)
  }
 }
 if(n>=5670&&n<5790){
  if(p.role==='V'){
   p.mouth=window.dub.who==='V'?window.dub.mouth:[0,6,0,0]
   p.down=.2+1.6*arc(5671,5676,5682,5689);p.look=-.45+.84*ramp(5683,5687)
   p.angle+=5*arc(5673,5680,5683,5696)
  }
  p.jaw=.2*p.mouth[0]
 }
}
