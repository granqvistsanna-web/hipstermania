// Endast vid OMSLAG=1. B, G och lampan i O kompletterar 001:s bokstäver.
const cover='board',cut11={}
const skyltDela={
 B:[96,'M3 0H53C79 0 90 12 90 35Q90 57 73 66Q94 73 94 102Q94 144 54 144H3Z M35 26V56H46Q59 56 59 41Q59 26 46 26Z M35 84L34 117H48Q62 117 62 100Q62 84 47 84Z'],
 O:[91,'M45 0C78 -1 89 17 89 47L90 99C90 126 78 145 46 145C13 145 1 126 2 97V46C2 15 14 0 45 0Z M36 32H55V42H36Z M35 45H56V57C56 66 66 70 66 83Q66 106 45 106Q24 106 24 83C24 71 35 66 35 57Z'],
 G:[95,'M92 51H60V41Q60 28 47 28Q34 28 34 46V99Q34 117 48 117Q61 117 61 99V91H47V67H92V141H73L70 131Q61 145 42 145Q2 145 2 102V47Q2 0 47 0Q92 0 92 42Z']
}
const facePosterDela=direct002
direct002=function(p,id,k,j){
 facePosterDela(p,id,k,j)
 const e=id==='E'
 p.blink=0;p.look=e?.91:-.9;p.down=e?-.24:.34;p.intent=.93;p.brow=e?-3.2:3.1
 p.smile=e?5.8:2.4;p.eyes=e?.45:.31;p.offsetLid=e?-.64:.43
 p.mouth=[e?.61:0,7,0,0]
}
const lensPosterDela=view3
view3=function(n,t){
 if(n===1)return [444,646,-410]
 if(n===2){
  role[2].E[1]=256
  role[2].I[1]=542
  return [420,525,-318]
 }
 return lensPosterDela(n,t)
}
const chooseCoverTake=takeFlow
takeFlow=function(k,i){
 if(k===pack)return delFrame>116?54:15
 if(k===resting)return 3
 return chooseCoverTake(k,i)
}
captionDela=function(){
 save();c.resetTransform()
 const v=grad(0,0,0,1920,'#0c1327ae','#0c13272a','#fb863700','#25223b02','#08142490')
 box(0,0,1080,1920,v)
 save();c.globalCompositeOperation='screen'
 lightFX(498,707,499,538,'#ff9944',.23)
 const r=seed(772)
 for(let n=0;n<73;n++){
  const x=r()*1230-75,y=r()*900-16
  const w=r()*45+12
  if(n%7===0)lightFX(x,y,w,w,n%3?'#ffc483':'#c6defd',.13*r())
  if(x>120&&x<970&&y>668)continue
  line('M'+x+' '+y+'l-3 '+(9+r()*31),'#d0e7f42e',.4+r()*2)
 }
 restore()
 cut11.title(c)
 restore()
}
