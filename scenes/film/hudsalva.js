// Försvarets 10 ml stick. Origin at the finger grip, in Emma's wrist frame.
function drawHudsalva(r){
 const {path,line,O,S,R}=r,c=r.ctx()
 const green='#344129',cream='#fff5db'
 const barrel=c.createLinearGradient(-12.5,0,12.5,0)
 for(const [x,col] of [[0,'#1c271c'],[.13,'#41492b'],[.31,'#4e5938'],[.43,green],[.84,'#263122'],[1,'#151f1d']])
  barrel.addColorStop(x,col)
 path('M-12.5 -37H12.5V10C12.5 15 -12.5 15 -12.5 10Z',barrel)
 path('M-12.5 -36H12.5V-30Q0 -27 -12.5 -30Z','#171e19')
 line('M-10.7 -34V-2','#eac98b45',.68)
 path('M-8 -14L-5 -14Q-5 -5 -1 2L-10 2Z','#d4e4ae17')
 c.textAlign='center';c.textBaseline='middle'
 // Place the lettering on a shallow arc, narrowing at the two edges.
 function print(str,y,width,size){
  const step=width/str.length
  c.font='bold '+size+'px Arial';c.fillStyle=cream
  for(let i=0;i<str.length;i++){
   const x=(i+.5-str.length/2)*step
   S(x,y-.009*x*x,-x)
   c.fillText(str[i],0,0,step*(1.04-.14*Math.abs(x)/11))
   R()
  }
 }
 print('HUDSALVA',-22,22,4.7)
 print('FÖRSVARETS',-17,22.4,4.35)
 print('10ml',-12.3,9,4.5)
 const lid=c.createLinearGradient(-14,0,14,0)
 lid.addColorStop(0,'#d7c7b1');lid.addColorStop(.29,cream);lid.addColorStop(.78,'#deddd1');lid.addColorStop(1,'#a4adba')
 path('M-13.6 -41H13.6V-36C13.6 -30 -13.6 -30 -13.6 -36Z',lid)
 O(0,-41,13.6,5.4,cream)
 line('M-11 -37.5Q-4 -35 5 -36','#fffcea',.55)
 S(0,-41,0,1,.54)
 for(const [x,y] of [[-2.7,-6],[2.7,-6],[0,-3.3]]){
  S(x,y)
  path('M-2 -1L-1 -.3 0 -1.5 1 -.3 2 -1 1.4 1H-1.4Z',green)
  R()
 }
 c.font='bold 2.8px Arial';c.fillStyle=green
 c.fillText('MILITÄR',0,.1,14);c.fillText('APOTEKET',0,3.2,17);c.fillText('66101',0,6.2,10)
 R()
}
