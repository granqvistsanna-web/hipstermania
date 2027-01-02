/* Handritade, brutna fläckar för Lovisas yttertyg. En uppsättning per
   tygstycke och inga nya slumpvärden mellan rutorna. Kartorna mäts i E. */
const {seed,limit}=require('./papper-v01.cjs')
const parts=[
 'M-8 -3 C-8 -6 -5 -8 -2 -8 C-6 -4 -3 -4 -6 -1 Q-9 2 -8 -3Z M0 -8 C4 -10 8 -6 8 -3 C6 1 4 -5 1 -4 Q-2 -5 0 -8Z M6 1 C10 -2 9 6 5 7 C0 10 -3 8 -1 5 C2 4 4 5 6 1Z M-8 3 Q-7 0 -4 3 T-4 7 Q-9 8 -8 3Z',
 'M-9 3 C-12 -1 -6 -9 -2 -8 C1 -7 -1 -4 -4 -3 C-6 0 -5 5 -9 3Z M1 -7 C7 -9 10 -3 8 1 C8 3 6 4 3 4 Q2 3 4 0 C5 -3 0 -4 1 -7Z M-7 5 C-5 3 -2 4 0 5 Q6 5 2 8 Q-1 10 -4 8 T-7 5Z',
 'M-7 5 Q-11 0 -8 -3 C-7 -6 -4 -8 -1 -7 Q2 -6 -3 -3 Q-5 -2 -4 1 C-1 8 -5 8 -7 5Z M2 -7 C3 -11 9 -7 9 -3 Q8 -1 6 -2 Q3 -3 2 -7Z M7 0 C11 1 8 8 3 8 Q-2 9 0 4 C4 3 6 3 7 0Z',
 'M-10 0 C-9 -6 -7 -8 -2 -7 C4 -8 6 -8 6 -5 Q6 -2 4 -2 Q1 -5 -4 -3 C-7 -2 -3 3 -6 4 Q-10 5 -10 0Z M7 -2 C12 -3 9 5 4 7 C1 9 -5 8 -5 6 C-5 4 -2 4 1 4 Q5 4 7 -2Z',
 'M-7 -6 C-5 -9 -1 -8 2 -6 Q4 -3 2 -2 C0 -1 -4 -3 -5 -1 C-8 0 -10 -3 -7 -6Z M5 -6 C8 -10 10 -1 8 1 Q6 3 5 0 Q4 -2 5 -6Z M-8 1 Q-6 0 -3 3 Q1 6 4 3 Q9 2 7 5 Q4 10 -3 8 C-12 6 -10 1 -8 1Z',
 'M-7 4 C-11 -1 -7 -9 -3 -7 Q-1 -5 -3 -2 Q-6 1 -2 4 Q-3 10 -7 4Z M1 -6 Q1 -9 5 -8 Q11 -8 9 -3 Q8 2 5 0 C6 -4 0 -2 1 -6Z M7 2 C11 1 7 9 2 8 Q-3 7 1 4 Q4 4 7 2Z'
]
const dots=[
 'M-6 -1 C-6 -5 0 -7 3 -5 Q7 -3 6 1 C7 6 -1 7 -4 5 Q-7 3 -6 -1Z',
 'M-6 1 C-8 -3 -3 -5 -2 -5 Q5 -8 6 -1 C7 1 2 8 -1 6 C-4 6 -7 4 -6 1Z',
 'M-6 0 C-5 -4 -2 -6 2 -5 C5 -4 7 -3 6 1 Q4 6 -1 6 Q-9 7 -6 0Z'
]
const inks=[
 ['#847575','#706165','#423840','#251e25','#18151d',['#69483a','#674637','#5c4034','#53403e'],'#ccb09749'],
 ['#b58965','#977256','#664c43','#291b20','#1c151b',['#774226','#894625','#6a402b','#59392d'],'#efb87072'],
 ['#a78d72','#826a5c','#594747','#231b21','#19141d',['#824a2d','#754129','#69392b','#5b3832'],'#e6b4865e']
]
function create(layer,tone){
 const {go,stop,fill,clip,grad,c}=layer
 const [high,mid,low,var1,var2,cores,glint]=inks[tone]
 function panel(shape,bounds,id,rotation=0,size=1,shade=0){
  const [x0,y0,x1,y1]=bounds
  const rnd=seed(id*18839+4582)
  const pick=a=>a[Math.floor(rnd()*a.length)]
  go();clip(shape)
  fill(shape,grad(x0,y0,x1+12,y1,high,[.35,mid],[.67,mid],low))
  const queue=[]
  // Bara närmaste grannarna begränsar avståndet. De små fläckarna
  // fyller en del av mellanrummen, övriga får bära tygets glans.
  const cell=23*size,grid=new Map()
  function place(x,y,r,scale,small){
   let a=Math.floor(x/cell),b=Math.floor(y/cell)
   for(let j=b-1;j<=b+1;j++)for(let i=a-1;i<=a+1;i++){
    for(let o of grid.get(i+','+j)||[]){
     if((x-o.x)**2+(y-o.y)**2 < ((o.r+r)*scale)**2)return false
    }
   }
   const key=a+','+b
   const entry={x,y,r,small}
   if(!grid.has(key))grid.set(key,[])
   grid.get(key).push(entry);queue.push(entry)
   return true
  }
  const spanX=x1-x0+26*size,spanY=y1-y0+26*size
  for(const [lo,hi,lim,space,small] of [[8.0,12.15,29,1.00,false],[6.3,8.15,16,.97,false],[2.25,4.75,9,.96,true]]){
   for(let i=0;i<lim*spanX*spanY/(size*size*389);i++){
    place(x0-13*size+rnd()*spanX,y0-13*size+rnd()*spanY,(lo+rnd()*(hi-lo))*size,space,small)
   }
  }
  for(const {x,y,r,small} of queue){
   let theta=rotation+41*Math.sin(x*.056+y*.028)+(rnd()-.5)*95
   const stretch=.78+.36*rnd()
   let t=r/(small?6.35:9.6)
   go(x,y,theta,t*stretch*(rnd()>.5?-1:1),t/stretch)
   c.transform(1,rnd()*.25-.16,.43*(rnd()-.5),1,0,0)
   let ring=pick(parts),ink=rnd()<.42?var1:var2
   if(small||rnd()<.09){
    fill(pick(dots),ink)
   }else{
    go(.45*(rnd()-.5),.45*(rnd()-.5),rnd()*56,1.07,1.12)
    fill(pick(dots),pick(cores));stop()
    go(-.54,-.84);fill(ring,glint);stop()
    fill(ring,ink)
   }
   stop()
  }
  // Kontinuerlig pappersbelysning. Håll de allra mörkaste kontrasterande bågarna.
  fill(shape,grad(x0,y0,x1,y1,'#ffecbd0b','#42193005','#240f250f'))
  if(shade>0){c.globalAlpha=shade;fill(shape,'#17101c')}
  stop()
 }
 return {panel,glint,high,mid,low}
}
module.exports={create}

