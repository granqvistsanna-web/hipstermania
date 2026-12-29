const fs=require('node:fs')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
module.exports=async(p,root)=>{
 const dir=root+'/backgrounds/04-vinklar'
 const names=['01-Mot-scenen','02-Fran-kon','03-Mot-basen','04-Fran-karmen','05-Lag-kamera','06-Tvattstall','07-Fran-scenen','08-Hog-kamera']
 const ids=['sal','ko','rad','karm','lag','sink','entry','high']
 const plates=names.slice(5).map(name=>'data:image/png;base64,'+fs.readFileSync(dir+'/original/'+name+'.png','base64'))
 await p.evaluate(async plates=>{
  pic(120)
  const raw=await Promise.all(plates.map(async str=>{const img=new Image();img.src=str;await img.decode();return img}))
  const fixtures={
   sink:[],
   entry:[[481,310,25,30,.28],[620,339,19,24,.34],[699,362,14,18,.29]],
   high:[[992,149,34,32,.37],[1260,260,38,34,.39],[1524,378,41,37,.4]]
  }
  const sources={sink:raw[0],entry:raw[1],high:raw[2]}
  function lamp(x,y,w,h,rgba){
   out.save();out.translate(x,y);out.scale(w,h)
   const light=out.createRadialGradient(0,0,0,0,0,1)
   light.addColorStop(0,rgba);light.addColorStop(1,rgba.slice(0,7)+'00')
   out.fillStyle=light;out.fillRect(-1,-1,2,2);out.restore()
  }
  function other(id,f){
   out.drawImage(sources[id],0,0,640,360)
   out.save();out.scale(640/1672,360/941)
   fixtures[id].forEach(([x,y,a,b,k],j)=>{
    out.save();out.translate(x,y);out.rotate(Math.atan(k))
    wcLock.put(out,0,0,a,b,j===1&&f>2306?5:0);out.restore()
   })
   out.restore()
   const shade=out.createLinearGradient(0,0,0,360)
   shade.addColorStop(0,'#1c1d3888');shade.addColorStop(.48,'#18224274');shade.addColorStop(1,'#111831a8')
   out.fillStyle=shade;out.fillRect(0,0,640,360)
   const light=out.createLinearGradient(0,0,640,0)
   light.addColorStop(id==='sink'?1:0,'#51153145');light.addColorStop(id==='sink'?0:1,'#08436360')
   out.fillStyle=light;out.fillRect(0,0,640,360)
   const bulbs={sink:[[155,30],[519,71]],entry:[[584,39],[491,76],[444,116]],high:[[23,177],[44,322]]}
   for(const [x,y] of bulbs[id]){
    lamp(x,y,78,94,'#ffaa483b');lamp(x,y,18,22,'#ffb84fa8')
    lamp(x,y,7,10,'#ffe7abb7')
   }
   out.save();out.globalAlpha=.54+.45*corridor.pulse(f)
   const x=id==='entry'?50:id==='sink'?625:108
   lamp(x,id==='entry'?264:39,235,284,'#ff443494')
   lamp(x,60,130,154,'#f8352d41');out.restore()
  }
  window.captureRoom=(id,f,still)=>{
   out.save();out.resetTransform();out.scale(3,3)
   if(sources[id])other(id,f)
   else vinklar.draw(out,f,id)
   out.restore();atelje.finish(out,f)
   return stage.toDataURL(still?'image/png':'image/jpeg',.965).split(',')[1]
  }
 },plates)
 for(const [i,name] of names.entries()){
  const data=await p.evaluate(id=>captureRoom(id,4564,true),ids[i])
  fs.writeFileSync(dir+'/'+name+'.png',Buffer.from(data,'base64'))
 }
 if(!process.argv.includes('--provfilm'))return
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-',
    '-vf','scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1',
    '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
    '-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-movflags','+faststart',dir+'/Kameraprov.mp4'],{stdio:['pipe','ignore','inherit']})
 const done=once(ff,'exit')
 for(const [i,id] of ids.entries()){
  for(let n=0;n<48;n+=4){
   const frames=await p.evaluate(([id,start])=>[0,1,2,3].map(d=>captureRoom(id,start+d,false)),[id,4564+48*i+n])
   for(const data of frames)if(!ff.stdin.write(Buffer.from(data,'base64')))await once(ff.stdin,'drain')
  }
 }
 ff.stdin.end()
 if((await done)[0])throw Error('Kameraprov')
}
