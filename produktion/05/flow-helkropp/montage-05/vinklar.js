// Blickaxel från gården. I Emmas bild ser vi det vänstra hushörnet.
// Mot Ingrid dominerar glaset och dörren på balkongens högra sida.
roomKeys[5]=[-8,322,164,103,269,651]
roomKeys[9]=[-8,322,164,103,269,651]
roomKeys[13]=[184,320,720,102,862,923]
roomKeys[14]=roomKeys[13]
const flatDry=dry,flatOutside=outside,flatDoor=doorV
function angle04(draw){
 if(![5,9,13,14].includes(N))return draw()
 const inwards=camKeys===roomKeys[5]||camKeys===roomKeys[9]
 save()
 c.transform(1,inwards?-.094:.087,0,1.22,0,inwards?-4:-74)
 draw()
 restore()
}
dry=function(){
 angle04(()=>{
  flatDry()
  if(camKeys===roomKeys[5]||camKeys===roomKeys[9]){
   // Ena sidan av köksrutan, med en djup sidokarm.
   box(33,0,21,camKeys[1],'#0f1b2b')
   box(36,0,3,camKeys[1],'#3e474b')
   box(55,0,4,camKeys[1],'#080e1980')
   box(0,0,650,camKeys[1],grad(0,0,570,85,'#2d374439','#19304a05','#13233542'))
  }
 })
}
outside=function(){angle04(flatOutside)}
doorV=function(x){
 if(![5,9,13,14].includes(N))return flatDoor(x)
 save();c.transform(1,-.094,0,1.22,0,-4)
 flatDoor(x)
 restore()
}
function badge04(){
 if([5,9,13,14].includes(N))save(70,103,0,1,.85)
 else save(70,80,0,1.08)
 c.beginPath();c.arc(0,0,20,0,2*Math.PI);c.clip()
 c.imageSmoothingQuality='high'
 c.drawImage(fi04,-20,-20,40,40)
 restore()
}
