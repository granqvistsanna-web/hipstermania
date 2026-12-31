 // Glasögonen lämnar plats åt kassen. Baskern reagerar först när Ingrid
 // kommer nära. Kepsen och Mustaschen behåller båda fötterna i golvet.
 function crowd(c,u){
  const step=(a,b)=>ramp(a,b,u)
  const glance=(a,b,h,k)=>step(a,b)-step(h,k)
  const group=[
   ['B',386,327,.462,562,561,416,564,44,407,419,433],
   ['G',176,324,.448,560,639,428,568,32,399,409,420],
   ['M',54,326,.432,561,629,441,562,0],
   ['K',111,348,.448,557,592,418,560,0]
  ]
  for(const [id,x,y,s,cx,feet,hip,split,dist,start,plant,end] of group){
   const rear=dist?step(start,plant):0,front=dist?step(plant,end):0
   const shift=dist*(rear+front)/2
   const high=(id==='G'?1.8:1.2)*(Math.sin(Math.PI*rear)+Math.sin(Math.PI*front))
   const lean=id==='G'?-3.9*glance(397,404,411,425)+.85*glance(425,431,441,454):
              id==='B'?-4.3*glance(409,419,432,450)-1.4*glance(451,463,620,640):
              id==='K'?-1.35*glance(441,453,469,482):0
   const length=feet-hip
   oval(c,x-shift,y+1,36,4,'#0e0e206e')
   at(c,x-shift,y-length*s-high,0,s)
   for(const side of [1,-1]){
    const left=side<0,progress=left?rear:front
    const dx=(shift-dist*progress)/s
    const dy=(high-(id==='G'?5:3.6)*Math.sin(Math.PI*progress))/s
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
