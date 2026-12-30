async function setup(n,other){
 N=n;layers={};cast=[];parts={};camKeys=roomKeys[n];imgs={}
 for(const [k,url] of Object.entries(other)){const im=new Image();im.src=url;await im.decode();imgs[k]=im}
 const tmp=surface(W,H).getContext('2d');tmp.drawImage(photo,0,0)
 sourceRGB=tmp.getImageData(0,0,W,H).data
 if(!noise)noise=bake(paperV)
 if(N===16){camKeys=roomKeys[10];panel=bake(dry);camKeys=roomKeys[16]}
 clean=bake(dry);if(rails[n])ironV=bake(railV)
 if(n===7){prepare();return}
 buildCast();buildHands();inserts()
}
function frame(i){
 metrics={index:i,shot:N,triangles:0}
 F=i+(i>=2568?12:0);T=F-edit.source[N-1];f=F
 c.setTransform(Z,0,0,Z,0,0);box(-1,-1,W+2,H+2,'#121b27')
 c.drawImage(clean,0,0,W,H)
 if(N===16&&T<31){
  camKeys=roomKeys[10];c.drawImage(panel,0,0,W,H);insertFrame();camKeys=roomKeys[16]
 }else if(N===7){f=T;outside();doorV(camKeys[5]);characters07(T);finalRail()}
 else if([4,10,11,19,20,23].includes(N))insertFrame()
 else{
  playCast()
  setting()
  playHands()
  finalRail()
 }
 save();c.globalAlpha=.16;c.globalCompositeOperation='overlay';c.drawImage(noise,0,0,W,H);restore()
 if(F>=3113)box(-1,-1,818,461,'#000')
}
