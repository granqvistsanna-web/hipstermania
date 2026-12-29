const stage=document.querySelector('canvas'),out=stage.getContext('2d')
const sound=document.querySelector('audio'),cc=document.getElementById('cc')
const frames=[],src='../../produktion/04/storyboard/bilder/',puppets=[]
let actors
function surface(w=640,h=360){return Object.assign(document.createElement('canvas'),{width:w,height:h})}
async function loadFilm(){
 const pages=await Promise.all(Array.from({length:7},async(_,i)=>{let a=new Image();a.src=src+'0'+(i+1)+'.png';await a.decode();return a}))
 for(let n=1;n<=36;n++){
  let index=n-1
  const swap=[2,15,18,25,26,28].indexOf(n)
  if(swap>=0)index=36+swap
  const img=pages[Math.floor(index/6)]
  const col=index%2,row=Math.floor(index%6/2)
  const w=img.width/2,h=img.height/3
  const sw=Math.min(w-10,(h-10)*16/9),sh=sw*9/16
  const cel=surface(),c=cel.getContext('2d')
  c.imageSmoothingQuality='high'
  c.drawImage(img,(col+.5)*w-sw/2+(n===15?38:0),(row+.5)*h-sh/2,sw,sh,0,0,640,360)
  frames[n]=cel
 }
 actors=await take.load();actors.wide=new Image();actors.wide.src='../../backgrounds/04-bas.png';await actors.wide.decode();corridor.prep()
}
function preparePuppets(){
 for(let n=1;n<=36;n++)puppets[n]=new Puppet(n)
}
if(!window.studio)window.ready=loadFilm().then(setup)
function setup(){
 preparePuppets()
 display(0)
 const draw=()=>display(Math.min(movie.total-1,Math.floor(sound.currentTime*24)),cc.checked)
 function tick(){draw();if(!sound.paused)requestAnimationFrame(tick)}
 sound.onplay=tick;sound.onseeked=draw;cc.onchange=draw;sound.onended=draw
}
function frameData(f){
 const j=movie.clips.findLastIndex(u=>u.f<=f),s=movie.clips[j]
 const l=f-s.f,d=(movie.clips[j+1]?.f||movie.total)-s.f
 const v=movie.voices.find(v=>v.f<=f&&v.end>f)
 let n=s.n
 if(n===8&&l<48)n=9
 if(n===23&&l>134)n=l>239?26:21
 if(n===20&&l>45&&l<202)n=21
 if(n===22&&(l<57||l>123))n=21
 if(n===25&&l>44)n=26
 if(n===7&&l>92&&l<186)n=11
 if(n===9&&l>114)n=11
 if(n===29&&l>=183)n=21
 if(s.n===29&&l>144&&l<183)n=34
 if(n===33&&s.f<4400&&l>39)n=32
 return {n,l,f,d,begin:s.f,v,source:s.n}
}
function display(f,text=false,options){
 const t=frameData(f)
 const {l,n,d}=t
 out.save()
 if(window.revision)window.revision.display(f,options)
 else if(ensemble.draw(out,t,options)){}
 else if(n===1||n===15)corridor.panorama(out,t)
 else if(f>=movie.insert&&f<movie.insert+168){
   take.draw(out,actors,f-movie.insert,{text:false,concert:c=>corridor.insert(c,f)})
 }else{
   const shot=puppets[n].draw(t)
   const q=ease(0,d,l)
   let z=1.035+.035*q,ax=320,ay=175
   if(n===4){z=1.025+.135*q;ay=217}
   if(n===17){z=1.08+.07*q;ay=144}
   if(n===33||n===34)z=1.13
   if(n===31||n===32)z=1.077
   if(n===29&&l<110){z=1.14;ax=255}
   if(n===30&&l<81){z=1.29;ax=182;ay=13}
   if(n===30&&l>=182){z=1.12;ax=453;ay=224}
   if(n===7&&l>=186||n===11){z=1.04+.09*q;ax=190;ay=115}
   if(n===21&&t.source===20){z=1.31;ax=211;ay=112}
   if(n===21&&t.source===23){z=1.32;ax=202;ay=132}
   if(n===26){z=1.13;ax=t.source===26&&l>=130&&l<177?559:99}
   if(n===32&&t.begin===3966&&l>52){z=1.31;ax=329;ay=73}
   if(n===35&&t.begin===4688){z=1.21;ax=103;ay=125}
   if(n===36)z=1.045
   if(n===31&&t.begin===3949){z=1.12-.06*q;ax=115}
   if(n===6){z=1.12;ax=237+ease(9,22,l)*161}
   if(n===27)z=1.105
   if(n===34&&t.source===29){z=2.31;ay=322;ax=338-24*ease(144,178,l)}
   if(n===25){z=1.17-.135*ease(0,24,l);ax=518}
   const x=(1-1/z)*ax,y=(1-1/z)*ay
   if(n===30&&l>=81&&l<182)listenAtDoor(out,t,shot)
   else out.drawImage(shot,x,y,640/z,360/z,0,0,stage.width,stage.height)
   if(n===30&&l>=214)arrival(out,t)
 }
 if(text){
  let s=movie.subs.find(([a,b])=>a<=f&&f<b)?.[2]
  if(s){
   out.save();out.scale(stage.width/1280,stage.height/720)
   out.font='bold 30px Helvetica Neue, Arial';out.textAlign='center'
   const w=Math.min(1220,out.measureText(s).width+44)
   out.fillStyle='rgba(26,12,23,.9)';out.beginPath();out.roundRect(640-w/2,625,w,54,5);out.fill()
   out.fillStyle='#fff4d8';out.fillText(s,640,661,1172);out.restore()
  }
 }
 if(!options&&(f<7||movie.total-f<12)){
   out.fillStyle='rgba(23,11,18,'+(f<7?1-f/7:1-(movie.total-f-1)/11)+')'
   out.fillRect(0,0,stage.width,stage.height)
 }
 out.restore()
}
