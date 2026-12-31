// Alternativ regi för 001. Samma bildklocka, repliker och kontaktposer.
;(()=>{
 // Låt blicken och rösten bära repliken i de längre dialogbilderna.
 // Utgå från respektive grundpose, utan historik mellan renderingssidor.
 window.lugnZoom={556:0,682:.28,964:0,1258:.42,1753:.22,1950:0,2077:0,2928:0}
 const act=cut11.act
 cut11.act=p=>{
   act(p)
   const i=audioFrame,e=p.role==='E'
   if(!e&&p.role!=='I')return
   let weight=0, angle=e?-1:.5, dx=e?2:-2
   if(i>=556&&i<964){
     weight=e?.48:.73
     // Ett enda lyft på citatet. Ingrid väntar ut Emma.
     if(e&&i>=825)angle=-1-3*(ease(877,897,i)-ease(915,942,i))
   }else if(!e&&i>=964&&i<1053){
     weight=.32;dx=-4
   }else if(e&&i>=1258&&i<1361){
     weight=.52-.27*(ease(1294,1305,i)-ease(1320,1331,i))
     angle=-1.7;dx=2.3
   }else if(e&&i>=1472&&i<1546){
     weight=.55
   }else if(e&&i>=1827&&i<1950){
     weight=.59;angle=-.6;dx=1
   }else if(!e&&i>=1950&&i<2077){
     weight=.37
   }else if(e&&i>=2077&&i<2157){
     weight=.42*(1-ease(2137,2157,i))
   }else if(i>=2195&&i<2336){
     weight=e?.37:.56
   }else if(i>=2928&&i<2988){
     weight=e?.42:.55;angle=e?-3.2:-1;dx=e?4:-2
   }else if(e&&i>=3043&&i<3137){
     weight=.45*(1-ease(3116,3137,i))
   }
   if(!weight)return
   p.angle+=(angle-p.angle)*weight
   p.nod*=1-weight
   p.headX+=(dx-p.headX)*weight
   for(const k of ['drag','tuft','ring'])if(p[k])p[k]*=1-weight
   // Uppdatera positionsloggen efter justeringen.
   const h=cut11.log.at(-1)
   if(h[0]==='head'&&h[1]===i&&h[2]===p.role)h.splice(5,3,p.angle,p.nod,p.headX)
 }
 // Emma avstår från att gestikulera medan Ingrid letar efter mobilen.
 const arm=duoFilm.arm
 duoFilm.arm=(p,d,w)=>{
   if(audioFrame<1472||audioFrame>=1546)return arm(p,d,w)
 }
})()
