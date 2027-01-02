// Exteriören sedd tvärs över spåret. Vagnen angör på kamerasidan av kuren.
for(let j=0;j<27;j++){
 const u=j/26,t=1-(1-u)**1.44,x=1205-359*t,z=.61+.365*t,ground=1353+178*t
 begin(1080,1920,1)
 const r=seed(391)
 for(const dx of [-82,82]){
  const lamp=x+dx*z
  nearT(lamp,ground+80,63*z,170*z,'#ffb058',.24)
  for(let m=0;m<110;m++){
   const h=r()*285*z
   box(lamp-h*.42+(r()-.5)*(55+h*.12),ground+h,4+r()*34,1+r()*2,'#ffcd8259')
  }
 }
 S(x,ground-218*z,0,z)
 front(j,.61,z)
 R()
 write('fram'+j)
}
