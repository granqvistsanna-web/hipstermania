// Grunda i B-stolpens proportioner och färgordning på platsfotot.
// Den lilla tidtabellen har oskarpa rader, inga påhittade avgångar.
function boards(ad){
 const r=seed(87)
 S()
 path('M300 911H334V1019H300Z','#291f2e')
 box(301,913,32,14,'#beb5bb')
 box(301,913,31,1,'#e1d5d4')
 box(301,925,32,2,'#b3a5ab')
 const rows=(x,y,n,w,h,color)=>{
  let u=x
  S();c.filter='blur(0.65px)'
  for(let i=0;i<n;i++){
   let l=w*(.6+r()*.7)
   box(u,y,l,h,color)
   u+=l+1.1
  }
  R()
 }
 rows(303,916,4,4.4,2.4,'#405574')
 rows(303,921,3,3.8,1.3,'#696677')
 const fields=['#186aa2','#252737','#499051','#d5b44e']
 for(let j=0;j<6;j++){
  const y=928+j*9
  box(301,y,32,7.9,'#bdb3b5')
  if(j<4){
   box(301,y,10,7.9,fields[j])
   rows(312.7,y+1.8,3,4,1.5,'#625870')
   rows(312.7,y+4.4,2,3.4,1,'#877a82')
   rows(304,y+2,1,2.6,3.4,j===3?'#494246':'#e9dfd9')
  }
 }
 box(301,982,32,36,'#b3a7af')
 for(let j=0;j<10;j++)rows(303,985+2.55*j,4,4.5,.72,'#847b8b8c')
 box(302,983,30,1,'#d3c3bda1')
 box(335,887,2.7,7.5,'#b5a3a2')
 O(331,872.6,1.3,1.3,'#4e5869')
 R()
 // Reklampelaren sedd snett från spåret. Mörk ram, dis i glaset och reflekterat kurlyse.
 S()
 const frame='M416 877L488 876L488 1056L416 1055Z'
 path(frame,grad(416,877,488,1056,'#221b24','#44303a','#231d2b'))
 line('M417 878L487 877V1055','#976961',.8)
 line('M418 1053H485','#120f1c',2)
 box(418,892,68,144,'#17111c')
 S()
 c.translate(419,896);c.transform(1,-.005,0,1,0,0)
 c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high'
 c.drawImage(ad,0,0,66,136)
 box(0,0,66,136,grad(0,0,59,132,'#23132a60','#692f3037','#49273466'))
 box(0,0,66,136,grad(0,0,0,136,'#22121d58','#f7a05608','#2114260f','#2b1c2a39'))
 path('M0 49L66 8V30L0 71Z','#ffe0c219')
 path('M0 78L66 37V42L0 83Z','#fdceb40c')
 for(let j=0;j<1400;j++)box(r()*65,r()*135,.69,.79,j%2?'#571a3013':'#ffe6c817')
 R()
 box(418,891,68,1.5,'#aa7e68')
 box(418,1035,68,1.4,'#856154')
 nearT(473,906,65,58,'#ffb068',.16)
 R()
 S()
 for(let j=0;j<175;j++){
  const h=r()*143
  c.globalAlpha=(.07+.14*r())*(1-h/170)
  const dy=1077+h
  c.drawImage(ad,0,510-3.5*h,384,5,419-h*.19+(r()-.5)*(7+h*.42),dy,65+r()*8,.6+r()*1.75)
 }
 R()
}
boards(ad)
