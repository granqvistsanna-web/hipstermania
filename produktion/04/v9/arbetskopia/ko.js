 // Feet plant in turn while the upper body recoils from the advancing pair.
 function crowd(c,u){
  const group=[
   ['B',386,327,.462,562,561,2,60,416,564,34],
   ['G',176,324,.448,560,639,3,44,428,568,14],
   ['M',66,326,.432,561,629,0,33,441,562,14],
   ['K',125,348,.448,557,592,5,47,418,560,14]
  ]
  for(const [id,x,y,s,cx,feet,delay,dist,hip,split,regain] of group){
   const t=u-397-delay
   const rear=ramp(-3,10,t),front=ramp(10,23,t),returnR=ramp(38,46,t),returnL=ramp(46,54,t)
   const shift=dist*(rear+front)/2-regain*(returnR+returnL)/2
   const bob=Math.sin(Math.PI*rear)+Math.sin(Math.PI*front)+.54*(Math.sin(Math.PI*returnR)+Math.sin(Math.PI*returnL))
   const lean=1.1*Math.sin(t/12)-3*bob+2*ramp(44,52,t)
   const high=2.3*bob
   const length=feet-hip
   oval(c,x-shift,y+1,36,4,'#0e0e206e')
   at(c,x-shift,y-length*s-high,0,s)
   for(const side of [1,-1]){
    const left=side<0
    const forward=left?rear:front,back=left?returnL:returnR
    const dx=(shift-dist*forward+regain*back)/s
    const dy=(high-8*Math.sin(Math.PI*forward)-4*Math.sin(Math.PI*back))/s
    c.save()
    c.transform(1,0,dx/length,1+dy/length,0,0)
    c.translate(-cx,-hip)
    piece(c,id,left?452:split,hip-1,left?split-451:679-split,length+4)
    c.restore()
   }
   c.rotate(lean*rad);c.translate(-cx,-hip)
   piece(c,id,452,6,226,hip-3)
   c.restore()
  }
 }
