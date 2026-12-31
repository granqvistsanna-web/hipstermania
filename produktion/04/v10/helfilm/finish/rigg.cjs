// Finish är ett separat lager. Den vanliga Samregi-exporten lämnas orörd.
const base=require('../samregi/rigg.cjs')
function change(s,anchor,value){
 if(!s.includes(anchor))throw Error('Saknar: '+anchor)
 return s.replace(anchor,()=>value)
}
function tail(t){
 // Fördela om kroppsrörelsen över bortklippta pauser. Ursprunglig dubb och
 // text behåller varje bildnummer. Flytta aldrig en pose över ett scenbyte.
 for(const [a,b] of [[598,614],[754,781],[880,897],[944,963],[1421,1459],[1621,1641],[1946,1963],[1976,1995],[2983,2997],[3007,3027],[3182,3202],[3614,3636]]){
  const [g0,f0]=t[a],[g1,f1]=t[b]
  for(let n=a+1;n<b;n++){
   const k=(n-a)/(b-a)
   t[n]=[Math.round(g0+k*(g1-g0)),Math.round(f0+k*(f1-f0)),t[n][2]]
  }
 }
 // Den bortklippta pausen på Sejdeln är 13 rutor. Fördela rörelsen
 // före första stavelsen så att inte hela rummet flyttar sig i ett steg.
 if(t[5255][3]!==149||t[5284][3]!==191)throw Error('Kontrollera Sejdelns start')
 for(let n=5255;n<5284;n++)t[n][3]=149+(n-5255)*42/29
 if(t[5099][1]!==5235||t[5120][3]===undefined)throw Error('Okänd slutklippning')
 for(let n=5100;n<5120;n++){
  if(t[n][1]!==-1)throw Error('Kontrollera svartbilden vid '+n)
  t[n]=t[5099].slice()
 }
}
function studio(html,root){
 let s=base.studio(html,root)
 // Rörligt sidoljus på den målade fonden, med ett svagare reflexljus på figurerna.
 s=change(s,'samspel.ljus(c,id)','samspel.ljus(c,id);finishLight.cast(c,id)')
 s=change(s,"pool(c,359,-12,203,269,", "finishLight.cast(c,id);pool(c,359,-12,203,269,")
 s=change(s,'atelje.metal(c,shape);','atelje.metal(c,shape);finishLight.can(c,shape,x,a);')
 s=change(s,'const {x,y,yaw,glance,down,blink,pitch,brow,nod}=samspel.vakt(p)',
  'if(window.outputFrame>=5100)p={...p,mouth:[0,6]};const {x,y,yaw,glance,down,blink,pitch,brow,nod}=samspel.vakt(p)')
 return s
}
function door(){
 // Dämpa svänget när tyngden tas upp på stödbenet. Armarna följer efter knäna.
 let s=base.door()
 s=change(s,'side*4,1,46]', 'side*4+finishLight.sway(side),1,46]')
 s=change(s,'const cx=p.x+90,cy=p.y+73-19*lift','const cx=p.x+90,cy=p.y+73-19*lift+finishLight.sway(1)')
 return s
}
function pub(source){
 // Ett hårt klipp från gatan, sedan en sammanhängande åkning till fönsterbordet.
 let s=base.pub(source)
 s=change(s,'const overview=interior&&f<188','const push=ease(5255,5296,window.outputFrame)')
 s=change(s,'(overview?456:392)','(456-64*push)')
 return change(s,'(overview?598:545)','(598-53*push)')
}
module.exports={...base,studio,door,tail,pub}
