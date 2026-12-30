  {
   const ink='#272535',blue='#345991',paper='#f7eee2',muted='#565c70'
   const text=(x,y,s,size,col=ink,w=500,width=145)=>{
    g.font=w+' '+size+'px "Helvetica Neue", Helvetica, Arial, sans-serif'
    g.fillStyle=col
    g.fillText(s,x,y,width)
   }
   function avatar(x,y,name){
    const radius=13
    g.save()
    g.beginPath();g.arc(x,y,radius,0,Math.PI*2);g.clip()
    g.imageSmoothingEnabled=true
    g.imageSmoothingQuality='high'
    g.drawImage(cut11.selfies[name],x-radius,y-radius,radius*2,radius*2)
    g.restore()
   }
   function like(x,y){
    S(x,y)
    O(0,0,7,7,blue)
    path('M-4 -1H-2V4H-4ZM-1 -1L1 -5Q3 -6 2 -1H4Q5 0 3 4H-1Z',paper)
    R()
   }
   box(-80,-133,160,266,3,'#dcdbe0')
   box(-80,-133,160,26,2,blue)
   box(-73,-129,18,18,3,paper)
   path('M-65 -111V-118H-68V-121H-65V-123Q-65 -128 -59 -127V-124Q-62 -125 -62 -122V-121H-59L-59.5 -118H-62V-111Z',blue)
   text(-47,-115,'Kommentarer',13,paper,700)
   for(const x of [59,64,69])O(x,-120,1.3,1.3,paper)
   box(-79,-106,158,105,1,paper)
   avatar(-63,-88,'emma')
   text(-47,-84,'Emma Evelina Hermansson',10.7,blue,700,121)
   text(-72,-61,'Fyra indieband och',14)
   text(-72,-44,'inte en enda tjej?',14)
   text(-72,-16,'Gilla',11.8,muted,600)
   text(-35,-16,'Svara',11.8,muted,600)
   like(48,-20);text(58,-16,'86',11,muted,600)
   box(-79,0,158,131,1,paper)
   avatar(-63,17,'johan')
   text(-47,21,'Johan Westerbo',11.8,blue,700)
   text(-71,44,'Tråkigt att du',14)
   text(-71,61,'känner så.',14)
   const on=u<12
   if(on)box(-71,74,63,26,6,blue)
   text(-63,92,on?'Gillar  1':'Gilla',13,on?paper:blue,700)
   text(4,92,'Svara',12,muted,600)
   line('M-70 106H70','#cec7c6',.8)
   text(-67,122,'Skriv en kommentar…',10,'#777582')
  }
