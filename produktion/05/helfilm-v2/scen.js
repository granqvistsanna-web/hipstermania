function film(f){
 F=f+(f>=edit.splice?edit.skip:0)
 N=edit.source.findIndex(v=>v>F);T=F-edit.source[N-1]
 S();rect(0,0,W,H,"#15273b");view=c.getTransform()
 if(N>=16)finale()
 else dialogue()
 R()
 grade(F)
 if(F>=3113)rect(-1,-1,W+2,H+2,'#000')
}
function balcony(op=0,wipe=0,handle=0){
 plate(street)
 if(N===2){
  S(430-152*B(65,153),73+Math.sin(F*.32)*3,0,.68)
  c.translate(-672,0);c.globalAlpha=.89;johan(43,758,true,T);R()
 }
 if(wipe===1)plate(glass)
 else{
  plate(wet)
  if(wipe>0){S();c.beginPath();c.arc(355,183,35*wipe,0,TAU);c.clip();plate(street);plate(glass);R()}
 }
 rain(F,wipe);sideRail()
 const edge=612+146*op
 if(op>.3&&N===21){S();c.beginPath();c.rect(612,0,204,H);c.clip();johan(43,edge,true,T);R()}
 door(edge,op,40,handle)
}
function foreground(){plate(iron);wetRail(F);can()}
